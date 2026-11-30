"""
tests/test_sam_weapons_fixes.py
===============================
``SAM.Weapons`` / ``SAM.DifferentialOperators`` fixes of 30/11/2026:

* the nearest-neighbour chain of ``sort_closed_curve_by_kdtree`` left the
  points it skipped at the tail (on the rans5 aerofoil the route was twice
  as long, with jumps of 0.33 m); they are now re-inserted;
* ``sort_points_by_hull_projection`` projected with a Python double loop;
* ``finite_diff_derivative`` was not second order on uneven spacing, and
  its second derivative did not converge on irregular nodes;
* ``jacobian`` / ``divergence`` failed on list input.
"""

import numpy as np
import pytest
from scipy.spatial import KDTree

from FotR import SAM


def _closed_length(p):
    return np.linalg.norm(np.diff(np.vstack([p, p[:1]]), axis=0), axis=1).sum()


def test_reinsert_stragglers_repairs_a_broken_chain():
    t = np.linspace(0, 2 * np.pi, 200, endpoint=False)
    pts = np.c_[np.cos(t), 0.2 * np.sin(t)]
    good = np.arange(200)
    broken = np.r_[good[:50], good[70:], good[50:70]]     # 20 points skipped
    assert _closed_length(pts[broken]) > 1.3 * _closed_length(pts[good])
    fixed = SAM.Weapons._reinsert_stragglers(pts, broken, KDTree(pts))
    assert sorted(fixed.tolist()) == good.tolist()
    assert _closed_length(pts[fixed]) == pytest.approx(_closed_length(pts[good]))


def _projection_loop(points, hull_pts):
    """The former double loop, kept here as the reference."""
    diffs = np.diff(hull_pts, axis=0)
    seg_len = np.linalg.norm(diffs, axis=1)
    s_hull = np.concatenate(([0.0], np.cumsum(seg_len)))
    out = np.zeros(len(points))
    for i, p in enumerate(points):
        best_d, best_s = np.inf, 0.0
        for j in range(len(hull_pts) - 1):
            a, ab = hull_pts[j], hull_pts[j + 1] - hull_pts[j]
            den = ab @ ab
            if den == 0:
                continue
            t = np.clip((p - a) @ ab / den, 0.0, 1.0)
            d = np.linalg.norm(p - (a + t * ab))
            if d < best_d:
                best_d, best_s = d, s_hull[j] + t * seg_len[j]
        out[i] = best_s
    return out


def test_polyline_projection_matches_the_former_loop():
    rng = np.random.default_rng(0)
    line = np.cumsum(rng.random((40, 2)), axis=0)
    pts = line[0] + rng.random((300, 2)) * (line[-1] - line[0])
    assert np.allclose(SAM.Weapons._project_on_polyline(pts, line),
                       _projection_loop(pts, line))


def test_hull_projection_orders_every_point():
    t = np.linspace(0, 2 * np.pi, 300, endpoint=False)
    pts = np.c_[np.cos(t), 0.5 * np.sin(t)]
    shuffled = pts[np.random.default_rng(0).permutation(300)]
    _, order = SAM.Weapons.sort_points_by_hull_projection(shuffled, alpha=0.5)
    assert sorted(order.tolist()) == list(range(300))


@pytest.mark.parametrize("n", [100, 400])
def test_finite_diff_derivative_on_uneven_spacing(n):
    torch = pytest.importorskip("torch")
    x = np.linspace(0, 1, n) ** 2                       # graded grid
    X, f = torch.tensor(x[:, None]), torch.tensor(np.sin(3 * x))
    d1 = SAM.Weapons.finite_diff_derivative(X, f, 1)[:, 0].numpy()
    d2 = SAM.Weapons.finite_diff_derivative(X, f, 2)[:, 0].numpy()
    err1 = np.abs(d1 - 3 * np.cos(3 * x)).max()
    err2 = np.abs(d2[1:-1] + 9 * np.sin(3 * x[1:-1])).max()
    assert err1 < 60.0 / n ** 2           # second order
    assert err2 < 20.0 / n                # at least first order


def test_jacobian_and_divergence_accept_lists():
    rng = np.random.default_rng(0)
    X = rng.random((60, 2))
    U = np.stack([2 * X[:, 0], 3 * X[:, 1]])[:, :, None]        # (2, 60, 1)
    J = SAM.DifferentialOperators.jacobian(X.tolist(), U.tolist())
    div = SAM.DifferentialOperators.divergence(X.tolist(), U.tolist())
    assert J.shape == (2, 2, 60, 1)
    assert np.allclose(div, 5.0, atol=1e-6)
