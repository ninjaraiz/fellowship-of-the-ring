"""
tests/test_sam_gmm.py
=====================
``SAM.Weapons.GMM`` fixes of 30/11/2026: a single-string ``groupby`` broke
the group name, and the global analysis wrote files even with
``save_pictures=False``; ``format_to_save=None`` now skips the table too.
"""

import os

import matplotlib

matplotlib.use("Agg")

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("sklearn")

from FotR import SAM


def _df():
    rng = np.random.default_rng(0)
    a = rng.normal(0, 1, (60, 2))
    b = rng.normal(5, 1, (60, 2))
    return pd.DataFrame({
        "x": np.r_[a[:, 0], b[:, 0]], "y": np.r_[a[:, 1], b[:, 1]],
        "grupo": ["g1"] * 60 + ["g2"] * 60,
    })


def test_single_string_groupby_and_pictures(tmp_path):
    out = SAM.Weapons.GMM(
        _df(), BIC_study=True, groupby="grupo", nclusters=2,
        features=["x", "y"], folder_to_save=str(tmp_path),
        n_components_range=range(1, 4), plot_global_analysis=False,
    )
    assert set(out["clusters_GMM"]) == {0, 1}
    pics = sorted(os.listdir(tmp_path / "pictures_case"))
    assert pics == ["GMM_g1.png", "GMM_g2.png"]


def test_nothing_written_without_save_pictures(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    SAM.Weapons.GMM(
        _df(), BIC_study=True, nclusters=2, features=["x", "y"],
        save_pictures=False, format_to_save=None, folder_to_save=str(tmp_path / "gmm"),
        n_components_range=range(1, 4),
    )
    assert not (tmp_path / "gmm").exists()
