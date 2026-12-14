# FRODO

FRODO (*Framework for Reusable Organized Data Output*) reads a simulation database into two structures: `data_dict`, with meshes, flight
conditions and variables per CAD group, and `df_state`, with one row per case and its state
on disk. It is a coordinator: when built, it picks four objects according to `format`
—`reader`, `sets`, `residuals` and `stats`— and delegates the work to them. The only thing it
computes itself is `merge_datasets`.

*Someone had to carry the data.*

## Formats

| Format | reader | sets | stats | residuals | Required argument |
|---|:---:|:---:|:---:|:---:|---|
| [`CODA`](#frodo/coda) | yes | yes | yes | yes | — |
| [`CODA_SINGLE`](#frodo/coda_single) | yes | yes | yes | yes | — (one mesh per case) |
| [`NUMPY`](#frodo/numpy) | yes | yes | yes | no | `file=` |
| `NUMPYFILE` | yes | yes | no | no | `file=` (deprecated) |
| [`PYLOM`](#frodo/pylom) | yes | yes | no | no | `file=` |
| [`HORSES3D`](#frodo/horses3d) | yes | yes (`to_tecplot`) | no | yes | — (accepts `strict=`) |

## Construction

```python
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA', name='rans5')
db.extract_inputs(id_groups=(3,), vtu_type='surface')            # mesh and flight conditions
db.extract_outputs(stage=0, id_groups=(3,), vtu_type='surface')  # solution
```

- The `reader` is required: if the format is not registered, the constructor raises
  `ValueError`. The other three are optional; when missing, the attribute is `None` and a
  `UserWarning` is issued.
- FRODO keeps two arguments, `name` (default `'FRODO Database'`) and `update_df_state`
  (default `False`), and passes the rest unchanged to the reader's constructor. That is why
  the required arguments depend on the format, and why a missing one raises a `TypeError`
  from the reader, not from FRODO.
- `extract_inputs` comes before `extract_outputs`: the reader writes the solution variables
  inside the CAD group that `extract_inputs` creates.

## Delegation

When an attribute does not exist on FRODO, `__getattr__` looks for it in `sets`, `reader`,
`residuals` and `stats`, **in that order**, and returns the first match. `db.add_aux(...)` is
`db.sets.add_aux(...)`.

| Consequence | What it means |
|---|---|
| It only acts when normal lookup fails | Instance attributes (`format`, `root_dir`, `data_dict`, `df_state`, `name`…) are never delegated. |
| The signature depends on the format | `db.extract_inputs` reaches `CODAReader.extract_inputs` in one database and `NUMPYReader.extract_inputs` in another. Read the docstring of that reader, not FRODO's. |
| Collisions are resolved silently | If two objects define the same name, the first in the order above wins. |

`help(db.extract_inputs)` does not help, because FRODO declares `extract_inputs` and
`extract_outputs` as `(*args, **kwargs)`. `some_light` tells which implementation **this**
database reaches:

```python
db.some_light('extract_inputs')
#   FRODO.extract_inputs  →  CODAReader.extract_inputs
#       reached through .reader   (format 'CODA')
#       FotR/characters/readers/coda.py:767
#
#     extract_inputs(id_groups, vtu_type='surface', method_to_sort='lexsort',
#                    cases_idx='all', subset=None, verbose=False) -> None
```

It walks the same `_LIGHT_DELEGATES` tuple as `__getattr__`, in the same order, so the answer
is exact. `FRODO.some_light('compute_param')` finds a method by name across the whole package
by reading the code with `ast`, without importing anything.

## Attributes

| Attribute | Content |
|---|---|
| `format` | Key used to pick the four pieces from the registries. |
| `root_dir` | Database root, as an absolute path. |
| `reader` | Format reader. Always present. |
| `sets`, `residuals`, `stats` | The other three pieces, or `None`. |
| `sim_metadata` | Per-case metadata collected while walking the database. |
| `df_state` | One row per case with its state on disk. Absent if `initial_parse=False`. |
| `data_dict` | Extracted data. Empty until `extract_inputs` is called. |

`db.metadata` is not a FRODO attribute: it is delegated to `reader.metadata`, which holds
`df_cases`, `design_vars`, `eq_type`, `folder_fmt` and `num_stages`. Instances returned by
`copy()` and `merge_datasets()` do set it as their own attribute, which from then on hides the
reader's. Before changing `db.metadata`, check which one you have.

## Merging databases: `merge_datasets`

Static method. It interpolates every source mesh onto a reference one, concatenates the
`FlCc` and rebuilds `df_cases` (and `df_state`, and `df_post` for CODA) so that they describe
exactly the extracted cases. Two rules explain most of its errors:

- `FlCc` decides which cases are merged.
- There is no silent deduplication: if the same physical case appears in two sources, it
  raises `ValueError`.

> [!NOTE]
> It needs a `Sets` class, because mesh homogenisation goes through
> `sets.interpolate_msh2msh`. With CODA_SINGLE, which stores one mesh per case, it raises
> `NotImplementedError`.
