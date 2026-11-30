"""
tests/test_sam_gardener.py
==========================
``SAM.Gardener.create_final_tensor_scored`` / ``reduce_dataset_per_frequency``
(fixes of 30/11/2026):

* an integer ``sol`` dropped the channel axis and failed unpacking it;
* numpy inputs were rejected (only torch was accepted);
* the scores after reducing were computed on column ``-c`` — the x
  coordinate for the first output — instead of the output column.
"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")

from FotR import SAM


def _data(n_pts=200, n_cases=3, n_out=2, seed=0):
    rng = np.random.default_rng(seed)
    ptos = rng.random((n_pts, 2))
    flcc = rng.random((n_cases, 1))
    out = rng.normal(size=(n_pts, n_cases, n_out))
    out[: n_pts // 2, :, 0] = 0.0            # a crowded bin in output 0
    return ptos, flcc, out


@pytest.mark.parametrize("sol", [0, 1, [1], "all"])
def test_scored_tensor_accepts_numpy_and_any_sol(sol):
    ptos, flcc, out = _data()
    res = SAM.Gardener.create_final_tensor_scored(ptos, flcc, out, "inv", sol=sol)
    n_sel = 2 if sol == "all" else 1
    assert res["tensor"].shape == (200 * 3, 2 + 1 + n_sel)
    assert res["score"].shape == (200 * 3, n_sel)


def test_reduced_scores_use_the_output_column(tmp_path):
    ptos, flcc, out = _data()
    res = SAM.Gardener.create_final_tensor_scored(ptos, flcc, out, "inv", sol=0)
    torch.manual_seed(0)
    red = SAM.Gardener.reduce_dataset_per_frequency(
        res, lim=50, reduce_factor=0.5, plot_path=str(tmp_path),
    )
    n_in = res["info"]["ninputs"]
    expected, _ = np.histogram(red["tensor"][:, n_in].numpy(), bins=100)
    assert np.array_equal(red["n_vec"][0].numpy(), expected)
    assert (tmp_path / "hist_dataset_reduced.png").is_file()
