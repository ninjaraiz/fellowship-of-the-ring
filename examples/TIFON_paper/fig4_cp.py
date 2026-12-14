"""Figure 4 of the TIFON database paper: pressure coefficient at three conditions.

Reads the published surface file of the database (pyLOM format) with FRODO's
PYLOM reader and writes C_p on the upper and lower surfaces against x/c for the
subsonic, transonic and supersonic conditions of the figure. x/c is measured from
the leading edge of the mesh, which lies slightly ahead of -c/2.

Run from the root of the paper sources so that the files land in fig/cp:

    python fig4_cp.py --surface CADGroup_3_stage_1_reordered.h5
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from FotR.characters.readers.pylom import PYLOMReader

SURFACE = Path("/home/airbus/CETACEO_cp_interp/DATA/TIFON/rans5/outputs/CADGroup_3_stage_1_reordered.h5")
CHORD = 0.3425
GAMMA = 1.4
CASES = {"sub": (0.54, 3.3), "tra": (0.86, 3.3), "sup": (1.39, 0.02)}  # (M, alpha in degrees)

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--surface", type=Path, default=SURFACE)
parser.add_argument("--out", type=Path, default=Path("fig/cp"))
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)

reader = PYLOMReader(root_dir=str(args.surface.parent), file=args.surface.name)
reader.parse_simulation_dirs()
reader.extract_inputs(keys_inputs={"ptos": "xyz", "aoa": "aoa", "mach": "mach"})
reader.extract_outputs({"cp": "BoundaryValues_CoefPressure"})
xyz = reader.data_dict["inputs"]["ptos"]
aoa = reader.data_dict["inputs"]["aoa"].ravel()
mach = reader.data_dict["inputs"]["mach"].ravel()
cp = reader.data_dict["outputs"]["cp"]

# The points run along the contour from the leading edge; the trailing edge
# (largest x) splits them into the two surfaces.
x, z = xyz[:, 0], xyz[:, 2]
xc = (x - x.min()) / CHORD
ite = int(np.argmax(x))
first, second = np.arange(0, ite + 1), np.arange(ite, len(x))
upper, lower = (first, second) if z[first].mean() > 0 else (second, first)
assert z[upper].mean() > 0 > z[lower].mean()


def cp_crit(m):
    """Critical pressure coefficient (local Mach number 1, isentropic)."""
    return 2 / (GAMMA * m**2) * (((2 + (GAMMA - 1) * m**2) / (GAMMA + 1)) ** (GAMMA / (GAMMA - 1)) - 1)


for tag, (m0, a0) in CASES.items():
    k = int(np.argmin(np.abs(mach - m0) + np.abs(aoa - a0)))
    print(f"[{tag}] M = {mach[k]:.4f}, alpha = {aoa[k]:.4f} deg, Cp* = {cp_crit(mach[k]):.3f}")
    for side, idx in (("upper", upper), ("lower", lower)):
        o = idx[np.argsort(xc[idx])]
        pd.DataFrame({"xc": xc[o], "cp": cp[o, k]}).to_csv(
            args.out / f"cp_{tag}_{side}.dat", sep=" ", index=False, float_format="%.6f")
        far = xc[o] > 0.001  # outside the overshoots of the first faces
        print(f"  {side}: Cp in [{cp[o, k][far].min():.3f}, {cp[o, k][far].max():.3f}] for x/c > 0.001")
