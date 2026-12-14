# Resolution

Assesses a mesh before launching an LES: sizes, effective DG resolution, first cell and an
estimated y⁺. This is mesh design, not post-processing: the actual y⁺ comes from the wall shear
stress of an `.hsol`.

```python
lg.resolution.sizes(p=3)                         # h, h_min, h_max, anisotropy, Δ = h/(p+1)
lg.resolution.wall('esphere_surface', p=3)        # first cell, first node, tangential sizes
lg.resolution.yplus('esphere_surface', Re=400, p=3,
                    correlation='laminar', flow_dir=[1, 0, 0])
print(lg.resolution.report(walls='esphere_surface', p=3, Re=400, correlation='laminar'))
lg.viewer.show(fields=lg.resolution.fields(p=3, walls='esphere_surface', Re=400))
```

| Quantity | What it is |
|---|---|
| `h`, `h_min`, `h_max` | V^(1/3), and the smallest and largest of a hexahedron's three lengths (mean of its four edges in each direction, following curved nodes). In linear cells, the shortest and longest edge |
| `delta` | h/(p+1): effective resolution of a DG element with (p+1)³ degrees of freedom |
| `y1` | wall-cell thickness, measured along the wall normal |
| `y1_dof` | height of the first solution node: the first interior Gauss–Lobatto point of order p (0.5·y1 for p = 2; 0.276 for p = 3; 0.173 for p = 4) |
| `dt1`, `dt2` | lengths of the wall face in its two directions, divided by p+1 if p is given |
| `growth` | thickness ratio between consecutive cells of the stack over each face, following opposite faces |

## Estimated wall units

With U = 1 and ν = L/Re, a length y is y·Re·√(Cf/2)/L in wall units. Cf comes from a flat-plate
correlation: turbulent, 0.026·Re_x^(−1/7), or laminar (Blasius), 0.664·Re_x^(−1/2). Re_x uses each
face's distance to the leading edge (the zone's most upstream corner) if `flow_dir` is given, and
L otherwise.

The report compares against the usual targets for wall-resolved LES (Piomelli & Chasnov 1996;
Georgiadis, Rizzetta & Fureby 2010): y⁺ ≤ 1, Δx⁺ between 50 and 150 and Δz⁺ between 15 and 40, and
gives the percentage of faces within each range.

> [!WARNING]
> It is an estimate for sizing the first cell, not a flow prediction: at a stagnation point or in a
> separated region it fails by construction.

> [!NOTE]
> Sphere `my_ESPHERE_1` (v2g2, D = 1, Re = 400, laminar, p = 3): first cell from 0.057 to 0.19 D;
> first solution node from 0.016 to 0.052 D, with estimated y⁺ from 0.86 to 5.3 (median 1.9).
> Tangential node spacing ≈ 0.03 D. Δ from 0.017 next to the sphere to 0.65 at the outer boundary.

`fields()` returns per-cell arrays ready for `lg.viewer.show(fields=...)`: size, anisotropy, Δ and,
with walls, first-cell height and estimated y⁺ (NaN away from the wall).
