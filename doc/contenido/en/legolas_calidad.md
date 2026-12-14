# Quality

Seven per-cell metrics, computed with numpy alone the first time they are requested: 1.3 s for the
turbine g4 and 5 s for the sphere's 260,000 hexahedra.

```python
print(lg.quality)                          # table, histograms and warnings
lg.quality.worst('scaled_jacobian', 10)    # the worst cells, with their file number
lg.quality.field('jacobian_ratio')         # one value per cell
lg.quality.issues()                        # same format as census.check()
```

| Metric | What it measures | Better | Warning / error |
|---|---|---|---|
| `scaled_jacobian` | minimum of det J / (‖∂ξ‖‖∂η‖‖∂ζ‖): 1 for a cube, 0 when flat, negative when inverted | high | < 0.2 / ≤ 0 |
| `jacobian_ratio` | min det J / max det J within the cell: what PyHOPE prints as «scaled Jacobian». Hexahedra only | high | < 0.05 / ≤ 0 |
| `aspect_ratio` | longest edge / shortest edge | low | — (very large values are normal in boundary layers) |
| `skewness` | equiangular skewness of the worst face, 0 to 1 | low | > 0.95 |
| `non_orthogonality` | angle between an interior face's normal and the line joining the centroids | low | > 80° |
| `volume_ratio` | largest volume jump to a neighbour | low | > 20 |
| `volume` | cell volume | — | — |

## Where it is evaluated

In order-N hexahedra, the Jacobian is evaluated at the (N+1)³ Gauss–Lobatto points from the
Lagrange interpolant through the geometric nodes, which every format places equispaced; for N = 1
those points are the corners. The volume is the quadrature of det J at those points. In linear
tetrahedra, prisms and pyramids, the three edges at each corner are used, normalised so the regular
cell gives 1 (the pyramid apex has four and is skipped).

> [!NOTE]
> VTK and gmsh number the prism with opposite orientation, so in one format every prism may come
> out «left-handed». Each block adopts its majority's orientation and only the minority comes out
> negative; if a whole block is flipped, an `info` warning says so. This always happens with the
> TIFON meshes (CODA prisms, gmsh 2.2) and is not an error.

## Validation

- Turbine g1, g2 and g4: minimum `jacobian_ratio` 0.46, no negative cells, the same as PyHOPE
  reports (0.4–0.5). The worst cells sit in the corners of the O-mesh around the rotor (x = 3.66).
- Sphere `my_ESPHERE_1`: `jacobian_ratio` ≈ 0.074 in **every** cell. The mesh consists of
  tetrahedra split into four hexahedra, and a hexahedron cut from a regular tetrahedron gives
  exactly 0.0741, with skewness 1/3 and scaled Jacobian 0.707. That is why the warning fires at
  0.05 rather than 0.1.

In the viewer, the colour selector paints surfaces and cuts by any of these metrics, with a p1–p99
range by default so a few extreme cells do not flatten the scale. The ten worst cells are listed
below the legend; selecting one moves the cutting plane to it.
