# Census

Sizes, element types, zones and, above all, boundary conditions.

| Field | What it is |
|---|---|
| `cells` | elements per type and geometric order |
| `boundaries` | per BC: declared type, number of faces, area (following high-order nodes) and `interior_faces` |
| `interior_faces` | faces of that BC with a cell on both sides: an interior zone (in HOPR, `BCType` 100), not a boundary |
| `exterior_faces` | faces with a single cell: the actual domain boundary |
| `unassigned_faces` | exterior faces in no BC. Should be 0: the solver will not know what to do with them |
| `nonmanifold_faces` | faces shared by more than two cells: broken mesh |
| `orphan_nodes` | nodes no cell uses. With HEXA_20 they are the edge nodes, since only corners are stored |

> [!NOTE]
> Areas give away a wrong node order: high-order faces twist and the area grows. With the turbine
> g4 in ANSA's `.msh`, the `inlet` area comes out as 8.86 instead of 4.88.

## Checks

Each check returns its numbers and an `issues` list with level `error` (HORSES3D or PyHOPE stop, or
the mesh is broken), `warning` (likely error) or `info`. `check()` gathers them, errors first, and
`check_report()` prints them.

```python
lg.census.check_bcs(control='wind_turbine.control', ini='parameter.ini')
lg.census.watertight()
lg.census.duplicates()
lg.census.compare('Wind_turbine_disk_fluid_g4.cgns')
print(lg.census.check_report(control=..., ini=...))
```

| Check | What it looks at |
|---|---|
| `check_bcs` | the mesh zones against the `#define boundary` blocks of the `.control` (several zones per block, joined with `__`) and the `BoundaryName`/`BoundaryType` of `parameter.ini`, case-insensitively (HOPR writes `sidea` and ANSA `sideA`) |
| `watertight` | the domain skin: exterior faces with no BC, faces shared by more than two cells, skin edges with a single face (holes) or more than two, faces in two BCs, half-interior BCs |
| `duplicates` | distinct nodes at the same position. Separates high-order ones (harmless), **cracks** (two overlapping exterior faces: the domain is cut) and **collapsed cells** |
| `compare` | two meshes cell by cell, matched by the centroid of their corners (independent of each file's numbering), and BC by BC: faces and areas |

## check_bcs rules

| Rule | Level | Reason |
|---|---|---|
| zone with faces and no `type` in the control | error | HORSES3D stops. **Interior zones too**: they need a `type` even though it is never applied (`FreeSlipWall` will do) |
| zone with no faces (such as `fluid` in the sphere) | info | HORSES3D does not create the zone |
| interior zone with type other than 100 in the ini | error | PyHOPE stops with «internal face with multiple BCs» |
| type 100 on a skin zone | error | 100 is only for faces with a cell on each side |
| `.cgns`/`.msh` zone without `BoundaryName` | error | PyHOPE needs it; with an already converted `.h5` it drops to warning |
| name in a file that is not in the mesh | warning | harmless for the solver, but usually means the file belongs to another mesh |

> [!NOTE]
> Real case: the turbine's `wind_turbine.control` and `parameter.ini` belong to the mesh with the
> **hollow** disk (`empty`), with which they pass cleanly. Against the **filled** mesh (`fluid`),
> `check_bcs` gives the same error as PyHOPE: `disk_side` is interior and has type 5 instead of
> 100. It also warns that `disk_upstream` and `disk_downstream` do not exist in that mesh.

In the same turbine, the g2 `.cgns` has 2980 repeated high-order nodes, in 1948 groups, and no
cracks: they are the ones PyHOPE merges (322,297 nodes against 319,317 in the `.h5`). Meshes g1, g2
and g4, in `.h5` and `.cgns`, share corners to 1.6·10⁻¹⁴, and the curved area of `rotor_cylinder`
changes by 0.03 % from g2 to g4.
