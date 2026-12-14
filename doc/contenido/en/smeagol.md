# SMEAGOL

SMEAGOL (*Snapshot Modal Extraction And Generation Of Low-order models*) is FotR's name for pyLOM
(pyLowOrder), the external library of reduced-order models (POD, DMD, SPOD and neural-network
models). In the code it appears as `import pyLOM as SMEAGOL`.

*Must be carried. Must not be trusted. Hence the outline only.*

> [!WARNING]
> pyLOM is not installed with the package and is not declared as a dependency. Install it
> separately or add it to `PYTHONPATH` before importing FotR, for example
> `sys.path.append('<path>/pyLowOrder')`.

## Where it enters FotR

| Entry point | What it does | Without pyLOM |
|---|---|---|
| [`FRODO(format='PYLOM')`](#frodo/pylom) | reads a pyLOM `Dataset` (`.h5`) into `data_dict` (`inputs`, `outputs`, `aux`) | the format is unavailable |
| `PYLOMSets.to_pylom_dataset()` | rebuilds a `Dataset` from `data_dict` | — |
| `CODASets.create_pylom_mesh`, `CODASets.create_NN_pylom` | pyLOM `Mesh` and `Dataset` from a CODA or NUMPY CAD group | fail when called |
| `CODASingleSets.to_pylom` | one `Dataset` per case (each case has its own mesh) | fails when called |

In `sets/coda.py`, pyLOM is imported lazily (`lazy_module('pyLOM')`): without it, CODA and NUMPY
work and only the export methods fail. In `readers/pylom.py` it is imported when the module loads,
because there pyLOM is the format.

## Round trip

```python
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA')
db.extract_inputs(id_groups=(3,))
db.extract_outputs(stage=1, id_groups=(3,))
[ds] = db.sets.create_NN_pylom(id_groups='3', stage=1, save_path='pylom_format')   # writes the .h5

pl = FRODO(DATASETS / 'data_TIFON/rans5/pylom_format', format='PYLOM', file='CADGroup_3_stage_1.h5')
pl.extract_inputs(keys_inputs={'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'}, keys_aux={})
pl.extract_outputs({'cp': 'BoundaryValues_CoefPressure'})
ds = pl.sets.to_pylom_dataset()                                   # back to pyLOM
```

`keys_inputs` and `extract_outputs` take alias dictionaries: the key is the name in `data_dict` and
the value, the variable name in the `Dataset`.
