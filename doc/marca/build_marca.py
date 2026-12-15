"""Genera la marca de FotR: SVG del logotipo, estilo de matplotlib y libro de marca.

    uv run --no-project --with shapely --with 'fonttools[woff]' python doc/marca/build_marca.py
    ... build_marca.py --comprobar     # no escribe; sale con 1 si algo está desactualizado

Salidas (todas generadas; no se editan a mano):
    logo/*.svg               imagotipo, friso, nombre, isotipo y pictogramas
    tarjeta_github.html      tarjeta de 1280×640 para la vista previa del repositorio; su captura,
                             tarjeta_github.png, se sube a mano en Settings → Social preview:
        firefox --headless --no-remote --profile <perfil vacío> --window-size=1280,640 \
            --screenshot doc/marca/tarjeta_github.png file://$PWD/doc/marca/tarjeta_github.html
    fotr.mplstyle            paleta de gráficos para matplotlib
    libro_de_marca.html      el libro, autónomo: fuentes y SVG van dentro
"""
from __future__ import annotations

import argparse
import base64
import io
import re
import sys
from pathlib import Path

from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from shapely import affinity

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import siluetas as S  # noqa: E402

VERSION = "0.1"
FECHA = "14 de diciembre de 2026"
FUENTES = AQUI / "fuentes"
TINTA = "#17202B"
TINTA_OSCURA = "#E3E8EF"   # el logotipo sobre fondo oscuro (README de GitHub en modo oscuro)

# ── paleta ──────────────────────────────────────────────────────────────────
CLARA = [
    ("Papel", "#F6F7F9", "Fondo de página"),
    ("Superficie", "#FFFFFF", "Tablas, láminas y fichas"),
    ("Código", "#EDF0F4", "Fondo de código"),
    ("Tinta", "#17202B", "Texto y logotipo"),
    ("Grafito", "#4B5664", "Texto secundario"),
    ("Cota", "#7A8491", "Ejes y líneas de cota; nunca texto"),
    ("Trazo", "#D6DCE3", "Bordes y separadores"),
    ("Eärendil", "#1F5AA6", "Acento: enlaces, activo, selección"),
    ("Mithril", "#E2EAF5", "Fondo del acento"),
    ("Ámbar", "#8A5A00", "Avisos"),
    ("Ámbar suave", "#FBF1DC", "Fondo de avisos"),
]
OSCURA = [
    ("Papel", "#11161D", "Fondo de página"),
    ("Superficie", "#161C25", "Tablas, láminas y fichas"),
    ("Código", "#1B2230", "Fondo de código"),
    ("Tinta", "#E3E8EF", "Texto y logotipo"),
    ("Grafito", "#A3AEBB", "Texto secundario"),
    ("Cota", "#6B7686", "Ejes y líneas de cota; nunca texto"),
    ("Trazo", "#283241", "Bordes y separadores"),
    ("Eärendil", "#7FA8E8", "Acento: enlaces, activo, selección"),
    ("Mithril", "#1B2A40", "Fondo del acento"),
    ("Ámbar", "#E0B04A", "Avisos"),
    ("Ámbar suave", "#2A2313", "Fondo de avisos"),
]
# Validadas con dataviz/scripts/validate_palette.py (adyacentes; las tres primeras, todas).
CATEGORICA = [
    ("Eärendil", "#1F5AA6", "#5B8FE0"),
    ("Naranja", "#E0702E", "#E57A3A"),
    ("Verde azulado", "#0F9A85", "#1FB29A"),
    ("Ámbar", "#D49A00", "#C28E10"),
    ("Magenta", "#C2508A", "#E06AA3"),
    ("Violeta", "#6A4CE2", "#9887EF"),
]
DIVERGENTE_CLARA = ("#1F5AA6", "#E4E6EA", "#B8432B")
DIVERGENTE_OSCURA = ("#5B8FE0", "#3A4250", "#E57A3A")


# Nombre de cada color -> variable CSS. tokens.css es la única fuente para las plantillas.
VARIABLES = {"Papel": "papel", "Superficie": "superficie", "Código": "codigo", "Tinta": "tinta",
             "Grafito": "grafito", "Cota": "cota", "Trazo": "trazo", "Eärendil": "acento",
             "Mithril": "acento-suave", "Ámbar": "ambar", "Ámbar suave": "ambar-suave"}


def tokens_css():
    def bloque(paleta, serie):
        v = [f"--{VARIABLES[n]}:{h};" for n, h, _ in paleta]
        v += [f"--serie-{i}:{c[serie]};" for i, c in enumerate(CATEGORICA, 1)]
        return " ".join(v)
    return (
        "/* Generado por doc/marca/build_marca.py: no editar. */\n"
        ":root{color-scheme:light;\n  " + bloque(CLARA, 1) + "\n"
        '  --texto:"STIX Two Text",Georgia,serif; --rotulo:"B612",system-ui,sans-serif;\n'
        '  --mono:"IBM Plex Mono",ui-monospace,monospace;}\n'
        "@media (prefers-color-scheme:dark){:root{color-scheme:dark;\n  " + bloque(OSCURA, 2) + "}}\n"
    )


# ── color: contraste WCAG e interpolación en OKLab ─────────────────────────
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def luminancia(h):
    r, g, b = (_lin(c) for c in _rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _oklab(h):
    r, g, b = (_lin(c) for c in _rgb(h))
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def _hex(lab):
    L, a, b = lab
    l, m, s = ((L + 0.3963377774 * a + 0.2158037573 * b) ** 3,
               (L - 0.1055613458 * a - 0.0638541728 * b) ** 3,
               (L - 0.0894841775 * a - 1.2914855480 * b) ** 3)
    rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)

    def enc(c):
        c = max(0.0, min(1.0, c))
        c = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
        return round(c * 255)
    return "#" + "".join(f"{enc(c):02X}" for c in rgb)


def rampa(polos, n=9):
    a, m, b = (_oklab(h) for h in polos)
    out = []
    for i in range(n):
        t = i / (n - 1) * 2
        p, q, u = (a, m, t) if t <= 1 else (m, b, t - 1)
        out.append(_hex(tuple(p[k] + (q[k] - p[k]) * u for k in range(3))))
    return out


# ── texto a trazos ──────────────────────────────────────────────────────────
def texto_a_trazos(fuente: Path, texto: str, alto_mayus: float):
    """Path SVG del texto con la línea base en y=0 y la altura de mayúscula dada."""
    f = TTFont(fuente)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    esc = alto_mayus / f["OS/2"].sCapHeight
    pen, x = SVGPathPen(gs, ntos=lambda v: f"{round(v, 1):g}"), 0.0
    for ch in texto:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (esc, 0, 0, -esc, x, 0)))
        x += gs[g].width * esc
    return pen.getCommands(), x


# ── piezas SVG ──────────────────────────────────────────────────────────────
def _svg(w, h, cuerpo, titulo, color="currentColor"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
            f'role="img" aria-label="{titulo}" fill="{color}"><title>{titulo}</title>{cuerpo}</svg>')


def _friso(original=False):
    """(cuerpo, ancho, alto) del friso de la Compañía, vectorizado de origen/compania_blender.png.

    original=True conserva el suelo completo de la imagen; si no, queda una banda bajo la cresta.
    """
    g = S.compania_imagen() if original else S.friso_imagen()
    x0, y0, x1, y1 = g.bounds
    pad = 2.0
    cuerpo = f'<path d="{S.path_d([g], y1 + pad, -x0 + pad)}" fill-rule="evenodd"/>'
    return cuerpo, x1 - x0 + 2 * pad, y1 - y0 + 2 * pad


def imagotipo(nombre_d, nombre_w, nombre_h):
    cuerpo, w, h = _friso()
    esc = w / nombre_w
    gap = 0.16 * nombre_h * esc + 10
    y = h + gap + nombre_h * esc
    cuerpo += f'<g transform="translate(0 {y:.1f}) scale({esc:.4f})"><path d="{nombre_d}"/></g>'
    return _svg(w, y + 0.32 * nombre_h * esc + 4, cuerpo, "Fellowship of the Ring")


def friso_solo(original=False, titulo="Fellowship of the Ring"):
    cuerpo, w, h = _friso(original)
    return _svg(w, h, cuerpo, titulo)


def nombre(texto, alto=100.0):
    d, w = texto_a_trazos(FUENTES / "B612-Bold.ttf", texto, alto)
    pad = 4
    return _svg(w + 2 * pad, alto * 1.32 + 2 * pad,
                f'<g transform="translate({pad} {alto + pad})"><path d="{d}"/></g>', texto), d, w


def isotipo(color="currentColor"):
    """GANDALF solo, centrado en un cuadrado, sobre una raya de suelo."""
    g = S.personaje_imagen("GANDALF")
    x0, _, x1, y1 = g.bounds
    lado = max(x1 - x0, y1) * 1.08
    suelo = lado * 0.035
    dx = (lado - (x1 - x0)) / 2 - x0
    top = lado - suelo * 1.6
    cuerpo = (f'<path d="{S.path_d([g], top, dx)}" fill-rule="evenodd"/>'
              f'<rect x="{lado * 0.04:.1f}" y="{top:.1f}" width="{lado * 0.92:.1f}" height="{suelo:.1f}"/>')
    return _svg(lado, lado, cuerpo, "FotR", color)


ALTO_PICTO = 230.0      # común a todos (px de la imagen): conserva las proporciones entre ellos


def pictograma(nombre_p):
    if nombre_p == "SMEAGOL":
        # No está en la imagen: va dibujado y en contorno, como dependencia externa que es.
        g = S.figura(S.smeagol)
        esc = 62.0 / g.bounds[3]
        g = affinity.scale(g, esc, esc, origin=(0, 0))
        x0, _, x1, _ = g.bounds
        cuerpo = (f'<path d="{S.path_d([g], ALTO_PICTO - 1.5, -x0 + 3)}" fill="none" stroke="currentColor" '
                  f'stroke-width="3" stroke-linejoin="round"/>')
        return _svg(x1 - x0 + 6, ALTO_PICTO, cuerpo, nombre_p)
    g = S.personaje_imagen(nombre_p)
    x0, _, x1, _ = g.bounds
    cuerpo = f'<path d="{S.path_d([g], ALTO_PICTO, -x0 + 2)}" fill-rule="evenodd"/>'
    return _svg(x1 - x0 + 4, ALTO_PICTO, cuerpo, nombre_p)


def con_tam(svg, px):
    return svg.replace("<svg ", f'<svg width="{px}" height="{px}" ', 1)


# ── fuentes recortadas, en base64 ──────────────────────────────────────────
RANGOS = [(0x20, 0x7E), (0xA0, 0xFF), (0x391, 0x3C9), (0x2010, 0x2027), (0x2030, 0x203A),
          (0x2070, 0x209C), (0x2190, 0x2193), (0x2200, 0x22FF)]


def woff2(fuente: Path, texto: str) -> str:
    cps = {ord(c) for c in texto} | {c for a, b in RANGOS for c in range(a, b + 1)}
    f = TTFont(fuente, recalcTimestamp=False)   # salida reproducible
    op = subset.Options()
    op.drop_tables += ["meta"]
    op.flavor = "woff2"
    op.layout_features = ["*"]
    op.name_IDs = ["*"]
    op.notdef_outline = True
    sub = subset.Subsetter(op)
    sub.populate(unicodes=cps)
    sub.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def css_fuentes(texto):
    caras = [("B612", "B612-Regular.ttf", "400", "normal"),
             ("B612", "B612-Bold.ttf", "700", "normal"),
             ("IBM Plex Mono", "IBMPlexMono-Regular.ttf", "400", "normal"),
             ("STIX Two Text", "STIXTwoText[wght].ttf", "400 700", "normal"),
             ("STIX Two Text", "STIXTwoText-Italic[wght].ttf", "400 700", "italic")]
    out = []
    for fam, fich, peso, estilo in caras:
        out.append(f'@font-face{{font-family:"{fam}";font-weight:{peso};font-style:{estilo};'
                   f'font-display:swap;src:url(data:font/woff2;base64,{woff2(FUENTES / fich, texto)}) '
                   f'format("woff2")}}')
    return "\n".join(out)


# ── bloques HTML del libro ──────────────────────────────────────────────────
def muestras(paleta):
    filas = []
    for nombre_c, hx, papel in paleta:
        filas.append(f'<div class="muestra"><div class="color" style="background:{hx}"></div>'
                     f'<div class="txt"><b>{nombre_c}</b><code>{hx}</code><span>{papel}</span></div></div>')
    return '<div class="muestras">' + "".join(filas) + "</div>"


def tabla_contrastes():
    c, o = dict((n, h) for n, h, _ in CLARA), dict((n, h) for n, h, _ in OSCURA)
    casos = [("Tinta sobre papel", c["Tinta"], c["Papel"], 4.5, o["Tinta"], o["Papel"]),
             ("Grafito sobre papel", c["Grafito"], c["Papel"], 4.5, o["Grafito"], o["Papel"]),
             ("Eärendil sobre papel", c["Eärendil"], c["Papel"], 4.5, o["Eärendil"], o["Papel"]),
             ("Tinta sobre código", c["Tinta"], c["Código"], 4.5, o["Tinta"], o["Código"]),
             ("Ámbar sobre papel", c["Ámbar"], c["Papel"], 4.5, o["Ámbar"], o["Papel"]),
             ("Cota sobre papel (no texto)", c["Cota"], c["Papel"], 3.0, o["Cota"], o["Papel"])]
    filas = []
    for txt, a, b, minimo, ao, bo in casos:
        rc, ro = contraste(a, b), contraste(ao, bo)
        ok = "cumple" if min(rc, ro) >= minimo else "NO CUMPLE"
        es = lambda v: f"{v:.1f}".replace(".", ",")
        filas.append(f'<tr><td>{txt}</td><td class="num">{es(rc)}:1</td><td class="num">{es(ro)}:1</td>'
                     f'<td class="num">≥ {minimo:g}:1</td><td>{ok}</td></tr>'.replace("≥ 4.5", "≥ 4,5"))
    return ('<table><tr><th>Par</th><th>Claro</th><th>Oscuro</th><th>Mínimo</th><th>Resultado</th></tr>'
            + "".join(filas) + "</table>")


def categorica():
    filas = "".join(
        f'<tr><td class="num">{i}</td><td><span class="serie"><i style="background:{cl}"></i>{n}</span></td>'
        f'<td class="num">{cl}</td><td class="num">{os_}</td></tr>'
        for i, (n, cl, os_) in enumerate(CATEGORICA, 1))
    return ('<table><tr><th>Orden</th><th>Serie</th><th>Claro</th><th>Oscuro</th></tr>' + filas + "</table>")


def divergente():
    out = []
    for etq, polos in (("Claro", DIVERGENTE_CLARA), ("Oscuro", DIVERGENTE_OSCURA)):
        r = rampa(polos)
        out.append(f'<p class="pequeno" style="margin-top:1rem">{etq}: '
                   + ", ".join(f"<code>{h}</code>" for h in r) + "</p>")
        out.append('<div class="rampa">' + "".join(f'<div style="background:{h}"></div>' for h in r)
                   + '</div><div class="rampa-eje"><span>succión, Cp &lt; 0</span><span>0</span>'
                   '<span>presión, Cp &gt; 0</span></div>')
    return "".join(out)


REPARTO = [
    ("GANDALF", "FotR.GANDALF",
     "Define el espacio de casos, genera las carpetas de simulación y envía los trabajos a SLURM.",
     "Llega cuando la cola se lo permite."),
    ("FRODO", "FotR.FRODO",
     "Lee bases de datos CFD (CODA, CODA_SINGLE, HORSES3D, NUMPY, PYLOM) y deja los datos en "
     "<code>data_dict</code> y <code>df_state</code>.",
     "Alguien tenía que cargar con los datos."),
    ("SAM", "FotR.SAM",
     "Cálculo independiente del formato: tensores de entrenamiento, HDF5, derivadas por mínimos "
     "cuadrados, interpolación y clustering.",
     "Lleva la mochila. Y al poni."),
    ("ARAGORN", "FotR.ARAGORN",
     "Lanza herramientas externas: mallado con gmsh y polares con XFOIL.",
     "El montaraz sale fuera."),
    ("GIMLI", "FotR.GIMLI",
     "Aprendizaje no supervisado para posprocesado CFD: modelos de mezcla gaussiana (GMM), con la interfaz lista para más.",
     "Agrupa y cuenta. Con hacha."),
    ("LEGOLAS", "FotR.LEGOLAS",
     "Mallas CFD: lectura de HOPR, CGNS y Gmsh, censo, calidad, resolución LES y visor web.",
     "Ve el nodo fuera de sitio antes que el solver."),
    ("SMEAGOL", "pyLOM (externo)",
     "Reducción de modelos con pyLOM. No se instala con el paquete y se carga solo si existe.",
     "Hay que llevarlo. No hay que fiarse. Por eso va solo en contorno."),
]


SIGLAS = {
    "GANDALF": "Great Algorithm to Navigate Design spaces And Launch Flows",
    "FRODO": "Framework for Reusable Organized Data Output",
    "SAM": "Simulations & Analytics Module",
    "ARAGORN": "Automated Runner for Aerodynamic and General Operational Research Numerical-solvers",
    "GIMLI": "Grouping Interface for Multivariate Learning and Inference",
    "LEGOLAS": "Lightweight Exploratory Graphics Of Loaded Aerodynamic Simulations",
    "SMEAGOL": "Snapshot Modal Extraction And Generation Of Low-order models",
}


def sigla(nombre_p):
    """La expansión con la inicial de cada palabra de la sigla en negrita."""
    out, i = [], 0
    for w in SIGLAS[nombre_p].split(" "):
        if i < len(nombre_p) and w[0].upper() == nombre_p[i]:
            out.append(f"<b>{w[0]}</b>{w[1:]}")
            i += 1
        else:
            out.append(w)
    if i != len(nombre_p):
        raise ValueError(f"la sigla de {nombre_p} no cuadra con su nombre")
    return " ".join(out).replace("&", "&amp;")


def reparto(picts):
    return "".join(
        f'<div class="ficha-p"><div class="picto">{picts[n]}</div><h3>{n}</h3>'
        f'<div class="sigla">{sigla(n)}</div><div class="mod">{m}</div>'
        f'<p>{que}</p><p class="guino">{guino}</p></div>'
        for n, m, que, guino in REPARTO)


def mplstyle():
    ciclo = ", ".join(f"'{cl.lstrip('#')}'" for _, cl, _ in CATEGORICA)
    c = dict((n, h.lstrip("#")) for n, h, _ in CLARA)
    return f"""# Estilo de gráficos de FotR. Generado por doc/marca/build_marca.py: no editar.
# Orden de colores fijo (paleta categórica validada); más de seis series -> agrupar o paneles.
axes.prop_cycle: cycler('color', [{ciclo}])
font.family: sans-serif
font.sans-serif: B612, DejaVu Sans, Arial
mathtext.fontset: stix
text.color: {c['Tinta']}
axes.labelcolor: {c['Tinta']}
axes.edgecolor: {c['Cota']}
axes.linewidth: 0.8
axes.spines.top: False
axes.spines.right: False
axes.grid: True
axes.axisbelow: True
grid.color: {c['Trazo']}
grid.linewidth: 0.6
xtick.color: {c['Grafito']}
ytick.color: {c['Grafito']}
lines.linewidth: 1.6
lines.markersize: 5
legend.frameon: False
figure.facecolor: white
axes.facecolor: white
savefig.dpi: 150
"""


# ── tarjeta para redes (vista previa del repositorio en GitHub) ───────────────
def tarjeta(imago):
    """HTML de 1280×640 px con el imagotipo; tarjeta_github.png es su captura (ver la cabecera)."""
    lema = "Python toolkit for CFD-driven aerodynamics"
    temas = "meshes · solver runs · live monitoring · sampling · surrogate models"
    cuerpo = (f'<main><div class="imago">{imago}</div><p class="lema">{lema}</p>'
              f'<p class="temas">{temas}</p></main>')
    css = (f"html,body{{margin:0;width:1280px;height:640px;background:#F6F7F9;color:{TINTA}}}"
           "main{box-sizing:border-box;width:1280px;height:640px;padding:72px 96px;display:flex;"
           "flex-direction:column;align-items:center;justify-content:center;gap:0}"
           ".imago svg{display:block;width:780px;height:auto}"
           '.lema{font:400 40px/1.2 "STIX Two Text",serif;margin:40px 0 0;letter-spacing:.005em;text-align:center}'
           '.temas{font:400 21px/1.3 "IBM Plex Mono",monospace;color:#4B5664;margin:16px 0 0;text-align:center;white-space:nowrap}')
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>FotR</title>'
            f'<style>{{{{FONTS_CSS}}}}{css}</style></head><body>{cuerpo}</body></html>'), lema + temas


# ── montaje ────────────────────────────────────────────────────────────────
def construir() -> dict[Path, bytes]:
    out: dict[Path, bytes] = {}
    largo_svg, largo_d, largo_w = nombre("Fellowship of the Ring")
    corto_svg, _, _ = nombre("FotR")
    imago = imagotipo(largo_d, largo_w, 100.0)
    iso = isotipo()
    picts = {n: pictograma(n) for n, *_ in REPARTO}

    tinta = lambda svg: svg.replace("currentColor", TINTA)   # noqa: E731  ficheros sueltos: color fijo
    out[AQUI / "logo" / "imagotipo.svg"] = tinta(imago).encode()
    out[AQUI / "logo" / "imagotipo_oscuro.svg"] = imago.replace("currentColor", TINTA_OSCURA).encode()
    t_html, t_texto = tarjeta(tinta(imago))
    out[AQUI / "tarjeta_github.html"] = t_html.replace("{{FONTS_CSS}}", css_fuentes(t_texto)).encode()
    out[AQUI / "logo" / "friso.svg"] = tinta(friso_solo()).encode()
    out[AQUI / "logo" / "nombre_largo.svg"] = tinta(largo_svg).encode()
    out[AQUI / "logo" / "nombre_corto.svg"] = tinta(corto_svg).encode()
    out[AQUI / "logo" / "isotipo.svg"] = isotipo(TINTA).encode()
    for n, s in picts.items():
        out[AQUI / "logo" / f"personaje_{n.lower()}.svg"] = tinta(s).encode()
    out[AQUI / "fotr.mplstyle"] = mplstyle().encode()
    out[AQUI / "tokens.css"] = tokens_css().encode()

    plantilla = (AQUI / "plantilla.html").read_text()
    rail = friso_solo()
    sust = {
        "{{IMAGOTIPO_RAIL}}": rail, "{{IMAGOTIPO}}": imago, "{{FRISO}}": friso_solo(),
        "{{FRISO_ORIGINAL}}": friso_solo(original=True),
        "{{LOGOTIPO_LARGO}}": largo_svg, "{{LOGOTIPO_CORTO}}": corto_svg.replace("<svg ", '<svg style="max-width:9rem" ', 1),
        "{{ISOTIPO_96}}": con_tam(iso, 96), "{{ISOTIPO_48}}": con_tam(iso, 48),
        "{{ISOTIPO_32}}": con_tam(iso, 32), "{{ISOTIPO_16}}": con_tam(iso, 16),
        "{{PALETA_CLARA}}": muestras(CLARA), "{{PALETA_OSCURA}}": muestras(OSCURA),
        "{{CONTRASTES}}": tabla_contrastes(), "{{CATEGORICA}}": categorica(),
        "{{DIVERGENTE}}": divergente(), "{{REPARTO}}": reparto(picts),
        "{{VERSION}}": VERSION, "{{FECHA}}": FECHA,
        "{{TOKENS_CSS}}": tokens_css(),
        "{{FAVICON_B64}}": base64.b64encode(isotipo(TINTA).encode()).decode(),
    }
    html = plantilla
    for k, v in sust.items():
        html = html.replace(k, v)
    texto = "".join(v for v in sust.values() if "<svg" not in v) + plantilla
    html = html.replace("{{FONTS_CSS}}", css_fuentes(texto))
    faltan = re.findall(r"\{\{[A-Z0-9_]+\}\}", html)
    if faltan:
        raise SystemExit(f"plantilla: quedan marcadores sin sustituir {faltan}")
    out[AQUI / "libro_de_marca.html"] = html.encode()
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--comprobar", action="store_true",
                    help="no escribe; sale con 1 si algún fichero generado está desactualizado")
    a = ap.parse_args(argv)
    out = construir()
    viejos = [p for p, b in out.items() if not p.exists() or p.read_bytes() != b]
    if a.comprobar:
        for p in viejos:
            print(f"desactualizado: {p.relative_to(AQUI)}")
        return 1 if viejos else 0
    for p in viejos:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(out[p])
        print(f"escrito: {p.relative_to(AQUI)} ({len(out[p]) / 1024:.0f} KB)")
    if not viejos:
        print("todo al día")
    return 0


if __name__ == "__main__":
    sys.exit(main())
