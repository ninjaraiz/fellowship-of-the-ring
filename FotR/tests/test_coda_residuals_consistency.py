"""
tests/test_coda_residuals_consistency.py
=======================================
Fixes of 30/11/2026 in ``CODAResiduals`` (HANDOFF §14):

* ``integrals_convergence_criteria`` joined the integral monitors of every
  stage before taking the last N rows, so a short last stage borrowed rows
  from the previous one;
* ``plot_all_final_residuals`` dropped the SA residual by hand while
  ``update_converged_state`` kept it, so they disagreed on which cases had
  converged; ``mode="absolute"`` matched no column;
* ``plot_state_calculation`` only looked for ``ci.h5``. The method was
  removed on 11/12/2026 (the live monitor replaces it); the lookup of
  ``<ci_name>.h5`` lives on in ``coda_log.case_ci_file``.
"""

import os
import tempfile

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from FotR.characters.residuals.coda import CODAResiduals
from FotR.solver_tools.coda_log import case_ci_file

def _write_monitor(path, columns, rows):
    with open(path, "w") as fh:
        fh.write("# CODA monitor file\n")
        fh.write(" ".join(f'"{c}"' for c in columns) + "\n")
        for i, row in enumerate(rows):
            fh.write(" ".join([str(i)] + [str(v) for v in row]) + "\n")

def make_case(root, folder, sa_final, n_rows=(1500, 480), drag=(0.15, 0.09)):
    path = os.path.join(root, folder); os.makedirs(path, exist_ok=True)
    cols = ["Time", "DensityResidual", "TurbulentSANuTildeDensityResidual"]
    for s, n in enumerate(n_rows):
        rows = [[0.1 * i, 1.0 * 10 ** (-6 * i / (n - 1)), 1.0 if i < n - 1 else sa_final] for i in range(n)]
        _write_monitor(os.path.join(path, f"output_{s}__monitors_TimeIntegration.dat"), ["Iteration"] + cols, rows)
        _write_monitor(os.path.join(path, f"output_{s}__monitors_stage{s}InitialResidual.dat"), ["Iteration"] + cols, [[0.0, 1.0, 1.0]])
        _write_monitor(os.path.join(path, f"output_{s}__monitors_CFLRamp.dat"), ["Iteration", "SERReferenceDensityResidual"], [[1.0]])
        _write_monitor(os.path.join(path, f"output_{s}__monitors_wall_boundary_integrals.dat"), ["Iteration", "CoefDrag", "CoefLift"], [[drag[s], 0.5] for _ in range(n)])
    return path

class FakeDB:
    def __init__(self, root, sa_finals=(1e-8, 1e-1)):
        self.root_dir = root; self.format = "CODA"
        folders = [f"M_{m:.4f}" for m in (0.3, 0.5)]
        self.sim_metadata = {f: {"path": make_case(root, f, sa), "stages": {0: {}, 1: {}}} for f, sa in zip(folders, sa_finals)}
        self.metadata = {"folder_fmt": "M_{M:.4f}", "design_vars": ["M"], "num_stages": 2,
                         "df_cases": pd.DataFrame({"M": [0.3, 0.5], "folder": folders})}
        self.df_state = pd.DataFrame({"M": [0.3, 0.5], "stage": [2, 2], "case_idx": [0, 1]})


@pytest.fixture
def res(tmp_path):
    return CODAResiduals(FakeDB(str(tmp_path)))


def test_integrals_use_one_stage_only(res):
    """Stage 1 has 480 rows (CoefDrag 0.09); the last 1000 rows used to
    include 520 rows of stage 0 (0.15) and give 0.121."""
    mean, _ = res.integrals_convergence_criteria(iterations_back=1000)
    assert np.allclose(mean["CoefDrag"], 0.09)
    mean0, _ = res.integrals_convergence_criteria(iterations_back=1000, stage=0)
    assert np.allclose(mean0["CoefDrag"], 0.15)


def _starred(tmp_path, res, **kw):
    """Design values drawn as converged (``*``) in the 1-D plot."""
    res.plot_all_final_residuals(
        save_dir=str(tmp_path / "p"), mode="norm", stage=[1],
        lim_converged=1e-4, **kw,
    )
    stars = set()
    for line in plt.gcf().axes[0].get_lines():
        if line.get_marker() == "*":
            stars |= set(np.round(line.get_xdata(), 6).tolist())
    plt.close("all")
    return stars


def test_plot_and_update_classify_the_same_cases(res, tmp_path):
    """Case M=0.5 has a large final SA residual: neither method may call
    it converged with the default exclusions."""
    res.update_converged_state(threshold=1e-4)
    assert res.db.df_state["Converged"].tolist() == [1, 0]
    assert _starred(tmp_path, res) == {0.3}
    assert _starred(
        tmp_path, res,
        exclude_residuals=("MomentumYResidual", "TurbulentSANuTilde"),
    ) == {0.3, 0.5}


def test_plot_absolute_mode_finds_the_unsuffixed_columns(res, tmp_path):
    res.plot_all_final_residuals(
        save_dir=str(tmp_path / "abs"), mode="absolute", stage=[1],
    )
    assert os.path.isfile(tmp_path / "abs" / "residuals_all_cases.png")
    plt.close("all")


def test_ci_file_follows_the_run_script(tmp_path):
    case = tmp_path / "c"
    case.mkdir()
    assert case_ci_file(str(case)) == str(case / "ci.h5")
    (case / "run.py").write_text("x = 1\nci_name = 'inicio'\n")
    assert case_ci_file(str(case)) == str(case / "inicio.h5")


def test_plot_state_calculation_is_gone():
    # Replaced by monitor_cases (11/12/2026).
    assert not hasattr(CODAResiduals, "plot_state_calculation")


def test_print_non_converged_in_the_1d_view(res, tmp_path):
    """The 1-D branch returned before writing the CSV."""
    res.plot_all_final_residuals(
        save_dir=str(tmp_path / "p"), mode="norm", stage=[1],
        lim_converged=1e-4, print_non_converged=True,
    )
    plt.close("all")
    nc = pd.read_csv(os.path.join(res.db.root_dir, "metadata",
                                  "non_converged_cases.csv"))
    assert nc["M"].tolist() == [0.5]
