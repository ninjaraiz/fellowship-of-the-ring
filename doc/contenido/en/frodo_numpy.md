# NUMPY

A `.npy` holding a dictionary already shaped like a CODA group (`Coord`, `FlCc`, `Conec`,
`Vars[stage][variable]`). `CODASets.save_to_npy` writes it and
`FRODO(..., format='NUMPY', file=...)` opens it. The reader loads the whole file when `FRODO`
is built; it does not walk folders or read `.vtu` files.

| Piece | What it does |
|---|---|
| [reader](#frodo/numpy/reader) | Copies the `.npy` arrays into `data_dict` with the CODA layout. |
| [sets](#frodo/numpy/sets) | `CODASets`, the same class as CODA. Methods that need a volume group or the case folders are left out. |
| [stats](#frodo/numpy/stats) | `CODAStats`. To compare stages, the `.npy` must carry both: `save_to_npy(stage='all')`. |

The full explanation of each `sets` and `stats` method is in [CODA](#frodo/coda); these pages
show how they behave on a `.npy`.
