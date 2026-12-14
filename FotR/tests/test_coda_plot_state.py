"""``CODAReader.plot_state`` marks completion by shape and colour (14/12/2026).

It used to colour by ``RdYlGn`` alone, with a legend of three fixed colours
that did not match the per-stage colormap.
"""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from FotR.characters.readers.coda import CODAReader, _state_groups


def _labels(groups):
    return [g[2] for g in groups]


def test_groups_cover_every_case_once():
    stage = np.array([0, 1, 2, 3, 3, 1, 0, 3])
    groups = _state_groups(stage, 3)
    total = np.zeros(len(stage), dtype=int)
    for mask, _, _ in groups:
        total += mask
    assert (total == 1).all()
    assert _labels(groups) == [
        "0/3 not started (2)", "1/3 in progress (2)",
        "2/3 in progress (1)", "3/3 finished (3)",
    ]


def test_shape_tells_the_state_apart():
    groups = _state_groups(np.array([0, 1, 2]), 2)
    markers = [g[1]["marker"] for g in groups]
    assert markers == ["o", "^", "o"]
    # not started is hollow, finished is filled: same shape, different fill
    assert groups[0][1]["facecolors"] == "none"
    assert "facecolors" not in groups[2][1]


def test_in_progress_gets_darker_with_stages():
    groups = _state_groups(np.array([1, 2, 3]), 4)
    lum = [sum(g[1]["color"]) for g in groups]
    assert lum[0] > lum[1] > lum[2]


def test_absent_states_have_no_entry_and_outliers_are_kept():
    groups = _state_groups(np.array([2, 2, 5]), 2)
    assert _labels(groups) == ["2/2 finished (2)", "outside 0..2 (1)"]


@pytest.mark.parametrize("nvar", [1, 2, 3])
def test_plot_state_draws_every_case(nvar):
    rng = np.random.default_rng(0)
    names = ["M", "AoA", "Re"][:nvar]
    df = pd.DataFrame({v: rng.random(6) for v in names})
    df["stage"] = [0, 1, 2, 2, 1, 0]
    df["case_idx"] = range(6)
    db = CODAReader.__new__(CODAReader)
    db.metadata = {"num_stages": 2, "design_vars": names}
    db.df_state = df
    db.plot_state(figsize=(4, 3))
    ax = plt.gcf().axes[0]
    drawn = sum(len(c.get_offsets()) for c in ax.collections)
    assert drawn == 6
    assert ax.get_title() == "Status of cases - Finished cases 33.33%"
    plt.close("all")
