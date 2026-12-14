# Conversion

ANSA, gmsh, VTK and PyHOPE each number high-order nodes their own way. `lg.convert` detects and
fixes the order, and writes to VTK and gmsh.

```python
lg = LEGOLAS('Wind_turbine_disk_empty_g4.msh')   # ANSA's g4, with its own order
lg.convert.fix_order()                            # infers the permutation and undoes it
lg.convert.write_msh('g4_gmsh.msh')               # gmsh 2.2 in gmsh order: PyHOPE reads it
lg.convert.to_vtu('g4.vtu', mode='lagrange', quality=True)   # curved volume for ParaView
lg.convert.to_vtm('g4')                           # volume and one piece per boundary
```

| Method | What it does |
|---|---|
| `detect_order` | for each block of high-order hexahedra: how many cells fail the tensor-order check and which permutation the geometry implies. Each node is placed in the reference cube by inverting the trilinear map of the corners (which are correct: the topology already matched), and the most-voted position over 400 cells wins |
| `fix_order` | applies the permutation only if some cells fail, the vote reaches 90 % and none fails afterwards. Modifies the mesh in place and discards computed results (census, quality, resolution) |
| `to_vtu` | the volume as VTK XML: Lagrange cells (type 72, drawn curved by ParaView) or each element split into N³ linear hexahedra. Per-cell fields (`fields`, `quality=True`) and per-node fields (`point_fields`) |
| `to_vtm` | multiblock: `volume.vtu` and one `.vtu` per boundary (Lagrange or linear quadrilaterals) |
| `write_msh` | binary gmsh 2.2 in gmsh's native order, with zones and boundaries as physical groups (including empty and interior ones, which PyHOPE needs) |

> [!NOTE]
> The case behind it: PyHOPE rejected ANSA's `Wind_turbine_disk_empty_g4.msh` («Connectivity check
> failed»). `fix_order` finds the permutation with 100 % agreement and leaves 0 failing cells; after
> `write_msh`, gmsh reads it and **PyHOPE produces an `.h5` identical, dataset by dataset, to the
> one it produces from the `.cgns`**.

> [!WARNING]
> Since VTK 9.1 the order of two edges of the Lagrange hexahedron changed, and when reading a
> `.vtu` that declares a version older than 2.2, VTK swaps them back for compatibility. LEGOLAS
> writes `version="2.2"`; with another version, ParaView distorts the cells.
