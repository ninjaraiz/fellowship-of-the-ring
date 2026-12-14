# GANDALF

GANDALF (*Great Algorithm to Navigate Design spaces And Launch Flows*) prepares a campaign before
a single result exists: it defines the case space, writes the simulation folders and submits the
jobs to Slurm. When the solver finishes, the results are read with [FRODO](#frodo). The mesh
GANDALF copies into each case's `MESH/` can be checked beforehand with LEGOLAS (boundary
conditions, faces, areas and node order).

*Arrives when the queue lets him.*

## Architecture

```text
GANDALF(root_dir, eq_type, num_stages, ring=...)      facade, no logic of its own
  └─ _ring ──► CODARing, CODASingleRing or Horses3DRing
                 └─ inherits from BaseRing
                      ├─ define_cases          design space
                      ├─ define_geom_file      airfoil geometry
                      ├─ add_param             column from an array
                      ├─ compute_param         column from a formula
                      ├─ assign_jobs           node allocation
                      ├─ submit_cases          sbatch
                      ├─ recover_pending_jobs
                      └─ Backpack              not delegated
                 └─ generate_folders           the only per-ring method
```

`GANDALF` keeps a single attribute of its own, `_ring`, and forwards every other read **and
write** to it: `gdf.df_cases = other` modifies the ring, so facade and ring never diverge. The ring
is chosen with `ring=` in the constructor; the default is `'coda'`. The rings are described in
[Rings](#gandalf/rings).

The facade exists for compatibility: when the logic was split into rings, the `GANDALF` class
kept the same signature so existing code would not break.

## Which implementation runs

`help(gdf.generate_folders)` shows the ring's method, but first you need to know which ring was
chosen. `some_light` answers on the object:

```python
gdf.some_light('generate_folders')

#   GANDALF.generate_folders  →  CODASingleRing.generate_folders
#       reached through ._ring
#       FotR/characters/rings/coda_single.py:35
#
#     generate_folders(base_files, mesh_paths, script_dir,
#                      folder_fmt='aoa_{AoA:.2f}_mach_{Mach:.3f}_h_{h:.0f}',
#                      overwrite=False, update_base_files=False,
#                      data_to_update=None) -> None
```

The signature already shows the difference between rings: `mesh_paths`, a list, in
`coda_single`; with `ring='coda'` the same query returns `CODARing.generate_folders` with a single
`mesh_path`. `some_light` walks `_LIGHT_DELEGATES` (`('_ring',)` in GANDALF), the same path
`__getattr__` follows when the method is called.

## Special methods

| Method | What it resolves |
|---|---|
| `__getattr__` | Looks in the ring. Fails if the name is a dunder, is in `_NON_DELEGATED` or the ring lacks it too. |
| `__setattr__` | Forwards writes to the ring, except for `_ring` itself. |
| `__delattr__` | The same, for `del`. |
| `__dir__` | Adds the ring's attributes, for autocompletion and `help()`. |
| `__copy__` / `__deepcopy__` | Copy the ring instead of sharing it: two GANDALF objects never share the same `df_cases`. |
| `__getstate__` / `__setstate__` | Pickle, storing only the ring. |

## The exception: Backpack

`_NON_DELEGATED` is a `frozenset` with a single name, `'Backpack'`. This is deliberate: the
utilities live in one place, `BaseRing.Backpack`, described in [Backpack](#gandalf/backpack).

> [!NOTE]
> These are two different failures. `gdf.Backpack` fails because of `_NON_DELEGATED`;
> `GANDALF.Backpack` fails because `__getattr__` only acts on instances, never on the class. That
> is why the error message says `type object`.
