# PYLOM

A pyLOM `Dataset` stored as `.h5`: `xyz` coordinates, per-case variables (`aoa`, `mach`…) and
per-point fields. Unlike CODA and NUMPY, `data_dict` has three buckets, `inputs`, `outputs`
and `aux`, and an alias dictionary decides what goes into each.

| Piece | What it does |
|---|---|
| [reader](#frodo/pylom/reader) | Opens the `Dataset` and distributes variables and fields into the three buckets according to the aliases. |
| [sets](#frodo/pylom/sets) | Access to coordinates, variables and fields; training tensor; back to a pyLOM `Dataset`. |

> [!WARNING]
> Needs pyLOM installed or on the `PYTHONPATH` before importing FotR. Without it,
> `format='PYLOM'` is not available.
