"""
tests/test_coda_stats_fixes.py
==============================
``CODAStats`` fixes of 30/11/2026: per-case tables carry ``df_case_idx``
(the ``df_cases`` number; ``case_idx`` is the position among the group's
extracted cases), and the ``.npz`` written with ``save_dir`` no longer has
``db.name``'s spaces in its file name.
"""

import os
import types

import matplotlib

matplotlib.use("Agg")

import numpy as np
import pandas as pd

from FotR.characters.stats.coda import CODAStats


def _db():
    rng = np.random.default_rng(0)
    group = {
        "Coord": rng.random((5, 3)),
        "FlCc": np.array([[0.1, 0.5], [0.2, 0.6], [0.3, 0.7]]),
        "Vars": {s: {"p": rng.random((5, 3))} for s in ("0", "1")},
    }
    return types.SimpleNamespace(
        name="FRODO Database",
        data_dict={"CADGroup_3": group},
        metadata={"design_vars": ["aoa", "mach"], "num_stages": 2},
        reader=types.SimpleNamespace(active_cases_idx={"CADGroup_3": [4, 17, 29]}),
    )


def test_per_case_tables_carry_the_df_cases_number(tmp_path):
    st = CODAStats(_db())
    table = st.compute_stats(id_group="3", stage=1, per_case=True)["table"]
    assert table["df_case_idx"].tolist() == [4, 17, 29]

    per_case = st.stage_difference_stats(id_group="3", stages=(0, 1))
    assert per_case["0_vs_1"]["per_case"]["df_case_idx"].tolist() == [4, 17, 29]

    res = st.stage_difference_stats_variable(
        id_group="3", stages=(0, 1), variable="p", save_dir=str(tmp_path),
    )
    assert res["0_vs_1"]["by_case"]["df_case_idx"].tolist() == [4, 17, 29]
    assert "dict_results_db_FRODO_Database_0_vs_1.npz" in os.listdir(tmp_path)
