# horses3d

A HORSES3D case is a ladder: the same physical case at several polynomial orders `p`, each
restarting from the previous one. The ring writes one `file_control_p<p>.control` per order from
a template that **already works**, changing keys (`mach number = ...`) instead of substituting
placeholders: the template can be run as is.

| Set by | What |
|---|---|
| the ring | `mesh file name`, `Polynomial order`, `solution file name` = `RESULTS/<tag>_g<g>p<p>.hsol` and the restart ladder |
| `control_values` | common keys, with the value of a `df_cases` column or a fixed value |
| `p_values` | keys for one order, for example a larger absolute `final time` for `p=3` |
| `extra_dirs` + `data_to_update` | folders such as `ActuatorDef/`, with placeholders as in CODA |

The mesh name must contain `g<n>` and match the `Ngeo` attribute of the `.h5`, and no `p` may be
lower than it. Otherwise the ring raises an error before writing anything.

> [!NOTE]
> **Interior surfaces.** HORSES3D creates one zone per name in `BCNames` and requires a `type` for
> all of them, including interior surfaces left in the mesh for refinement (in the turbine,
> `rotor_cylinder` and `disk_side`). Those surfaces have an element on each side, so the solver
> treats them as interior faces and the zone ends up empty (`Number of faces: 0` in the log): its
> type is never applied. They need not be declared: if missing, the ring adds
> `#define boundary ... type = FreeSlipWall` to each control and says so in its output. If a real
> boundary is missing, that is an error, because it would change the physics.

## What can be changed in the .control

Any `key = value` line of the template **outside** a `#define ... #end` block can be changed; if
the key does not exist, it is added before the first block. Case and spacing of the key do not
matter (`'Reynolds number'` and `'reynolds  number'` are the same).

| Key | Set by | Can be changed |
|---|---|---|
| `mesh file name`, `Polynomial order`, `solution file name` | the ring | **no**: passing them in `control_values` or `p_values` is an error |
| `restart`, `restart file name`, `restart polorder` | the ring, following the ladder (first `p` from scratch, each next one from the previous) | yes, with `p_values[p]`; for example, to restart the first `p` from another case |
| any other outside `#define` (`mach number`, `Reynolds number`, `final time`, `cfl`, `dcfl`, `Number of time steps`, `autosave ...`, `LES model`, `use actuatorline`...) | the template | yes: `control_values` (every `p`) and `p_values[p]` (one) |
| anything inside `#define ... #end` (boundaries, monitors, probes, IBM, statistics) | the template | **no**: copied as is; to change it, use another template |
| files other than the control (`ActuatorDef/`, `SETUP/`) | `extra_dirs`, `setup_dir` | yes, with placeholders and `data_to_update`, as in CODA |

Order of application: template → `control_values` → restart ladder → `p_values[p]` → ring keys.
The last one wins.

| Python value | Written as | Example |
|---|---|---|
| name of a `df_cases` column | that case's value | `'mach number': 'M'` |
| `float`, `int` | the number | `'final time': 150.0` → `150.0` |
| `True` / `False` | `.true.` / `.false.` | `'save gradients with solution': True` |
| `str` that is not a column | as is, **quotes included** if the solver expects them | `'autosave mode': '"time"'`, `'riemann solver': 'roe'` |
| `None` | deletes the line | `'write dt restriction': None` |

> [!NOTE]
> Before writing, the ring checks that each control keeps the keys HORSES3D cannot start without
> (`mesh file name`, `restart`, `restart file name`, `solution file name`, `number of time steps`,
> `output interval`, `convergence tolerance`; for Navier–Stokes also `mach number` and
> `reynolds number`). Deleting one with `None` is an immediate error, not a job that dies in the
> queue. Comments (`!`) are removed.

## FSP test

**Free-Stream Preservation.** Next to each control, the ring writes `fsp_p<p>.control`: same
flow, same mesh and same order, but with `Inflow` on every boundary and no actuator, IBM, monitors
or restart. Uniform flow is then an exact solution, and a sound mesh preserves it to round-off.
The `wall function...` keys go too, because HORSES3D applies the wall model to the zones they name
whatever their `type`; `use trip` (the transition forcing) is set to `.false.` and the `acoustic
...` keys (FWH) are removed. It
is submitted with `submit_cases(p, repo, fsp=True)` and assessed with `fsp_report(p)`, which
compares the final solution with the initial one: if it changes by more than the tolerance
(default `1e-6` relative), the mesh has a defect (Jacobians, badly stitched faces) and the report
names the element. Residuals are no use here: at low Mach they never drop below the round-off of
very large energy fluxes, even when the solution does not change. FRODO does not read these
controls.

*Knocking on the rock before entering Moria.*

```python
repo = '~/repos/horses3d-gpu'                       # the solver, always explicit
gdf = GANDALF(root, ring='horses3d')                # no eq_type or num_stages
gdf.define_cases(method='external', external_dataframe=df)
gdf.generate_folders(control_template=..., mesh_path=..._g2_mesh.h5,
                     tag='wt', folder_fmt='tsr_{tsr:.1f}', p_levels=[2, 3])
gdf.submit_cases(2, repo, fsp=True, dry_run=False)  # mesh test
gdf.fsp_report(2)
gdf.submit_cases(2, repo, dry_run=False)            # actual run
gdf.submit_cases([2, 3], repo, ngpu=4, dry_run=False)   # p2 → p3 chained
```

### Keeping conditions in the FSP

Some conditions also have uniform flow as an exact solution, and the FSP should test them along
with the mesh:

- **The `Periodic` faces of a sector**, if U∞ is parallel to the rotation axis (AOA 0): the
  uniform state does not change under a rotation about the axis. Keeping them also checks the face
  pairing, the most delicate part of a sector mesh.
- **A `TotalInflow` with p₀∞ and T₀∞**, or **an `Outflow` with p∞**: they impose the same free
  stream.

`generate_folders(..., fsp_keep_zones=[...])` copies from the case control the `#define boundary`
of those zones and the surface monitors whose `marker` is one of them; the other zones get
`Inflow`. `fsp_keep_defines=[...]` also keeps other blocks by header, such as the
`mass flow balance` controller. If a boundary has `mass flow statistics = .true.`, HORSES3D
requires an active `mass-flow` monitor on it; that is why the monitors of the kept zones stay too,
renumbered 1…n: HORSES3D counts the `#define surface monitor` blocks and only reads numbers 1…n.

| Error or warning | When |
|---|---|
| `ValueError` | a `Periodic` zone without its `coupled boundary` in the list; an `a__b` block with one kept zone and one not (split it in the template); a zone that is not in the mesh; a `fsp_keep_defines` block the control does not have |
| warning | the `minimum settle steps` of a kept block is not above `fsp_steps`: the controller could move a pressure during the test, and with different areas on the two boundaries `equal-mass-flow` does not hold with uniform flow |

Everything is checked before any folder is written. `fsp_report` does not change, and the lists
are stored in `cases_metadata.json`.

```python
gdf.generate_folders(control_template=..., mesh_path=..._g2_mesh.h5, tag='adp',
                     folder_fmt='adp_M_{M:.2f}', p_levels=[2, 3],
                     fsp_keep_zones=['periodic_1', 'periodic_2', 'core_sink', 'core_source'],
                     fsp_keep_defines=['mass flow balance'])
```

## Submission

`assign_jobs` does not exist in this ring (it raises `NotImplementedError`): `run.sh` takes node,
GPUs and CPUs as arguments and checks control, solver and `SETUP` before calling `sbatch`. In a
new session, `submit_cases` and `fsp_report` recover the campaign from `cases_metadata.json`.

**The solver is chosen at every submission.** `submit_cases(p, repo, ...)` requires the path to
the HORSES3D repository (for example, a clone of a development branch) and passes it to `run.sh`
as `HORSES3D_REPO`, ignoring the one in the environment. Before planning anything it checks that
the repository has `Solver/bin/horses3d.<solver>` and is on a branch; `branch` defaults to the
current branch and, if given, must match. Each case's `SETUP` must be compiled against the same
repository (`HORSES3D_REPO=<repo> build_setup.sh GPU`), and `run.sh` checks it.

**Chained orders.** `p` accepts an ascending list, for example `[2, 3, 4, 5]`. For each case, each
order is submitted with `DEPENDENCY=afterok:<job of the previous order>`, and `run.sh` passes it to
`sbatch` together with `--kill-on-invalid-dep=yes`: Slurm starts p3 only when p2 finishes
successfully, and cancels it if p2 fails. Meanwhile `run.sh` does not require the restart file,
because the job it waits for will write it.

- An order that has already started is skipped and leaves no job to wait for: the next one is
  submitted without a dependency and needs its restart file.
- If an order fails, or has no control, the rest of that case's chain is not submitted.
- The result has one row per case and order, with `p` and `depends_on` columns.
- FSP tests are not chained.
- `ngpu` and `ncpus` accept a `{p: n}` dictionary with each order's resources, for example
  `ngpu={2: 1, 3: 1, 4: 1, 5: 2}`.
