"""
tests/test_sam_dictvisualizer.py
================================
``SAM.DictVisualizer.plot_graph`` (fix of 30/11/2026): nodes were
identified by their text, so equal keys or values in different branches
merged into one node, and the layout was random.
"""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

pytest.importorskip("networkx")

from FotR import SAM


def _positions(fig):
    pts = fig.axes[0].collections[0].get_offsets()
    return [tuple(p) for p in pts]


def test_equal_texts_stay_apart_and_layout_is_stable():
    d = {"case_1": {"mach": 0.3, "aoa": 0}, "case_2": {"mach": 0.3, "aoa": 2}}
    fig = SAM.DictVisualizer.plot_graph(d)
    # 2 cases + 2 x (2 keys + 2 values) = 10 nodes; by text there would be 7.
    assert len(_positions(fig)) == 10
    again = SAM.DictVisualizer.plot_graph(d)
    assert _positions(fig) == _positions(again)
    plt.close("all")
