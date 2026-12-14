"""Figure 3 of the TIFON database paper: convergence of the database.

Opens rans5 with FRODO (CODA format) and reads the monitors of every case with its
residuals piece. For each case, the residual reduction is the final residual of
stage 1 divided by the free-stream residual (the initial one of stage 0), taking
the larger of momentum and energy. Writes the histogram of that reduction and,
for one representative case, the residual history and the deviation of the
integral coefficients from their final values, with the iterations at which the
residual and Cauchy criteria are met.

Run from the root of the paper sources so that the files land in fig/convergence:

    python fig3_convergence.py --data <data_TIFON> [--case aoa_3.3034_mach_0.8603]
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from FotR import FRODO
from FotR.characters.sam import SAM

DATA = Path("/home/m.jaraiz/Documentos/DATASETS/data_TIFON")
TOL = {"CoefLift": 1e-3, "CoefDrag": 1e-4, "CoefMomentY": 1e-3}  # Cauchy tolerances
WINDOW = 1000  # iterations of the Cauchy window
THRESH = 1e-5  # residual reduction threshold
RES = ("MomentumResidual", "EnergyStagnationDensityResidual")
STEP = 10  # every STEP-th iteration is written for the history plots

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--data", type=Path, default=DATA)
parser.add_argument("--case", default="aoa_3.3034_mach_0.8603",
                    help="representative case: the transonic one of Figure 4")
parser.add_argument("--out", type=Path, default=Path("fig/convergence"))
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)

db = FRODO(root_dir=str(args.data / "rans5"), format="CODA", initial_parse=True)
res = db.residuals

# Residual reduction of every case.
rows = []
for folder in sorted(db.sim_metadata):
    d0 = res.get_df_residuals_from_case(case_name=folder, stage=[0])
    d1 = res.get_df_residuals_from_case(case_name=folder, stage=[1])
    rows.append({"folder": folder, "iters": len(d1) - 1,
                 **{c: d1[c].iloc[-1] / d0[c].iloc[0] for c in RES}})
df = pd.DataFrame(rows)
r = df[list(RES)].max(axis=1).values
print(f"cases {len(df)}; reduction: median {np.median(r):.2e}, p90 {np.quantile(r, 0.9):.2e}, "
      f"max {r.max():.2e}; below {THRESH:g}: {(r <= THRESH).sum()}")
print(f"stage-1 iterations: mean {df.iters.mean():.0f}, std {df.iters.std():.0f}, "
      f"range {df.iters.min()}-{df.iters.max()}")

edges = np.arange(-10.0, -4.75, 0.25)
counts, _ = np.histogram(np.log10(r), bins=edges)
assert counts.sum() == len(r), "histogram range does not cover every case"
pd.DataFrame({"left": edges[:-1], "right": edges[1:], "centre": 0.5 * (edges[:-1] + edges[1:]),
              "n": counts}).to_csv(args.out / "hist_reduction.dat", sep=" ", index=False, float_format="%.3f")

# History of the representative case, normalized by the free-stream residuals.
d0 = res.get_df_residuals_from_case(case_name=args.case, stage=[0])
d1 = res.get_df_residuals_from_case(case_name=args.case, stage=[1])
hist = pd.DataFrame({"it": d1["Iteration"].values})
for c, tag in zip(RES, ("mom", "ene")):
    hist[tag] = d1[c].values / d0[c].iloc[0]
red = hist[["mom", "ene"]].max(axis=1).values
i_res = int(np.argmax(red <= THRESH))
assert red[i_res] <= THRESH, "the residual criterion is never met"

path = Path(db.sim_metadata[args.case]["path"]) / "output_1__monitors_wall_boundary_integrals.dat"
integ = SAM.Backpack.get_df_from_csv([str(path)])
assert len(integ) == len(hist), (len(integ), len(hist))
dev = pd.DataFrame({"it": hist.it})
ok = np.ones(len(integ), dtype=bool)
for c, tol in TOL.items():
    x = integ[c].values
    dev[c] = np.abs(x - x[-1])
    spread = pd.Series(x).rolling(WINDOW + 1).apply(lambda w: np.max(np.abs(w - w[-1])), raw=True).values
    ok &= spread <= tol
i_cau = int(np.argmax(ok))
assert ok[i_cau], "the Cauchy criterion is never met"
i_end = len(hist) - 1
print(f"{args.case}: residual criterion at iteration {i_res}, Cauchy at {i_cau}, last {i_end}")

keep = np.unique(np.r_[np.arange(0, len(hist), STEP), i_end])
hist.iloc[keep].to_csv(args.out / "history_residuals.dat", sep=" ", index=False, float_format="%.6e")
dev.iloc[keep].iloc[:-1].to_csv(args.out / "history_coefficients.dat", sep=" ", index=False,
                                float_format="%.6e")  # the last deviation is zero: off the log axis
with open(args.out / "history_events.tex", "w") as f:
    f.write(f"\\def\\convItRes{{{i_res}}}\n\\def\\convItCau{{{i_cau}}}\n\\def\\convItEnd{{{i_end}}}\n")
