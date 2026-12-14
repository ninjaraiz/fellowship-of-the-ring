"""Figure 2 of the TIFON database paper: sampling of the flow conditions.

Rebuilds with GANDALF the two Halton batches of the database (seed 42), identifies
them among the 280 cases of rans5 together with the 100 selected candidates, and
writes the conditions of each set and the marginal histograms of the Mach number
and the angle of attack.

Run from the root of the paper sources so that the files land in fig/sampling:

    python fig2_sampling.py --data <data_TIFON>
"""
import argparse
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

from FotR import GANDALF

DATA = Path("/home/m.jaraiz/Documentos/DATASETS/data_TIFON")

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--data", type=Path, default=DATA)
parser.add_argument("--out", type=Path, default=Path("fig/sampling"))
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)

cases = pd.read_csv(args.data / "rans5" / "metadata" / "df_cases.csv")
post = pd.read_csv(args.data / "rans5" / "metadata" / "df_post.csv", index_col=0)
chk = cases.merge(post, on="folder", suffixes=("", "_post"))
assert len(chk) == len(cases) == len(post)
assert np.allclose(chk[["aoa", "mach", "re"]].values, chk[["aoa_post", "mach_post", "re_post"]].values)
P = cases[["aoa", "mach"]].values


def halton(bounds, n):
    """Conditions of a Halton batch, as GANDALF defines the cases."""
    with tempfile.TemporaryDirectory() as tmp:
        g = GANDALF(tmp, eq_type="rans", num_stages=2, version="flowsimulator2024")
        g.define_cases(method="Halton", bounds=bounds, n_samples=n, peak_ranges=None, seed=42)
        return g.df_cases[["AoA", "Mach"]].values


def member(A):
    """Cases of rans5 that coincide with a row of A."""
    return np.min(np.abs(P[:, None, :] - A[None]).max(-1), axis=1) < 1e-6


batch = np.full(len(cases), -1)
batch[member(halton({"AoA": (0.0, 5.0), "Mach": (0.3, 1.5)}, 100))] = 0
batch[member(halton({"AoA": (0.0, 5.0), "Mach": (0.8, 1.1)}, 80))] = 1
sel = pd.read_csv(args.data / "propuestas_INTA" / "candidates_top100_stage0.csv")
batch[member(sel[["aoa", "mach"]].values)] = 2
assert (batch >= 0).all() and np.bincount(batch).tolist() == [100, 80, 100], np.bincount(batch + 1)

for b in range(3):
    m = batch == b
    pd.DataFrame({"mach": cases.mach[m], "aoa": cases.aoa[m], "re": cases.re[m]}).to_csv(
        args.out / f"cases_batch{b}.dat", sep=" ", index=False, float_format="%.6f")

# Re is proportional to M at the fixed altitude: this factor sets the upper axis.
print(f"Re/M = {float((cases.re / cases.mach).mean()):.6e}")

mbins = np.arange(0.3, 1.5001, 0.1)
abins = np.arange(0.0, 5.0001, 0.5)
for name, bins in (("mach", mbins), ("aoa", abins)):
    rows = {"left": bins[:-1], "right": bins[1:]}
    for b in range(3):
        rows[f"n{b}"] = np.histogram(cases[name][batch == b], bins=bins)[0]
    df = pd.DataFrame(rows)
    df["centre"] = 0.5 * (df.left + df.right)
    df.to_csv(args.out / f"hist_{name}.dat", sep=" ", index=False, float_format="%.3f")
    print(name, df[["n0", "n1", "n2"]].sum(1).tolist())

m = cases.mach
print("regimes:", (m < 0.8).sum(), ((m >= 0.8) & (m <= 1.1)).sum(), (m > 1.1).sum())
for b in range(3):
    s = batch == b
    print(f"set {b}: M<0.8 {(m[s] < 0.8).sum()}, band {((m[s] >= 0.8) & (m[s] <= 1.1)).sum()}, "
          f"M>1.1 {(m[s] > 1.1).sum()}, aoa>3 {(cases.aoa[s] > 3).sum()}")
