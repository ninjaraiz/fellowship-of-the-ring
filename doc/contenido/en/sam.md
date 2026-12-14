# SAM

SAM (*Simulations & Analytics Module*) gathers the computation that does not depend on the
format: training tensors, HDF5 reading, point-cloud ordering, least-squares derivatives,
mesh-to-mesh interpolation and reader utilities. **It is never instantiated**: everything is
called as `SAM.Area.function(...)` and almost everything is a `@staticmethod`. The one exception
is `SAM.HDF5reader`, which keeps the file path and its dataset index.

*Carries the pack. And the pony.*

```python
from FotR import SAM

SAM.DictVisualizer.rich_tree(db.data_dict)
files = SAM.Backpack.pattern_pocket.find_files(path, endswith='.vtu')
grad  = SAM.DifferentialOperators.gradient(X, f)

h5  = SAM.HDF5reader('results.h5')        # the exception: it is instantiated
arr = h5.load_to_numpy('group/dataset')
```

## Areas

| Area | What it does | Used by |
|---|---|---|
| [Gardener](#sam/gardener) | 2-D table `[coordinates, flight conditions, aux, outputs]`, one row per (point, case) pair, and its normalisation. | user code |
| [HDF5reader](#sam/hdf5reader) | Datasets of an `.h5` file as NumPy arrays or PyTorch tensors. | user code |
| [Backpack](#sam/backpack) | File-name patterns, CODA logs, PyVista connectivity, HORSES3D mesh and `.hsol` header, safe formula evaluator. | readers and sets |
| [Weapons](#sam/weapons) | Surface point-cloud ordering, surface and volume derivatives, GMM clustering and mesh-to-mesh interpolation kernels. | sets and user code |
| [DifferentialOperators](#sam/differentialoperators) | Gradient, Jacobian and divergence by moving least squares, without connectivity. | user code |
| [DictVisualizer](#sam/dictvisualizer) | Tree of a nested dictionary with the shape and type of every leaf. | `FRODO.summary_data` and user code |

## Finding a function

With six areas and nested classes, the full path (`SAM.Backpack.pattern_pocket.find_files`) is
hard to remember, and `help()` needs the object, not the name. `SAM.some_light` searches by name
by reading the code with `ast`, without importing torch, pyvista or seaborn:

```python
SAM.some_light('find_files')
#   2 matches for 'find_files':
#       SAM.Backpack.pattern_pocket.find_files       (FotR.characters.sam)
#       SAM.Backpack.pattern_pocket_ant.find_files   (FotR.characters.sam)
```

## Order before differentiating

A surface extraction arrives unordered, and a derivative along an unordered curve is
meaningless. `Weapons` offers four orderings; the right one depends on whether the curve is
closed and on how irregular the sampling is. `DifferentialOperators` needs no ordering: it fits
a local polynomial in each neighbourhood.

## Deferred imports

`torch`, `pyvista`, `scikit-learn`, `seaborn` and `matplotlib` are lazy stand-ins
([FotR/_lazy.py](../FotR/_lazy.py)) imported the first time an attribute is requested.

> [!NOTE]
> `from library import Name` cannot be deferred this way, because the name is bound at import
> time: those imports go inside the function that uses them. The module uses
> `from __future__ import annotations` so that an annotation such as `x: torch.Tensor` does not
> trigger the import when the function is defined.

## Caveats

> [!WARNING]
> `Backpack.pattern_pocket_ant` is the previous version of `pattern_pocket`, kept only for
> compatibility. New code uses `pattern_pocket`.

> [!WARNING]
> `Backpack.HorsesLazyField.load()` raises `NotImplementedError`: SAM does not read the Fortran
> `.hsol` binary yet, only its header, with `read_horses_hsol_header`.
