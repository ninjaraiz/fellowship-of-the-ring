# Get started

A complete walk through a CODA database: read the cases, check convergence, extract a surface,
describe it and build a training tensor. Each step links to its page.

*One step after another, as when leaving the Shire.*

## 0. Install

```sh
pip install -e .
```

pyLOM is optional and separate; see [SMEAGOL](#smeagol). If the campaign does not exist yet, it is
prepared and submitted with [GANDALF](#gandalf).

## 1. Open the database

```python
from pathlib import Path
from FotR import FRODO

DATASETS = Path('/path/to/DATASETS')
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA')
print(db.df_state[['folder', 'aoa', 'mach', 'stage']].head())
```

`df_state` has one row per case: folder, design variables and how many stages have files. See
[FRODO › CODA › reader](#frodo/coda/reader).

## 2. Check convergence

```python
db.residuals.update_converged_state(threshold=1e-4)
print(db.df_state['Converged'].value_counts())
fin = db.residuals.get_all_final_residuals()
```

See [residuals](#frodo/coda/residuals).

## 3. Extract a surface

```python
db.extract_inputs(id_groups=(3,))              # mesh and flight conditions of CAD group 3
db.extract_outputs(stage=1, id_groups=(3,))    # solution variables of stage 1
db.summary_data()                              # data_dict tree
```

The structure of `data_dict` depends on the format; see [Concepts](#conceptos).

## 4. Describe it

```python
res = db.stats.compute_stats(id_group='3', stage=1)
print(res['table'][['mean', 'std', 'min', 'p50', 'max']])
```

See [stats](#frodo/coda/stats).

## 5. Training tensor

```python
jset = db.sets.create_jset(stage='1', id_group='3', sol=[2])   # sol: variable index
X = jset['tensor']        # one row per (point, case): coordinates, aoa, mach, outputs
db.df_data.head()         # the same table as a DataFrame
```

See [sets](#frodo/coda/sets). To cluster flow regions on that table, [GIMLI](#gimli).

## Next steps

- Everything together on a real database, from the mesh to Cp: [Walkthrough: rans5](#recorrido).
- HORSES3D meshes before running: [LEGOLAS](#legolas).
- Format-independent functions: [SAM](#sam).
- Common errors: [Troubleshooting](#problemas).
