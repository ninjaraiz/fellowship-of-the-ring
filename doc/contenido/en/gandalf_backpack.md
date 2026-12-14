# Backpack

`BaseRing.Backpack` gathers the rings' utilities: ISA atmosphere, viscosity, airfoil
normalisation and Slurm queries.

## Two different Backpacks

There are two classes with the same name and no method in common:

| | `SAM.Backpack` | `BaseRing.Backpack` |
|---|---|---|
| Where | `characters/sam.py` | `characters/rings/base.py` |
| Contents | Files, file-name patterns, PyVista meshes, HORSES3D `.hsol` header, CODA logs | ISA atmosphere, viscosity, airfoil normalisation, Slurm queries |
| Reached through | `SAM.Backpack...` | `BaseRing.Backpack...`, never through GANDALF |

`isa_atmosphere` is not in SAM, and `find_files` is not here.

## How to reach it

Only through `BaseRing`. `GANDALF.Backpack` and `gdf.Backpack` both fail, for different reasons
(see [GANDALF](#gandalf:the-exception-backpack)), and `BaseRing` is not exported in
`FotR/__init__.py`, so `from FotR import BaseRing` does not work either:

```python
from FotR.characters.rings import BaseRing

T, P, rho = BaseRing.Backpack.isa_atmosphere(h=11000)
mu = BaseRing.Backpack.Sutherland_law(mu0=1.716e-5, T=T, Treference=255.55)
```

`CODARing.Backpack` works too, since it inherits the same object, but `BaseRing` is where it is
defined.

> [!WARNING]
> `normalize_airfoil` may modify its input array: `np.asarray` only copies when it has to change
> the dtype. With a `float64` array it works in place; with an integer one, it does not. Pass
> `coords.copy()` if you need to keep the original.
