# Troubleshooting

## GANDALF

### AttributeError: type object 'GANDALF' has no attribute 'Backpack'

`Backpack` is the only name in `GANDALF._NON_DELEGATED`: the facade does not forward it to the
ring. And since it is requested on the class rather than an instance, `__getattr__` does not even
run; hence the `type object` in the message.

```python
# Fails
T, P, rho = GANDALF.Backpack.isa_atmosphere(h=11000)

# Works: import the ring
from FotR.characters.rings import BaseRing
T, P, rho = BaseRing.Backpack.isa_atmosphere(h=11000)
mu = BaseRing.Backpack.Sutherland_law(mu0=1.716e-5, T=T, Treference=255.55)
```

`from FotR import BaseRing` does not work: `FotR` only exports `FRODO`, `SAM`, `GANDALF`,
`LEGOLAS`, `ARAGORN`, `GIMLI`, `RunResult` and `EarendilsLight`.
`GANDALF.some_light('isa_atmosphere')` finds the path, with file and line, without importing
anything.

### ValueError: Number of stages must be provided.

`num_stages` has no useful default: the signature says `None` and the constructor rejects it. This
is deliberate: a wrong number of stages only shows up hours later, on the cluster.

### RuntimeError: Cases must be defined before ...

`compute_param`, `add_param` or `generate_folders` was called without `define_cases` first. The
campaign order is in [Rings](#gandalf/rings:campaign-order).

### ValueError in compute_param with a name in the formula

The formula is evaluated by a dedicated parser, not by `eval`. It only recognises `df_cases`
columns, `externals` keys, numbers, `+ - * / ** %`, `sin cos exp log sqrt`, `pi` and `np.*`. Any
other name is an explicit error, not a `NaN`.

> [!NOTE]
> Case matters: if `define_cases(method='external')` received `aoa` and `mach` columns, the
> formula must say `aoa`, not `AoA`.

### KeyError when formatting the folder name

The braces in `folder_fmt` must be design-variable names exactly as `define_cases` created them.
With `'aoa_{AoA:.4f}'` and an `aoa` column, it fails.

### assign_jobs(submit=True) queued nothing

This is expected: `assign_jobs` only **writes** the node and CPUs into each script, even with
`submit=True`. `submit_cases()` does the `sbatch`.

### RuntimeError: Are you on a Slurm cluster?

`assign_jobs` queries `sinfo` and `submit_cases` calls `sbatch`: both need a node with Slurm.
Off the cluster you can generate the folders and leave allocation and submission for there.

### HORSES3D: the FSP does not preserve the free stream on a mesh with a wall function

Until 16/12/2026, `fsp_p<p>.control` inherited `wall function`, `wall function boundaries` and the
rest of that family from the template. HORSES3D applies the wall model to the listed zones whatever
their `type`, so those faces carried `Inflow` plus the wall model: uniform flow was no longer a
solution and the test failed for something other than the mesh. The ring now removes those keys
from the FSP, sets `use trip = .false.` and removes the `acoustic ...` keys; calling
`generate_folders` again is enough (with `overwrite=True` if the folders exist). [FSP
test](#gandalf/rings/horses3d:fsp-test).

### HORSES3D: ValueError «surface monitors are numbered [...]»

HORSES3D counts the `#define surface monitor` blocks and reads numbers 1…n. With a gap (1, 2, 4),
number 3 comes out empty («Marker not specified … disabled») and number 4 is never read, with no
error. The ring checks every control before writing anything: number the template's monitors without
gaps. In the FSP, the ring renumbers the ones it keeps.

## LEGOLAS

### Meshes and boundary conditions

| Symptom | Cause | What to do |
|---|---|---|
| PyHOPE: «internal face with multiple BCs» | an interior zone (such as `disk_side` in the filled mesh) with a type other than 100 in `parameter.ini` | `census.check_bcs` detects it before running PyHOPE |
| HORSES3D stops asking for the `type` of an interior zone | the control does not declare `rotor_cylinder` or another interior zone | `check_bcs` flags it as an error; any type will do, it is not applied |
| meshio: «Couldn't read file ... as gmsh» | big-endian binary `.msh` 2.2 (ANSA) | LEGOLAS reads it with its own parser and reports it in `meta['byteorder']` |
| warning «fail the tensor-order check» and nearly doubled areas | ANSA's g4 `.msh` uses its own node order (61 of 125 differ from gmsh) | `lg.convert.fix_order()` then `write_msh`: PyHOPE accepts it and gives the same `.h5` as from the `.cgns` |
| «is not an HDF5 file: probably a CGNS/ADF file» | CGNS in ADF format | convert with `adf2hdf` |
| hundreds of thousands of `orphan_nodes` | HEXA_20 (serendipity): only corners are stored | normal; the reader's warning says so |
| the `.cgns` or `.msh` has more nodes than the `.h5` | coincident nodes PyHOPE merges and the `.cgns` does not (322,297 vs 319,317 in the turbine g2) | `census.duplicates()` counts them and separates them from cracks |
| `entity_1` with 1.5 M interior faces and an empty `fluid` BC | the sphere's `.msh` has interior faces with physical tag 0 and the `fluid` group declared without elements | harmless |
| a `.msh` v4 takes about 9 s | it goes through meshio | only v2.2 has its own parser |
| in a multi-zone CGNS, interfaces show up as exterior faces | nodes of different zones are not merged | a warning says so |

### Quality and resolution

| Symptom | Cause | What to do |
|---|---|---|
| every sphere cell with `jacobian_ratio` ≈ 0.07 | tetrahedra split into hexahedra: such hexahedra are not affine | it is their normal value (0.0741 in the regular tetrahedron); no warning above 0.05 |
| warning «cells are left-handed in this file's convention» | the format numbers that cell type opposite to VTK (gmsh prisms) | informative: signs are corrected per block |
| `growth` is NaN | the cell stack is only followed through opposite faces: hexahedra, or prisms resting on the wall by a triangle. Extruded 2D meshes (TIFON) rest the prism on a quadrilateral, and tetrahedra have no opposite face | `y1` and the tangential sizes are still computed |
| the estimated y⁺ does not match the simulation | flat-plate correlation: ignores pressure gradients, stagnation and separation | use it to size the first cell; the real one comes from the `.hsol` |

### Viewer, conversion and solutions

| Symptom | Cause | What to do |
|---|---|---|
| the page cannot create a WebGL context | WebGL disabled or without acceleration in the browser | enable hardware acceleration; software WebGL also works, more slowly |
| the local browser cannot reach `h.url` and the port is not in VS Code's **PORTS** | the port was not forwarded automatically (happens when the viewer starts from a notebook) | **Add Port** in **PORTS** with the number of `h.url` and open the forwarded address ([how](#legolas/visor)) |
| connection refused when opening the address | the server stopped (30 min without the page open) or died; its output is in `h.log_path` | start `lg.viewer.show()` again |
| a zone shows as «1 in k» and unchecked | it exceeds `max_triangles` (1 M) | check it anyway or raise the cap in `show()` |
| the staircase is not visible when clipping | the cut faces point towards the removed side | rotate the camera or switch sides |
| ParaView distorts the curved cells of a `.vtu` | the file declares a VTK version older than 2.2 | LEGOLAS writes `version="2.2"`; if the `.vtu` comes from another tool, check its header |
| HORSES3D: «Actuator disk point not found in mesh» | a station falls between the chord and the arc of a curved face | `lg.locate.horses3d_ad(dat, nranks)` tells which would be lost; move the stations or the plane |
| `ValueError: no record layout matches the file size` on an `.hsol` of a case with `mass flow statistics`, and `fsp_report` leaving it as `running` | before 16/12/2026 the reader did not know the records embedded after the solution | they are read now; `read_extension` lists them ([how](#legolas/soluciones)) |
| `RuntimeError: no solution loaded and no path given` from `lg.solution.series()` after `LEGOLAS.from_control` on a running case | before 16/12/2026, if the control's `solution file name` did not exist yet, nothing was loaded | the latest complete autosave is loaded now; the next one comes with the control's `autosave interval` |
| «not a solution of this mesh» | the `.hsol` has a different element count: it belongs to another mesh | open the case with `LEGOLAS.from_control`, which takes the mesh from the control itself |
