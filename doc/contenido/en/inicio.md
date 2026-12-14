# FotR

FotR (Fellowship of the Ring) is a Python package to prepare, read and analyse databases of
CFD simulations: it defines the case space and submits it to the cluster, reads the
solutions of several solvers into a common structure, and computes on them.

*Each module is a member of the Fellowship; the names are a nod and, at the same time, the API.*

## Installation

```bash
pip install -e .
```

The core dependencies (numpy, torch, pandas, scipy, matplotlib, meshio, pyvista, h5py) are
installed with the package. `requirements.txt` adds those for interactive visualisation and
utilities.

> [!WARNING]
> pyLOM is not installed with the package and is not declared as a dependency. Without it,
> the `PYLOM` format shows as unavailable and the pyLOM export methods of `CODASets` fail
> when called. The rest of CODA and NUMPY works normally.

## Minimal start

```python
from pathlib import Path
from FotR import FRODO

DATASETS = Path('/path/to/DATASETS')
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA', name='rans5')

db.extract_inputs(id_groups=(3,))              # mesh and flight conditions
db.extract_outputs(stage=1, id_groups=(3,))    # solution variables of one stage

db.summary_data()        # data_dict tree
print(db.df_state)       # one row per case
```

Almost nothing called as `db.method(...)` is defined in FRODO: it is resolved by delegation
to `sets`, `reader`, `residuals` and `stats`, in that order. Details in [FRODO](#frodo).

## Modules

| Module | In the code | What it does |
|---|---|---|
| [GANDALF](#gandalf) | `FotR.GANDALF` | Defines the case space, generates the simulation folders and submits the jobs to SLURM. |
| [FRODO](#frodo) | `FotR.FRODO` | Reads CFD databases and puts meshes, flight conditions and variables in `data_dict`, with one row per case in `df_state`. |
| [SAM](#sam) | `FotR.SAM` | Format-independent computation: training tensors, HDF5, least-squares derivatives, interpolation and clustering. |
| [LEGOLAS](#legolas) | `FotR.LEGOLAS` | CFD meshes: HOPR, CGNS and Gmsh readers, census, quality, LES resolution, conversion and web viewer. |
| [GIMLI](#gimli) | `FotR.GIMLI` | Unsupervised learning for CFD post-processing. Implements Gaussian mixture models (GMM); the interface allows more algorithms. |
| [ARAGORN](#aragorn) | `FotR.ARAGORN` | Runs external tools: gmsh and XFOIL. |
| [SMEAGOL](#smeagol) | pyLOM | Reduced-order modelling with pyLOM, an external and optional dependency. |
| The Light of Eärendil | `FotR.EarendilsLight` | `some_light()`: which implementation a delegated method resolves to, and where a method is by name, without importing anything. |

## The names

Each name is also an acronym:

| Module | Acronym |
|---|---|
| GANDALF | **G**reat **A**lgorithm to **N**avigate **D**esign spaces **A**nd **L**aunch **F**lows |
| FRODO | **F**ramework for **R**eusable **O**rganized **D**ata **O**utput |
| SAM | **S**imulations & **A**nalytics **M**odule |
| LEGOLAS | **L**ightweight **E**xploratory **G**raphics **O**f **L**oaded **A**erodynamic **S**imulations |
| GIMLI | **G**rouping **I**nterface for **M**ultivariate **L**earning and **I**nference |
| ARAGORN | **A**utomated **R**unner for **A**erodynamic and **G**eneral **O**perational **R**esearch **N**umerical-solvers |
| SMEAGOL | **S**napshot **M**odal **E**xtraction **A**nd **G**eneration **O**f **L**ow-order models |

## Import cost

Each module and each format is loaded the first time it is named, and heavy libraries the
first time they are used.

| Operation | Time |
|---|---:|
| `import FotR` | 3 ms |
| `from FotR import FRODO` | 292 ms |
| Full CODA workflow (open, extract, statistics) | 1.6 s |

A CODA workflow never loads `torch`, `seaborn`, `scikit-learn` or `plotly`. The mechanism is
in [`FotR/_lazy.py`](../FotR/_lazy.py).
