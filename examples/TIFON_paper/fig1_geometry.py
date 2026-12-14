"""Figure 1 of the TIFON database paper: airfoil section, domain and mesh.

Reads the gmsh v2.2 mesh of the database with LEGOLAS and writes, for the
pgfplots panels of the paper, the airfoil contour, the cells of the symmetry
plane around the leading and trailing edges (in millimetres from each edge)
and a summary of the far-field circle and the maximum thickness.

Run from the root of the paper sources so that the files land in fig/geometry:

    python fig1_geometry.py --mesh <data_TIFON>/GCI/meshes/mesh_f22_v8_f0.75.msh
"""
import argparse
from pathlib import Path

import numpy as np

from FotR.characters.legolas.io.gmsh import read_msh22

DATA = Path("/home/m.jaraiz/Documentos/DATASETS/data_TIFON")
CHORD = 0.3425  # reference chord (m)
TRI, QUAD = 2, 3  # gmsh element types

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--mesh", type=Path, default=DATA / "GCI" / "meshes" / "mesh_f22_v8_f0.75.msh")
parser.add_argument("--out", type=Path, default=Path("fig/geometry"))
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)

# Cells by physical group: the plane y = 0 (triangles and quads of the
# SymmetryPlane group), the wall and the far field (quads of the extrusion).
msh = read_msh22(str(args.mesh))
X = msh["points"]
group = {name: tag for (dim, tag), name in msh["names"].items() if dim == 2}
cells = {(t, p): [] for t in (TRI, QUAD) for p in group.values()}
for etype, conn, phys, _ in msh["elements"]:
    for p in group.values():
        if (etype, p) in cells:
            cells[(etype, p)].append(conn[phys == p])
cells = {k: np.concatenate(v) if v else np.empty((0, 3 if k[0] == TRI else 4), int) for k, v in cells.items()}
on_plane = np.isclose(X[:, 1], 0.0)
tri = cells[(TRI, group["SymmetryPlane"])]
quad = cells[(QUAD, group["SymmetryPlane"])]
tri, quad = tri[on_plane[tri].all(1)], quad[on_plane[quad].all(1)]
wall = cells[(QUAD, group["Airfoil"])]
farfield = cells[(QUAD, group["FarField"])]
print(f"plane y=0: {len(tri)} triangles, {len(quad)} quads; wall {len(wall)}, far field {len(farfield)}")
P = X[:, [0, 2]]

# Airfoil contour: walk the wall edges that lie on the plane y = 0.
adj = {}
for q in wall:
    a, b = sorted(n for n in q if on_plane[n])
    adj.setdefault(a, []).append(b)
    adj.setdefault(b, []).append(a)
start = min(adj, key=lambda n: P[n, 0])
loop, prev, cur = [start], None, start
while True:
    nxt = [n for n in adj[cur] if n != prev][0]
    if nxt == start:
        break
    loop.append(nxt)
    prev, cur = cur, nxt
W = P[loop]
xle, xte = W[:, 0].min(), W[:, 0].max()
print(f"wall loop {len(loop)} nodes; LE {W[W[:, 0].argmin()]}, TE {W[W[:, 0].argmax()]}")


def write_loops(fname, polys, scale=1.0, shift=(0.0, 0.0), fmt="%.5f", last_blank=True):
    """Write closed polygons separated by blank lines (pgfplots 'x z' table)."""
    with open(args.out / fname, "w") as fh:
        fh.write("x z\n")
        for poly in polys:
            for p in list(poly) + [poly[0]]:
                fh.write((fmt + " " + fmt + "\n") % ((p[0] - shift[0]) * scale, (p[1] - shift[1]) * scale))
            if last_blank or poly is not polys[-1]:
                fh.write("\n")


write_loops("profile.dat", [W[::4]], fmt="%.6f", last_blank=False)  # every fourth node is enough to draw it

# Maximum thickness, from the upper and lower halves of the contour.
xs = np.linspace(xle, xte, 2001)
up, lo = W[W[:, 1] >= 0], W[W[:, 1] < 0]
zu = np.interp(xs, *up[np.argsort(up[:, 0])].T)
zl = np.interp(xs, *lo[np.argsort(lo[:, 0])].T)
k = np.argmax(zu - zl)
print(f"tmax {zu[k] - zl[k]:.5f} m at x={xs[k]:.4f} (t/c={(zu[k] - zl[k]) / CHORD:.4f})")


def detail(tag, x_ref, x0, x1, z0, z1):
    """Cells of the plane y = 0 inside a window, in mm from x_ref."""
    for kind, c in (("tri", tri), ("quad", quad)):
        pts = P[c]
        inside = ((pts[..., 0] > x0) & (pts[..., 0] < x1) & (pts[..., 1] > z0) & (pts[..., 1] < z1)).any(1)
        write_loops(f"mesh_{tag}_{kind}.dat", pts[inside], scale=1e3, shift=(x_ref, 0.0), fmt="%.4f")
        print(f"{tag}: {inside.sum()} {kind}")


detail("le", xle, xle - 0.0012, xle + 0.0032, -0.0014, 0.0014)
detail("te", xte, xte - 0.0032, xte + 0.0012, -0.0014, 0.0014)


def edge_contour(fname, x_ref, half_width=6e-3):
    """Open stretch of the contour within half_width of x_ref, in mm from it."""
    inside = np.abs(W[:, 0] - x_ref) < half_width
    order = np.roll(np.arange(len(W)), -int(np.argmin(inside)))  # start outside, so the stretch is contiguous
    pts = W[order[inside[order]]]
    with open(args.out / fname, "w") as fh:
        fh.write("x z\n")
        for p in pts:
            fh.write("%.4f %.4f\n" % ((p[0] - x_ref) * 1e3, p[1] * 1e3))


edge_contour("profile_mm_le.dat", xle)
edge_contour("profile_mm_te.dat", xte)

# Far-field circle.
F = np.unique(P[farfield].reshape(-1, 2), axis=0)
cx = 0.5 * (F[:, 0].max() + F[:, 0].min())
R = np.linalg.norm(F - [cx, 0.0], axis=1)
print(f"far field: centre x={cx:.4f}, R={R.mean():.4f} ({R.min():.4f}-{R.max():.4f})")
print(f"upstream {(xle - (cx - R.mean())) / CHORD:.2f}c, downstream {((cx + R.mean()) - xte) / CHORD:.2f}c, "
      f"transverse {R.mean() / CHORD:.2f}c")
