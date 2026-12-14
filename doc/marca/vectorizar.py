"""Vectoriza origen/compania_blender.png en origen/compania.wkt. Se ejecuta una vez.

    uv run --no-project --with scikit-image --with shapely --with pillow python doc/marca/vectorizar.py

La captura es una silueta gris (#A1A3A4) sobre el fondo gris de Blender (#3F3F3F) con su
cuadrícula. El contorno se toma a media altura entre los dos grises con marching squares,
que aprovecha el suavizado de los bordes para situarlo con precisión de subpíxel. Las
coordenadas son las de la imagen en píxeles, con y = -fila (hacia arriba).
"""
from pathlib import Path

import numpy as np
from PIL import Image
from shapely import wkt
from shapely.geometry import Polygon
from skimage.measure import find_contours

AQUI = Path(__file__).resolve().parent
FONDO, SILUETA = 63.0, 162.0          # grises medidos en la captura


def main():
    g = np.asarray(Image.open(AQUI / "origen" / "compania_blender.png").convert("L"), dtype=float)
    t = np.pad(np.clip((g - FONDO) / (SILUETA - FONDO), 0, 1), 1)
    polys = []
    for c in find_contours(t, 0.5):
        if len(c) < 8:
            continue
        p = Polygon([(x - 1, -(y - 1)) for y, x in c]).buffer(0)
        if p.area > 4:                    # fuera motas de la cuadrícula
            polys.append(p)
    polys.sort(key=lambda p: -p.area)
    geom = Polygon()
    for p in polys:                       # par-impar: los huecos se restan
        geom = geom.symmetric_difference(p)
    geom = geom.simplify(0.25, preserve_topology=True)
    (AQUI / "origen" / "compania.wkt").write_text(wkt.dumps(geom, rounding_precision=2) + "\n")
    print("escrito origen/compania.wkt", [round(v, 1) for v in geom.bounds])


if __name__ == "__main__":
    main()
