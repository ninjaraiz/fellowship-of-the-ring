"""Siluetas de la Compañía caminando hacia la derecha, como geometría.

Cada personaje es una unión de primitivas (círculos, elipses, polígonos y
trazos con grosor). Unidades: altura de un humano = 100, suelo en y = 0,
eje y hacia arriba. El SVG se escribe con y invertida.
"""
from __future__ import annotations

import math

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union


# ── primitivas ──────────────────────────────────────────────────────────────
def circ(c, r):
    return Point(c).buffer(r, quad_segs=24)


def ell(c, rx, ry, rot=0.0):
    e = affinity.scale(Point(c).buffer(1.0, quad_segs=24), rx, ry)
    return affinity.rotate(e, rot, origin=c)


def poly(*pts):
    return Polygon(pts).buffer(0)


def trazo(pts, w):
    """Polilínea con grosor w y extremos redondeados."""
    return LineString(pts).buffer(w / 2, cap_style=1, join_style=1, quad_segs=12)


def arco(c, r, a0, a1, w, n=40):
    pts = [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return trazo(pts, w)


# ── cuerpo base que camina ──────────────────────────────────────────────────
def caminante(x, H, *, cadera=0.50, cabeza=0.068, ancho=1.0, pie=0.07, zancada=1.0,
              brazo_delantero=True):
    """Piernas, torso, cabeza y brazos de alguien que anda hacia +x."""
    w = ancho
    yh = cadera * H                     # cadera
    ys = yh + 0.30 * H * (1 if cadera >= 0.5 else 0.95)   # hombros
    lean = 0.035 * H                    # inclinación hacia delante
    partes = []
    # pierna delantera: recta, pie apoyado
    fx = x + 0.16 * H * zancada
    partes.append(trazo([(x + 0.02 * H, yh), (fx, 0.035 * H)], 0.08 * H * w))
    partes.append(trazo([(fx - 0.015 * H, 0.022 * H), (fx + pie * H, 0.022 * H)], 0.045 * H))
    # pierna trasera: rodilla doblada, talón levantado
    bx = x - 0.15 * H * zancada
    partes.append(trazo([(x - 0.02 * H, yh), (x - 0.06 * H * zancada, 0.25 * H), (bx, 0.06 * H)],
                        0.075 * H * w))
    partes.append(trazo([(bx - 0.02 * H, 0.07 * H), (bx + pie * 0.8 * H, 0.022 * H)], 0.042 * H))
    # torso
    partes.append(poly((x - 0.085 * H * w, yh), (x + 0.075 * H * w, yh),
                       (x + 0.09 * H * w + lean, ys), (x - 0.08 * H * w + lean, ys)))
    partes.append(ell((x + lean * 0.5, yh + 0.01 * H), 0.085 * H * w, 0.05 * H))
    # cuello y cabeza
    hc = (x + lean + 0.03 * H, ys + 0.03 * H + cabeza * H)
    partes.append(trazo([(x + lean + 0.01 * H, ys - 0.01 * H), (hc[0], hc[1])], 0.05 * H))
    partes.append(circ(hc, cabeza * H))
    # brazos: el trasero hacia atrás; el delantero hacia delante (opcional)
    sh = (x + lean * 0.7, ys - 0.03 * H)
    partes.append(trazo([sh, (x - 0.07 * H, yh + 0.08 * H), (x - 0.11 * H, yh + 0.01 * H)], 0.055 * H))
    if brazo_delantero:
        partes.append(trazo([sh, (x + 0.08 * H, yh + 0.10 * H), (x + 0.15 * H, yh + 0.06 * H)], 0.055 * H))
    return partes, {"yh": yh, "ys": ys, "hc": hc, "rh": cabeza * H, "sh": sh, "lean": lean}


# ── personajes ──────────────────────────────────────────────────────────────
def gandalf(x):
    H = 98
    p, k = caminante(x, H, brazo_delantero=False)
    hc, rh, ys, sh = k["hc"], k["rh"], k["ys"], k["sh"]
    # túnica: tapa las piernas y deja ver los pies
    p.append(poly((x - 0.08 * H, ys), (x + 0.10 * H + k["lean"], ys),
                  (x + 0.19 * H, 0.07 * H), (x - 0.21 * H, 0.09 * H)))
    # sombrero: ala y cono echado hacia atrás
    p.append(ell((hc[0], hc[1] + 0.35 * rh), 0.15 * H, 0.018 * H, -4))
    p.append(poly((hc[0] - 0.07 * H, hc[1] + 0.35 * rh), (hc[0] + 0.07 * H, hc[1] + 0.38 * rh),
                  (hc[0] - 0.05 * H, hc[1] + 0.20 * H), (hc[0] - 0.15 * H, hc[1] + 0.28 * H)))
    # barba
    p.append(poly((hc[0] - 0.01 * H, hc[1] - 0.2 * rh), (hc[0] + rh * 1.05, hc[1] - 0.25 * rh),
                  (hc[0] + 0.07 * H, ys - 0.17 * H)))
    # bastón delante, con el brazo que lo sujeta
    sx = x + 0.31 * H
    p.append(trazo([(sx, 0.0), (sx - 0.04 * H, 1.06 * H)], 0.032 * H))
    p.append(circ((sx - 0.045 * H, 1.07 * H), 0.03 * H))
    p.append(trazo([sh, (x + 0.15 * H, ys - 0.10 * H), (sx - 0.02 * H, 0.70 * H)], 0.055 * H))
    return p


def frodo(x):
    H = 56
    p, k = caminante(x, H, cadera=0.42, cabeza=0.095, pie=0.12, zancada=1.1)
    hc, rh, ys = k["hc"], k["rh"], k["ys"]
    # capa élfica hacia atrás
    p.append(poly((x - 0.06 * H, ys + 0.02 * H), (x + 0.05 * H, ys + 0.03 * H),
                  (x - 0.12 * H, 0.22 * H), (x - 0.30 * H, 0.26 * H)))
    # pelo rizado
    p.append(circ((hc[0] - 0.25 * rh, hc[1] + 0.35 * rh), rh * 0.85))
    return p


def sam(x):
    H = 57
    p, k = caminante(x, H, cadera=0.42, cabeza=0.095, ancho=1.18, pie=0.12, zancada=1.0)
    hc, rh, ys, yh = k["hc"], k["rh"], k["ys"], k["yh"]
    # mochila grande, rollo de manta encima y la sartén colgando
    pack = poly((x - 0.28 * H, yh + 0.04 * H), (x - 0.06 * H, yh + 0.04 * H),
                (x - 0.05 * H, ys + 0.02 * H), (x - 0.26 * H, ys + 0.00 * H)).buffer(0.03 * H)
    p.append(pack)
    p.append(trazo([(x - 0.27 * H, ys + 0.08 * H), (x - 0.09 * H, ys + 0.09 * H)], 0.075 * H))
    p.append(circ((hc[0] - 0.2 * rh, hc[1] + 0.35 * rh), rh * 0.85))
    return p


def aragorn(x):
    H = 100
    p, k = caminante(x, H, zancada=1.08)
    hc, rh, ys, yh = k["hc"], k["rh"], k["ys"], k["yh"]
    # capa de montaraz al viento
    p.append(poly((x - 0.07 * H, ys + 0.01 * H), (x + 0.06 * H, ys + 0.02 * H),
                  (x - 0.10 * H, 0.24 * H), (x - 0.34 * H, 0.30 * H), (x - 0.20 * H, 0.55 * H)))
    # espada envainada a la cadera, hacia atrás
    p.append(trazo([(x + 0.01 * H, yh + 0.06 * H), (x - 0.30 * H, yh - 0.25 * H)], 0.028 * H))
    p.append(trazo([(x + 0.02 * H, yh + 0.02 * H), (x - 0.03 * H, yh + 0.11 * H)], 0.022 * H))
    # melena
    p.append(poly((hc[0] - rh, hc[1] + 0.2 * rh), (hc[0] + 0.3 * rh, hc[1] + 0.9 * rh),
                  (hc[0] - 0.4 * rh, hc[1] - 1.6 * rh), (hc[0] - 1.3 * rh, hc[1] - 1.2 * rh)))
    return p


def gimli(x):
    H = 64
    p, k = caminante(x, H, cadera=0.44, cabeza=0.10, ancho=1.55, pie=0.09, zancada=0.95,
                     brazo_delantero=False)
    hc, rh, ys, sh = k["hc"], k["rh"], k["ys"], k["sh"]
    # casco
    p.append(ell((hc[0], hc[1] + 0.25 * rh), rh * 1.12, rh * 0.95).intersection(
        poly((hc[0] - 2 * rh, hc[1] + 0.1 * rh), (hc[0] + 2 * rh, hc[1] + 0.1 * rh),
             (hc[0] + 2 * rh, hc[1] + 3 * rh), (hc[0] - 2 * rh, hc[1] + 3 * rh))))
    p.append(trazo([(hc[0], hc[1] + 1.1 * rh), (hc[0] - 0.1 * rh, hc[1] + 1.45 * rh)], 0.03 * H))
    # barba hasta la tripa
    p.append(poly((hc[0] - 0.5 * rh, hc[1] - 0.3 * rh), (hc[0] + 1.15 * rh, hc[1] - 0.1 * rh),
                  (hc[0] + 0.95 * rh, ys - 0.30 * H), (hc[0] + 0.1 * rh, ys - 0.22 * H)))
    # hacha de doble filo al hombro
    a0, a1 = (x + 0.20 * H, k["yh"] + 0.12 * H), (x - 0.30 * H, hc[1] + 0.30 * H)
    p.append(trazo([a0, a1], 0.04 * H))
    p.append(trazo([sh, (x + 0.08 * H, ys - 0.12 * H), (a0[0] - 0.05 * H, a0[1] + 0.04 * H)], 0.07 * H))
    ang = math.degrees(math.atan2(a1[1] - a0[1], a1[0] - a0[0]))
    hoja = poly((0.0, 0.03 * H), (0.0, -0.03 * H), (0.20 * H, -0.12 * H), (0.23 * H, 0.0),
                (0.20 * H, 0.12 * H))
    cab = unary_union([hoja, affinity.scale(hoja, -1, 1, origin=(0, 0))])
    cab = affinity.rotate(cab, ang - 90, origin=(0, 0))
    p.append(affinity.translate(cab, a1[0] + 0.07 * H * math.cos(math.radians(ang + 180)),
                                a1[1] + 0.07 * H * math.sin(math.radians(ang + 180))))
    return p


def legolas(x):
    H = 104
    p, k = caminante(x, H, ancho=0.85, zancada=1.05)
    hc, rh, ys, yh = k["hc"], k["rh"], k["ys"], k["yh"]
    # melena larga y lisa
    p.append(poly((hc[0] - 0.8 * rh, hc[1] + 0.5 * rh), (hc[0] + 0.1 * rh, hc[1] + 0.95 * rh),
                  (hc[0] - 0.7 * rh, ys - 0.03 * H), (hc[0] - 1.25 * rh, ys - 0.01 * H)))
    # arco a la espalda (sólo la madera; la cuerda no se ve a tamaño de logo)
    p.append(arco((x + 0.08 * H, yh + 0.22 * H), 0.30 * H, 128, 232, 0.025 * H))
    # carcaj con plumas asomando por el hombro
    p.append(trazo([(x - 0.11 * H, yh + 0.12 * H), (x - 0.05 * H, ys + 0.10 * H)], 0.04 * H))
    for d in (-0.015, 0.012):
        p.append(trazo([(x - 0.05 * H + d * H, ys + 0.10 * H), (x - 0.07 * H + d * H, ys + 0.16 * H)],
                       0.016 * H))
    return p


def smeagol(x):
    S = 60
    p = []
    p.append(ell((x, 0.30 * S), 0.22 * S, 0.11 * S, 18))                     # lomo
    p.append(circ((x + 0.26 * S, 0.47 * S), 0.115 * S))                       # cabeza
    p.append(poly((x + 0.20 * S, 0.52 * S), (x + 0.14 * S, 0.62 * S), (x + 0.24 * S, 0.55 * S)))  # oreja
    p.append(poly((x + 0.33 * S, 0.53 * S), (x + 0.42 * S, 0.60 * S), (x + 0.36 * S, 0.50 * S)))  # oreja
    w = 0.045 * S
    p.append(trazo([(x + 0.14 * S, 0.36 * S), (x + 0.24 * S, 0.18 * S), (x + 0.36 * S, 0.02 * S)], w))  # brazo
    p.append(trazo([(x + 0.08 * S, 0.33 * S), (x + 0.12 * S, 0.14 * S), (x + 0.22 * S, 0.02 * S)], w))  # brazo
    p.append(trazo([(x - 0.15 * S, 0.24 * S), (x + 0.02 * S, 0.12 * S), (x - 0.10 * S, 0.02 * S)], w * 1.2))  # pierna
    p.append(trazo([(x - 0.18 * S, 0.27 * S), (x - 0.10 * S, 0.10 * S), (x - 0.26 * S, 0.02 * S)], w * 1.2))  # pierna
    p.append(trazo([(x - 0.13 * S, 0.02 * S), (x - 0.04 * S, 0.02 * S)], 0.035 * S))  # pies
    p.append(trazo([(x - 0.29 * S, 0.02 * S), (x - 0.20 * S, 0.02 * S)], 0.035 * S))
    return p


# Orden de marcha, de la cabeza a la cola: x de cada uno (la cola, a la izquierda).
FILA = [gandalf, frodo, sam, aragorn, gimli, legolas, smeagol]


def figura(fn, x=0.0):
    return unary_union(fn(x)).buffer(0.6).buffer(-0.6)   # suaviza uniones


def compania(con_smeagol=True, hueco=16.0, hueco_smeagol=55.0):
    """La fila, de derecha (cabeza) a izquierda, con huecos iguales entre siluetas."""
    out, borde = [], 0.0
    for fn in FILA:
        if fn is smeagol and not con_smeagol:
            continue
        g = figura(fn)
        gx0, _, gx1, _ = g.bounds
        sep = hueco_smeagol if fn is smeagol else (hueco if out else 0.0)
        g = affinity.translate(g, borde - sep - gx1)
        borde = g.bounds[0]
        out.append(g)
    return out


# ── SVG ─────────────────────────────────────────────────────────────────────
def _anillos(g):
    geoms = getattr(g, "geoms", [g])
    for pg in geoms:
        yield pg.exterior.coords
        for r in pg.interiors:
            yield r.coords


def path_d(geoms, top, dx=0.0, nd=1, tol=0.15):
    out = []
    for g in geoms:
        for ring in _anillos(g.simplify(tol, preserve_topology=True)):
            pts = [(round(x + dx, nd), round(top - y, nd)) for x, y in ring]
            out.append("M" + " ".join(f"{a:g},{b:g}" for a, b in pts[:-1]) + "Z")
    return "".join(out)


def bounds(geoms):
    u = unary_union(geoms)
    return u.bounds


# ── perfil NACA de 4 cifras, como suelo ─────────────────────────────────────
def naca4(m, p, t, c=1.0, n=160):
    """Contorno cerrado (extradós de BA a BS, intradós de vuelta)."""
    xs = [c * (1 - math.cos(math.pi * i / n)) / 2 for i in range(n + 1)]
    up, lo = [], []
    for x in xs:
        xc = x / c
        yt = 5 * t * c * (0.2969 * math.sqrt(xc) - 0.1260 * xc - 0.3516 * xc ** 2
                          + 0.2843 * xc ** 3 - 0.1036 * xc ** 4)
        if xc < p:
            yc = m * c / p ** 2 * (2 * p * xc - xc ** 2) if p else 0.0
            dy = 2 * m / p ** 2 * (p - xc) if p else 0.0
        else:
            yc = m * c / (1 - p) ** 2 * ((1 - 2 * p) + 2 * p * xc - xc ** 2)
            dy = 2 * m / (1 - p) ** 2 * (p - xc)
        th = math.atan(dy)
        up.append((x - yt * math.sin(th), yc + yt * math.cos(th)))
        lo.append((x + yt * math.sin(th), yc - yt * math.cos(th)))
    return up, lo


def sobre_perfil(figs, m=0.04, p=0.4, t=0.12, margen=0.12):
    """Coloca la fila sobre el extradós de un NACA mpxx que la abarca con margen."""
    u = unary_union(figs)
    x0, _, x1, _ = u.bounds
    c = (x1 - x0) * (1 + 2 * margen)
    xa = x0 - (x1 - x0) * margen
    up, lo = naca4(m, p, t, c)
    up = [(x + xa, y) for x, y in up]
    lo = [(x + xa, y) for x, y in lo]
    ala = Polygon(up + lo[::-1]).buffer(0)
    lin = LineString(up)

    def y_en(x):
        hit = lin.intersection(LineString([(x, -1e4), (x, 1e4)]))
        return max(pt.y for pt in getattr(hit, "geoms", [hit]))

    out = []
    for g in figs:
        gx0, _, gx1, _ = g.bounds
        xm = (gx0 + gx1) / 2
        y = min(y_en(gx0 + 0.25 * (gx1 - gx0)), y_en(gx1 - 0.25 * (gx1 - gx0)), y_en(xm))
        out.append(affinity.translate(g, 0, y - 1.0).difference(ala))
    return out, ala


# ── la Compañía de origen/compania_blender.png (vectorizada en compania.wkt) ──
# Coordenadas de la imagen en píxeles, con y = -fila. Ver vectorizar.py.
from pathlib import Path as _Path   # noqa: E402

from shapely import wkt as _wkt     # noqa: E402
from shapely.geometry import box as _box   # noqa: E402

_ORIGEN = _Path(__file__).resolve().parent / "origen"

# Cresta del suelo, medida en los huecos entre personajes (x, fila de la imagen).
CRESTA = [(70, 404), (280, 324), (510, 305), (630, 304), (780, 280), (890, 278), (1040, 272), (1205, 276)]

# Franjas de x (píxeles de la imagen) donde cae el centro de cada personaje del repositorio.
# SAM va con Bill, el poni: los une el ronzal y en la historia es él quien lo lleva.
FRANJAS = {"ARAGORN": (60, 284), "SAM": (284, 506), "GIMLI": (780, 895),
           "LEGOLAS": (896, 985), "FRODO": (985, 1045), "GANDALF": (1045, 1215)}
CORTE = 6.0      # px por encima de la cresta: separa a los que se tocan por los pies


def _cresta_fila(x):
    """Fila de la cresta en x, interpolada y suavizada con una media móvil de 60 px."""
    pts = sorted(CRESTA)
    def lin(v):
        if v <= pts[0][0]:
            return pts[0][1]
        if v >= pts[-1][0]:
            return pts[-1][1]
        for (a, fa), (b, fb) in zip(pts, pts[1:]):
            if a <= v <= b:
                return fa + (fb - fa) * (v - a) / (b - a)
    n = 30
    ws = [math.cos(math.pi * k / (2 * n + 2)) ** 2 for k in range(-n, n + 1)]
    return sum(w * lin(x + k) for w, k in zip(ws, range(-n, n + 1))) / sum(ws)


def compania_imagen():
    return _wkt.loads((_ORIGEN / "compania.wkt").read_text())


def _bajo_cresta(x0, x1, desfase):
    xs = [x0 + (x1 - x0) * i / 240 for i in range(241)]
    pts = [(x, -(_cresta_fila(x) + desfase)) for x in xs]
    return Polygon(pts + [(x1, -2000), (x0, -2000)])


def friso_imagen(banda=9.0):
    """La silueta con el suelo reducido a una banda de 'banda' px bajo la cresta."""
    g = compania_imagen()
    x0, _, x1, _ = g.bounds
    f = g.difference(_bajo_cresta(x0 - 10, x1 + 10, banda)).buffer(0)
    return unary_union([p for p in getattr(f, "geoms", [f]) if p.area > 30])


def personaje_imagen(nombre):
    """Un personaje: la pieza conexa cuyo centro cae en su franja, con el suelo en y = 0."""
    a, b = FRANJAS[nombre]
    g = compania_imagen()
    x0, _, x1, _ = g.bounds
    arriba = g.difference(_bajo_cresta(x0 - 10, x1 + 10, -CORTE))
    piezas = [p for p in getattr(arriba, "geoms", [arriba]) if p.area > 60 and a <= p.centroid.x < b]
    if len(piezas) != 1:
        raise ValueError(f"{nombre}: {len(piezas)} piezas en la franja {a}-{b}")
    p = piezas[0]
    xm = p.centroid.x
    return affinity.translate(p, -p.bounds[0], _cresta_fila(xm) - CORTE)
