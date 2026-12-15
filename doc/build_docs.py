"""Genera doc/index.html, la documentación de FotR en un único HTML (solo enlaza las figuras).

    uv run --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
        python doc/build_docs.py              # escribe doc/index.html
    ... doc/build_docs.py --comprobar         # no escribe; sale con 1 si está desactualizado

Fuentes:
    contenido/indice.toml          árbol del índice y qué lleva cada página
    contenido/{es,en}/*.md         texto de cada página
    contenido/plantilla.html       armazón, CSS y JavaScript
    <visor>/notebooks.json         celdas ejecutadas (frodo_sam/notebooks_src/build_nb.py)
    <visor>/docs.json              referencia de la API (<visor>/generate_docs.py)
    marca/                         tokens de color, fuentes, friso y pictogramas

Un enlace interno a una página que no existe, o a un fichero que no está, para la generación.
Los enlaces a ficheros de fuera de doc/ (../examples/..., ../FotR/...) se comprueban en local y se
escriben como enlaces al repositorio de GitHub ([sitio] repo y rama de indice.toml), porque el sitio
publicado (GitHub Pages) solo lleva doc/.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import re
import sys
import tomllib
from pathlib import Path

from markdown_it import MarkdownIt

DOC = Path(__file__).resolve().parent
RAIZ = DOC.parent
CONT = DOC / "contenido"
MARCA = DOC / "marca"
SALIDA = DOC / "index.html"
LANGS = ("es", "en")

sys.path.insert(0, str(MARCA))
import build_marca  # noqa: E402  (fuentes recortadas y paleta, compartidas con el libro de marca)

ETQ = {
    "es": {"datos": "Datos de los ejemplos", "params": "Parámetros", "devuelve": "Devuelve",
           "lanza": "Excepciones", "attrs": "Atributos", "metodos": "Métodos", "sin_doc": "Sin docstring.",
           "definida": "Definida en", "bases": "Hereda de", "heredados": "Heredados de",
           "pendiente": "pendiente", "nota": "Nota", "atencion": "Atención",
           "datasets": "En el código, <code>DATASETS</code> es la raíz de los datos (un <code>pathlib.Path</code>).",
           "pagina": "página", "metodo": "método", "referencia": "Referencia"},
    "en": {"datos": "Example data", "params": "Parameters", "devuelve": "Returns",
           "lanza": "Raises", "attrs": "Attributes", "metodos": "Methods", "sin_doc": "No docstring.",
           "definida": "Defined in", "bases": "Inherits from", "heredados": "Inherited from",
           "pendiente": "pending", "nota": "Note", "atencion": "Warning",
           "datasets": "In the code, <code>DATASETS</code> is the data root (a <code>pathlib.Path</code>).",
           "pagina": "page", "metodo": "method", "referencia": "Reference"},
}

MD = MarkdownIt("commonmark", {"html": False}).enable("table")
esc = html.escape


class ErrorDocs(Exception):
    pass


# ── utilidades ──────────────────────────────────────────────────────────────
def slug(t: str) -> str:
    t = re.sub(r"<[^>]+>", "", t).lower()
    t = (t.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o")
          .replace("ú", "u").replace("ñ", "n").replace("ü", "u"))
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "s"


def tr(x, lang):
    if x is None:
        return ""
    return x if isinstance(x, str) else (x.get(lang) or x.get("es") or "")


def inline(texto: str) -> str:
    return MD.renderInline(texto or "")


def bilingue(fn, tag="span", cls=""):
    """Un elemento por idioma: fn(lang) -> html."""
    c = f' class="{cls}"' if cls else ""
    return "".join(f'<{tag} lang="{l}"{c}>{fn(l)}</{tag}>' for l in LANGS)


# ── Markdown ────────────────────────────────────────────────────────────────
AVISO = re.compile(r"<blockquote>\s*<p>\[!(NOTE|WARNING)\]\s*", re.S)


def markdown(texto: str, pid: str, lang: str, enlaces: list) -> tuple[str, list]:
    """HTML de una página y sus títulos h2 (para «en esta página»)."""
    h = MD.render(texto)
    # avisos al estilo de GitHub: > [!NOTE] / > [!WARNING]
    def aviso(m):
        tipo = "nota" if m.group(1) == "NOTE" else "atencion"
        return f'<div class="aviso {"atencion" if tipo == "atencion" else ""}"><b>{ETQ[lang][tipo]}</b><p>'
    partes = AVISO.split(h)
    if len(partes) > 1:
        out = [partes[0]]
        for i in range(1, len(partes), 2):
            out.append(aviso(re.match(r"(NOTE|WARNING)", partes[i])))
            out.append(partes[i + 1].replace("</blockquote>", "</div>", 1))
        h = "".join(out)
    # ids de los h2, únicos por página
    titulos = []

    def h2(m):
        s = f"{pid}:{slug(m.group(1))}"
        titulos.append(s)
        return f'<h2 id="{esc(s)}">{m.group(1)}</h2>'
    h = re.sub(r"<h2>(.*?)</h2>", h2, h)
    for href in re.findall(r'href="([^"]+)"', h):
        enlaces.append((pid, lang, html.unescape(href)))
    return h, titulos


# ── notebooks ───────────────────────────────────────────────────────────────
def flujo_svg(c, lang):
    ins = [tr(x, lang) for x in c.get("in", [])]
    outs = [tr(x, lang) for x in c.get("out", [])]
    op = tr(c.get("op"), lang)
    CW, BH, GAP, PAD, ARR = 7.25, 26, 9, 10, 44
    w = lambda lst: max([4] + [len(s) for s in lst]) * CW + 2 * PAD  # noqa: E731
    wIn = w(ins) if ins else 0
    wOut = w(outs) if outs else 0
    wOp = len(op) * CW + 2 * PAD + 8
    col = lambda n: n * (BH + GAP) - GAP  # noqa: E731
    H = max(col(len(ins)), col(len(outs)), BH + 12) + 8
    if (wIn + ARR if wIn else 0) + wOp + (ARR + wOut if wOut else 0) > ANCHO_FLUJO:
        return flujo_vertical(ins, op, outs)
    xOp = wIn + ARR if wIn else 0
    xOut = xOp + wOp + (ARR if wOut else 0)
    W = xOut + wOut + 2
    yMid = H / 2
    p = [f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" style="min-width:{0.85 * W:.0f}px" role="img" '
         f'aria-label="{esc(" , ".join(ins))} → {esc(op)} → {esc(", ".join(outs))}">'
         '<defs><marker id="fl-arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
         'orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" class="fl-h"/></marker></defs>']

    def caja(x, y, wd, label, cls):
        p.append(f'<rect x="{x + .5:.1f}" y="{y + .5:.1f}" width="{wd - 1:.1f}" height="{BH}" rx="5" class="{cls}"/>'
                 f'<text x="{x + wd / 2:.1f}" y="{y + BH / 2 + 4:.1f}" text-anchor="middle" class="fl-t">{esc(label)}</text>')

    def pila(lst, x, wd, lado):
        y0 = yMid - col(len(lst)) / 2
        for i, s in enumerate(lst):
            y = y0 + i * (BH + GAP)
            caja(x, y, wd, s, "fl-io")
            yc = y + BH / 2
            if lado == "in":
                d = f"M{x + wd:.1f},{yc:.1f} C{x + wd + ARR / 2:.1f},{yc:.1f} {xOp - ARR / 2:.1f},{yMid:.1f} {xOp - 2:.1f},{yMid:.1f}"
            else:
                d = f"M{xOp + wOp:.1f},{yMid:.1f} C{xOp + wOp + ARR / 2:.1f},{yMid:.1f} {x - ARR / 2:.1f},{yc:.1f} {x - 2:.1f},{yc:.1f}"
            p.append(f'<path d="{d}" class="fl-a" marker-end="url(#fl-arr)"/>')
    if ins:
        pila(ins, 0, wIn, "in")
    if outs:
        pila(outs, xOut, wOut, "out")
    caja(xOp, yMid - BH / 2, wOp, op, "fl-op")
    p.append("</svg>")
    return "".join(p)


ANCHO_FLUJO = 940   # px: por encima, el diagrama se apila en vertical para no encoger el texto


def flujo_vertical(ins, op, outs):
    """Entradas arriba, operación en medio, salidas abajo; flechas hacia abajo."""
    CW, BH, GAP, PAD, ARR = 7.25, 26, 6, 10, 34
    w = lambda s: len(s) * CW + 2 * PAD  # noqa: E731
    W = max([w(x) for x in ins + outs] + [w(op) + 8]) + 2
    cx = W / 2
    p, y = [], 0.0

    wIn = max([w(x) for x in ins], default=0)
    wOut = max([w(x) for x in outs], default=0)

    def caja(y, label, cls, wd):
        x = cx - wd / 2
        p.append(f'<rect x="{x + .5:.1f}" y="{y + .5:.1f}" width="{wd - 1:.1f}" height="{BH}" rx="5" class="{cls}"/>'
                 f'<text x="{cx:.1f}" y="{y + BH / 2 + 4:.1f}" text-anchor="middle" class="fl-t">{esc(label)}</text>')

    def flecha(y):
        p.append(f'<path d="M{cx:.1f},{y + 2:.1f} L{cx:.1f},{y + ARR - 3:.1f}" class="fl-a" marker-end="url(#fl-arr)"/>')
    for s in ins:
        caja(y, s, "fl-io", wIn); y += BH + GAP
    if ins:
        flecha(y - GAP); y += ARR - GAP
    caja(y, op, "fl-op", w(op) + 8); y += BH
    if outs:
        flecha(y); y += ARR
    for s in outs:
        caja(y, s, "fl-io", wOut); y += BH + GAP
    H = y - (GAP if outs else 0) + 2
    return (f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" style="min-width:{0.85 * W:.0f}px" '
            f'role="img" aria-label="{esc(", ".join(ins))} → {esc(op)} → {esc(", ".join(outs))}">'
            '<defs><marker id="fl-arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" class="fl-h"/></marker></defs>'
            + "".join(p) + "</svg>")


def _tam_png(f: Path):
    """Ancho y alto de un PNG desde su cabecera IHDR (evita el salto de maquetación al cargar)."""
    cab = f.read_bytes()[16:24]
    return int.from_bytes(cab[:4], "big"), int.from_bytes(cab[4:], "big")


class Datos:
    """Prefijo de las rutas de datos: se muestra como DATASETS."""

    def __init__(self, prefijo):
        self.prefijo = prefijo.rstrip("/")
        self.usado = False
        self._q = re.compile(r"(['\"])" + re.escape(self.prefijo) + r"/([^'\"]*)\1")

    _CASA = re.compile(r"/home/[^/\s'\"]+/")   # el resto de rutas personales: ~/...

    def codigo(self, s):
        n = self._q.subn(lambda m: f"DATASETS / {m.group(1)}{m.group(2)}{m.group(1)}", s)
        s2 = n[0].replace(self.prefijo, "DATASETS")
        self.usado |= s2 != s
        return self._CASA.sub("~/", s2)

    def salida(self, s):
        return self._CASA.sub("~/", s.replace(self.prefijo, "DATASETS"))


def notebook(nb, visor, pid, datos: Datos):
    out = ['<div class="nb">']
    if nb.get("intro"):
        out.append(bilingue(lambda l: inline(tr(nb["intro"], l)), "p"))
    if nb.get("datasets"):
        filas = "".join(f'<span class="ds">{esc(d["id"])}</span>'
                        + bilingue(lambda l, d=d: inline(tr(d["x"], l)), "div")
                        for d in nb["datasets"])
        out.append(f'<div class="nb-datos">{bilingue(lambda l: ETQ[l]["datos"], "b")}{filas}</div>')
    n = 0
    usado_antes = datos.usado
    datos.usado = False
    for c in nb.get("cells", []):
        t = c.get("t")
        if t == "method":
            ident = f'{pid}:{slug(c["name"])}'
            out.append(f'<div class="nb-meth" id="{esc(ident)}"><h3>{esc(c["name"])}()</h3>'
                       + (bilingue(lambda l: inline(tr(c.get("x"), l)), "p") if c.get("x") else "") + "</div>")
        elif t == "h":
            # un título de sección por idioma, cada uno con su ancla (como los ## de las páginas .md)
            out.append("".join(f'<h2 lang="{l}" id="{esc(pid + ":" + slug(tr(c["x"], l)))}">'
                               f'{inline(tr(c["x"], l))}</h2>' for l in LANGS))
        elif t == "md":
            out.append(bilingue(lambda l: inline(tr(c["x"], l)), "p"))
        elif t == "note":
            out.append(bilingue(lambda l: f'<b>{ETQ[l]["nota"]}</b><p>{inline(tr(c["x"], l))}</p>', "div", "aviso"))
        elif t == "flow":
            if any(isinstance(v, dict) for v in [*c.get("in", []), *c.get("out", []), c.get("op")]):
                out.append(bilingue(lambda l: flujo_svg(c, l), "div", "nb-flujo"))
            else:
                out.append(f'<div class="nb-flujo">{flujo_svg(c, "es")}</div>')
        elif t in ("code", "out", "img"):
            if t == "code":
                n += 1
                lbl = f"In [{n}]"
                ds = f'<span class="ds">{esc(c["ds"])}</span>' if c.get("ds") else ""
                cuerpo = f'{ds}<pre><code>{esc(datos.codigo(c["x"]))}</code></pre>'
            elif t == "out":
                lbl = f"Out [{n}]"
                cuerpo = f'<pre>{esc(datos.salida(c["x"]))}</pre>'
            else:
                lbl = f"Out [{n}]"
                src = DOC / visor / c["src"]
                if not src.exists():
                    raise ErrorDocs(f"{pid}: falta la imagen {src.relative_to(RAIZ)}")
                # enlazada, no incrustada: index.html vive en doc/ junto a las figuras, y así
                # el HTML no crece varios MB (ni se reescribe entero en git) por cada figura
                ancho, alto = _tam_png(src)
                alt = esc(tr(c.get("alt"), "es") or f"Figura de {pid}")
                cuerpo = (f'<img src="{esc(src.relative_to(DOC).as_posix())}" width="{ancho}" height="{alto}" '
                          f'alt="{alt}" loading="lazy">')
            out.append(f'<div class="celda {"in" if t == "code" else "out"}"><div class="lbl">{lbl}</div>'
                       f"<div>{cuerpo}</div></div>")
        elif t == "table":
            cab = "".join(f"<th>{bilingue(lambda l, h=h: inline(tr(h, l)))}</th>" for h in c["head"])
            filas = "".join("<tr>" + "".join(f"<td>{bilingue(lambda l, x=x: inline(tr(x, l)))}</td>" for x in r)
                            + "</tr>" for r in c["rows"])
            out.append(f"<table><thead><tr>{cab}</tr></thead><tbody>{filas}</tbody></table>")
        else:
            raise ErrorDocs(f"{pid}: celda de tipo desconocido {t!r}")
    if datos.usado:
        nota = bilingue(lambda l: ETQ[l]["datasets"], "p", "nb-nota")
        i = next((k for k, x in enumerate(out) if x.startswith('<div class="nb-datos">')), 1)
        out.insert(i + 1, nota)
    datos.usado = usado_antes or datos.usado
    out.append("</div>")
    return "".join(out)


# ── ejemplos (examples.json de GANDALF y LEGOLAS) ───────────────────────────
def ejemplos(lista, pid, datos: Datos, enlaces):
    out = []
    for e in lista:
        ident = f'{pid}:{slug(tr(e["title"], "es"))}'
        fuente = ""
        if e.get("source"):
            href = "../" + e["source"]
            enlaces.append((pid, "es", href))
            fuente = (f'<p class="nb-nota">{bilingue(lambda l: "Fuente" if l == "es" else "Source")}: '
                      f'<a href="{esc(href)}"><code>{esc(e["source"])}</code></a></p>')
        nota = bilingue(lambda l: inline(tr(e.get("note"), l)), "p") if e.get("note") else ""
        out.append(f'<div class="ejemplo"><h3 id="{esc(ident)}">{bilingue(lambda l: inline(tr(e["title"], l)))}</h3>'
                   f'<pre><code>{esc(datos.codigo(e["code"]))}</code></pre>{nota}{fuente}</div>')
    return "".join(out)


# ── referencia de la API ────────────────────────────────────────────────────
def prosa(txt):
    if not txt:
        return ""
    out = []
    for par in re.split(r"\n\s*\n", txt):
        lines = par.rstrip().split("\n")
        if not "".join(lines).strip():
            continue
        if any(i > 0 and re.match(r"^\s+\S", l) for i, l in enumerate(lines)):
            out.append(f'<p class="pre-ish">{inline(par)}</p>')
        else:
            out.append(f"<p>{inline(' '.join(l.strip() for l in lines))}</p>")
    return "".join(out)


def lista_def(titulo, entradas, solo_tipo=False):
    if not entradas:
        return ""
    filas = []
    for e in entradas:
        cab = (e.get("type") or e.get("name")) if solo_tipo else e["name"] + (f" : {e['type']}" if e.get("type") else "")
        filas.append(f"<tr><td>{esc(cab or '')}</td><td>{inline(e.get('desc') or '')}</td></tr>")
    return f'<div class="sec">{titulo}</div><table>{"".join(filas)}</table>'


def metodo_html(m, ident=None):
    d = m["doc"]
    nombre, _, resto = m["signature"].partition("(")
    ret = f'<span class="tipo">→ {esc(m["returns"])}</span>' if m.get("returns") else ""
    resumen = inline(d["summary"]) if d.get("summary") else bilingue(lambda l: f"<i>{ETQ[l]['sin_doc']}</i>")
    cuerpo = prosa(d.get("description"))
    cuerpo += bilingue(lambda l: lista_def(ETQ[l]["params"], d.get("params"))
                       + lista_def(ETQ[l]["devuelve"], d.get("returns"), True)
                       + lista_def(ETQ[l]["lanza"], d.get("raises"), True)
                       + lista_def(ETQ[l]["attrs"], d.get("attributes")), "div")
    for s in d.get("text_sections") or []:
        cuerpo += f'<div class="sec">{esc(s["title"])}</div><pre>{esc(s["text"])}</pre>'
    idattr = f' id="{esc(ident)}"' if ident else ""
    return (f'<details class="met"{idattr}><summary><span class="firma"><b>{esc(nombre)}</b>({esc(resto)}</span>'
            f'<span class="tipo">{esc(m["kind"])}</span>{ret}<span class="resumen">{resumen}</span></summary>'
            f'<div class="cuerpo">{cuerpo or bilingue(lambda l: ETQ[l]["sin_doc"], "p")}</div></details>')


def ficha_api(clase, clases, pid):
    c = clases[clase]
    ms = [m for m in c["methods"] if not m["is_private"]]
    meta = bilingue(lambda l: f'{ETQ[l]["definida"]} <code>{esc(c["file"])}</code>'
                    + (f' · {ETQ[l]["bases"]} <code>{esc(", ".join(c["bases"]))}</code>' if c.get("bases") else ""),
                    "div", "fich")
    h = [f'<section class="api" id="{esc(pid)}:{esc(clase)}"><header><b>{esc(clase)}</b></header>{meta}']
    if c["doc"].get("summary"):
        h.append(f'<p>{inline(c["doc"]["summary"])}</p>')
    h.append(prosa(c["doc"].get("description")))
    h += [metodo_html(m, f'{pid}:{clase}.{m["name"]}') for m in ms]
    propios = {m["name"] for m in c["methods"]}
    for b in c.get("bases") or []:
        if b in clases:
            her = [m for m in clases[b]["methods"] if not m["is_private"] and m["name"] not in propios]
            if her:
                h.append(f'<details class="met"><summary>{bilingue(lambda l: ETQ[l]["heredados"])} '
                         f'<code>{esc(b)}</code> <span class="tipo">{len(her)}</span></summary>'
                         f'<div class="cuerpo">{"".join(metodo_html(m) for m in her)}</div></details>')
    h.append("</section>")
    return "".join(h), ms


# ── montaje ────────────────────────────────────────────────────────────────
def svg_marca(nombre):
    return (MARCA / "logo" / nombre).read_text().replace(build_marca.TINTA, "currentColor")


def construir() -> bytes:
    indice = tomllib.loads((CONT / "indice.toml").read_text())
    paginas = indice["pagina"]
    ids = [p["id"] for p in paginas]
    if len(set(ids)) != len(ids):
        raise ErrorDocs("indice.toml: ids repetidos")
    por_id = {p["id"]: p for p in paginas}
    datos = Datos(indice["sitio"]["datasets"])
    cache_json: dict = {}

    def visor_json(visor, nombre):
        k = (visor, nombre)
        if k not in cache_json:
            cache_json[k] = json.loads((DOC / visor / nombre).read_text())
        return cache_json[k]

    def clases_de(visor):
        k = (visor, "_clases")
        if k not in cache_json:
            d = visor_json(visor, "docs.json")
            # frodo_sam y gandalf: modules[].classes[]; legolas: classes[], nested[] y modules[] planos
            todas = [c for m in d.get("modules", []) for c in m.get("classes", [])]
            todas += d.get("classes", []) + d.get("nested", [])
            todas += [m for m in d.get("modules", []) if "methods" in m]
            cache_json[k] = {c["id"]: c for c in todas}
        return cache_json[k]

    enlaces, html_paginas, busqueda = [], [], []
    for p in paginas:
        if p.get("pendiente"):
            continue
        pid = p["id"]
        partes = []
        # ruta: antepasados
        tramos = [pid[:i] for i in [m.start() for m in re.finditer("/", pid)]] + [pid]
        ruta = "".join(f'<span><a href="#{esc(t)}">{bilingue(lambda l, t=t: esc(tr(por_id[t]["titulo"], l)))}</a></span>'
                       for t in tramos[:-1] if t in por_id)
        if ruta:
            partes.append(f'<div class="ruta">{ruta}<span></span></div>')
        if p.get("md"):
            for l in LANGS:
                f = CONT / l / p["md"]
                if not f.exists():
                    raise ErrorDocs(f"{pid}: falta {f.relative_to(RAIZ)}")
                cuerpo, _ = markdown(f.read_text(), pid, l, enlaces)
                partes.append(f'<div lang="{l}" class="prosa">{cuerpo}</div>')
        else:
            partes.append(bilingue(lambda l: esc(tr(p["titulo"], l)), "h1"))
        bloques = []
        if p.get("notebook"):
            visor, ruta_nb = p["notebook"].split(":")
            nb = visor_json(visor, "notebooks.json")
            for k in ruta_nb.split("."):
                nb = nb[k]
            bloques.append(notebook(nb, visor, pid, datos))
            for c in nb.get("cells", []):
                if c.get("t") == "method":
                    busqueda.append({"t": {"es": c["name"] + "()"}, "k": c["name"],
                                     "s": {l: tr(p["titulo"], l) + " · notebook" for l in LANGS},
                                     "h": f'{pid}:{slug(c["name"])}'})
        for ref in p.get("ejemplos", []):
            visor, seccion = ref.split(":")
            ej = visor_json(visor, "examples.json")["sections"].get(seccion)
            if ej is None:
                raise ErrorDocs(f"{pid}: no hay ejemplos '{seccion}' en {visor}/examples.json")
            bloques.append(ejemplos(ej, pid, datos, enlaces))
            for e in ej:
                busqueda.append({"t": {l: tr(e["title"], l) for l in LANGS}, "k": "",
                                 "s": {l: tr(p["titulo"], l) + (" · ejemplo" if l == "es" else " · example") for l in LANGS},
                                 "h": f'{pid}:{slug(tr(e["title"], "es"))}'})
        for ref in p.get("api", []):
            visor, clase = ref.split(":")
            clases = clases_de(visor)
            if clase not in clases:
                raise ErrorDocs(f"{pid}: la clase {clase} no está en {visor}/docs.json")
            ficha, ms = ficha_api(clase, clases, pid)
            bloques.append(bilingue(lambda l: ETQ[l]["referencia"], "h2") if not p.get("notebook") else "")
            bloques.append(ficha)
            for m in ms:
                busqueda.append({"t": {"es": f'{clase}.{m["name"]}'}, "k": m["name"],
                                 "s": {l: ETQ[l]["metodo"] + " · " + (m["doc"].get("summary") or "")[:70] for l in LANGS},
                                 "h": f'{pid}:{clase}.{m["name"]}'})
        partes.append(f'<div class="prosa">{"".join(bloques)}</div>')
        busqueda.append({"t": {l: " › ".join(tr(por_id[t]["titulo"], l) for t in tramos if t in por_id) for l in LANGS},
                         "k": pid, "s": {l: ETQ[l]["pagina"] for l in LANGS}, "h": pid})
        html_paginas.append(f'<article class="pagina" id="p:{esc(pid)}" data-id="{esc(pid)}">{"".join(partes)}</article>'
                            '<hr class="no-js-sep">')

    # comprobación de enlaces
    validos = {p["id"] for p in paginas if not p.get("pendiente")}
    anclas = {html.unescape(i) for h in html_paginas for i in re.findall(r' id="([^"]+)"', h)}
    errores = []
    for pid, l, href in enlaces:
        if href.startswith(("http://", "https://", "mailto:")):
            continue
        if href.startswith("#"):
            destino, _, ancla = href[1:].partition(":")
            if destino not in validos:
                errores.append(f"{pid} [{l}]: enlace a una página que no existe: {href}")
            elif ancla and href[1:] not in anclas:
                errores.append(f"{pid} [{l}]: enlace a un apartado que no existe: {href}")
        elif not (DOC / href.split("#")[0]).resolve().exists():
            errores.append(f"{pid} [{l}]: enlace a un fichero que no existe: {href}")
    if errores:
        raise ErrorDocs("enlaces rotos:\n  " + "\n  ".join(errores))
    # lo que está fuera de doc/ (../examples, ../FotR) no se publica con el sitio: va a GitHub
    html_paginas = [fuera_de_doc(h, indice["sitio"]) for h in html_paginas]

    nav = nav_html(paginas)
    plantilla = (CONT / "plantilla.html").read_text()
    sust = {
        "{{TOKENS}}": (MARCA / "tokens.css").read_text(),
        "{{FAVICON}}": base64.b64encode((MARCA / "logo" / "isotipo.svg").read_bytes()).decode(),
        "{{FRISO}}": svg_marca("friso.svg"),
        "{{NAV}}": nav,
        # también las rutas personales que traen los docstrings de la API
        "{{PAGINAS}}": Datos._CASA.sub("~/", "\n".join(html_paginas)),
        "{{INDICE_BUSQUEDA}}": json.dumps(busqueda, ensure_ascii=False, separators=(",", ":")),
    }
    salida = plantilla
    for k, v in sust.items():
        salida = salida.replace(k, v)
    texto = re.sub(r"<[^>]+>", " ", salida)
    salida = salida.replace("{{FUENTES}}", build_marca.css_fuentes(texto))
    resto = re.findall(r"\{\{[A-Z_]+\}\}", salida)
    if resto:
        raise ErrorDocs(f"plantilla: marcadores sin sustituir {resto}")
    return salida.encode()


def fuera_de_doc(h: str, sitio: dict) -> str:
    """Cambia href="../<ruta>" por su página en el repositorio (blob/ fichero, tree/ carpeta)."""
    base, rama = sitio["repo"].rstrip("/"), sitio.get("rama", "main")

    def a_github(m):
        ruta, _, ancla = html.unescape(m.group(1)).partition("#")
        destino = (DOC / ".." / ruta).resolve()
        rel = destino.relative_to(RAIZ).as_posix()
        tipo = "tree" if destino.is_dir() else "blob"
        url = f"{base}/{tipo}/{rama}/{rel}" + (f"#{ancla}" if ancla else "")
        return f'href="{esc(url)}"'
    return re.sub(r'href="\.\./([^"]+)"', a_github, h)


def nav_html(paginas):
    """Árbol del índice a partir de los ids con '/'."""
    raiz: list = []
    nodos = {}
    for p in paginas:
        nodo = {"p": p, "hijos": []}
        nodos[p["id"]] = nodo
        padre = p["id"].rsplit("/", 1)[0] if "/" in p["id"] else None
        (nodos[padre]["hijos"] if padre in nodos else raiz).append(nodo)

    def entrada(n):
        p = n["p"]
        picto = (f'<span class="picto" aria-hidden="true">{svg_marca("personaje_" + p["personaje"] + ".svg")}</span>'
                 if p.get("personaje") else "")
        tit = bilingue(lambda l: esc(tr(p["titulo"], l)))
        if p.get("pendiente"):
            a = (f'<span class="entrada pendiente">{picto}<span>{tit}</span>'
                 f'<small>{bilingue(lambda l: ETQ[l]["pendiente"])}</small></span>')
        else:
            a = f'<a class="entrada" href="#{esc(p["id"])}">{picto}<span>{tit}</span></a>'
        sub = f'<ul>{"".join(entrada(h) for h in n["hijos"])}</ul>' if n["hijos"] else ""
        return f"<li>{a}{sub}</li>"
    return f'<ul>{"".join(entrada(n) for n in raiz)}</ul>'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--comprobar", action="store_true",
                    help="no escribe; sale con 1 si doc/index.html está desactualizado")
    a = ap.parse_args(argv)
    try:
        out = construir()
    except ErrorDocs as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    viejo = SALIDA.exists() and SALIDA.read_bytes() == out
    if a.comprobar:
        if not viejo:
            print("desactualizado: doc/index.html")
        return 0 if viejo else 1
    if viejo:
        print("todo al día")
    else:
        SALIDA.write_bytes(out)
        print(f"escrito: doc/index.html ({len(out) / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
