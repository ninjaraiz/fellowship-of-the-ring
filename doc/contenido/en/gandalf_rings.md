# Rings

A ring sets **the solver and the mesh policy** of a campaign. Between the two CODA rings it is the
only thing that changes: cases, geometry, parameters and Slurm live in `BaseRing` and are shared.
The HORSES3D ring inherits cases and parameters, but writes and submits its own way: one
`.control` per polynomial order and `run.sh` instead of Slurm templates.

| Ring | Mesh | Own method | Read with |
|---|---|---|---|
| [`coda`](#gandalf/rings/coda) | One, shared by every case | `generate_folders(mesh_path=...)` | `FRODO(format='CODA')` |
| [`coda_single`](#gandalf/rings/coda_single) | One per case | `generate_folders(mesh_paths=[...])` | `FRODO(format='CODA_SINGLE')` |
| [`horses3d`](#gandalf/rings/horses3d) | One, shared, with `g<n>` in its name | `generate_folders(control_template=..., p_levels=[...])`, `submit_cases`, `fsp_report` | `FRODO(format='HORSES3D')` |

It is chosen with `ring=` in the constructor. The default, `'coda'`, is the behaviour from before
the split into rings.

## Campaign order

Each method checks that the previous one has done its part and raises `RuntimeError` otherwise.

```text
define_cases        →  case_tensor, design_vars, df_cases
define_geom_file    →  df_geom, array_ptos            (optional)
add_param /
compute_param       →  new columns in df_cases        (optional)
generate_folders    →  outputs/<case>/, 'folder' and 'exist' columns
                       + metadata/cases_metadata.json
assign_jobs         →  node and CPUs in each .sh; sets file_sh
submit_cases        →  sbatch
```

> [!NOTE]
> `define_geom_file` and the parameters are optional, but a column used in `compute_param` or in
> `folder_fmt` must already exist.

## Deferred loading

`RING_REGISTRY` maps each ring to `'.module:Class'` and imports the class on first access:
building a GANDALF with `ring='coda'` does not load `coda_single`. In `rings/base.py`,
`scipy.stats` is not imported until `define_cases` (which uses `qmc`) or the `Backpack` warp
(which uses `truncnorm`). The rules for adding heavy code are in [FotR/_lazy.py](../FotR/_lazy.py).

The examples follow the campaign order.
