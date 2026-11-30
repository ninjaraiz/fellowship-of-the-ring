"""
tests/test_sam_greengauss.py
============================
``SAM.Weapons.compute_3dgrad_greengauss`` on a linear field.

Green-Gauss with the face value taken as the mean of the two neighbouring
cells is exact for a linear field on the interior cells of a regular
triangulation (the two centroids are symmetric about the shared edge).
The method used to take the inward edge normal and to multiply by the
edge length twice, which gave about -0.4 instead of (2, 3) for 2x + 3y.
"""

import numpy as np
import pytest

torch = pytest.importorskip("torch")

from FotR import SAM


def _grid(n, plane="xy"):
    """Regular n x n grid of unit-square cells split into two triangles."""
    h = 1.0 / n
    xs = np.arange(n + 1) * h
    xx, yy = np.meshgrid(xs, xs, indexing="ij")
    nodes = np.column_stack([xx.ravel(), yy.ravel(), np.zeros(xx.size)])
    if plane == "xz":                       # same mesh, standing in x-z
        nodes = nodes[:, [0, 2, 1]]
    tris = []
    for i in range(n):
        for j in range(n):
            a = i * (n + 1) + j
            b, c, d = a + (n + 1), a + 1, a + (n + 1) + 1
            tris += [(a, b, d), (a, d, c)]
    return nodes, np.array(tris)


@pytest.mark.parametrize("n", [5, 10, 20])
def test_linear_field_is_exact_on_interior_cells(n):
    nodes, conec = _grid(n)
    nodes_t, conec_t = torch.tensor(nodes), torch.tensor(conec)
    nb = SAM.Weapons.build_element_neighbors(conec_t)
    cent = nodes[conec].mean(axis=1)
    # Two cases: 2x + 3y and -x + 0.5y.
    field = np.stack([2 * cent[:, 0] + 3 * cent[:, 1],
                      -cent[:, 0] + 0.5 * cent[:, 1]], axis=1)
    grad = SAM.Weapons.compute_3dgrad_greengauss(
        nodes_t, conec_t, nb, torch.tensor(field)[:, :, None]
    ).numpy()

    interior = (nb.numpy() >= 0).all(axis=1)
    assert interior.sum() > 0
    assert np.abs(grad[interior, 0] - [2.0, 3.0, 0.0]).max() < 1e-4
    assert np.abs(grad[interior, 1] - [-1.0, 0.5, 0.0]).max() < 1e-4


def test_gradient_follows_a_tilted_surface():
    """On a mesh in the x-z plane the gradient lies in x-z, whatever the
    orientation of the triangles."""
    nodes, conec = _grid(8, plane="xz")
    conec[::2] = conec[::2, ::-1]          # flip every other triangle
    nodes_t, conec_t = torch.tensor(nodes), torch.tensor(conec)
    nb = SAM.Weapons.build_element_neighbors(conec_t)
    cent = nodes[conec].mean(axis=1)
    field = 4 * cent[:, 0] - 2 * cent[:, 2]
    grad = SAM.Weapons.compute_3dgrad_greengauss(
        nodes_t, conec_t, nb, torch.tensor(field)[:, None, None]
    ).numpy()[:, 0]
    interior = (nb.numpy() >= 0).all(axis=1)
    assert np.abs(grad[interior] - [4.0, 0.0, -2.0]).max() < 1e-4
