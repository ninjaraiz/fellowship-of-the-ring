# Empezar

Un recorrido completo sobre una base CODA: leer los casos, comprobar la convergencia, extraer una
superficie, describirla y montar un tensor de entrenamiento. Cada paso enlaza con su página.

*Un paso detrás de otro, como al salir de la Comarca.*

## 0. Instalar

```sh
pip install -e .
```

pyLOM es opcional y va aparte; ver [SMEAGOL](#smeagol). Si la campaña aún no existe, se prepara y se
envía con [GANDALF](#gandalf).

## 1. Abrir la base

```python
from pathlib import Path
from FotR import FRODO

DATASETS = Path('/ruta/a/DATASETS')
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA')
print(db.df_state[['folder', 'aoa', 'mach', 'stage']].head())
```

`df_state` tiene una fila por caso: carpeta, variables de diseño y cuántos stages tienen ficheros.
Ver [FRODO › CODA › reader](#frodo/coda/reader).

## 2. Comprobar la convergencia

```python
db.residuals.update_converged_state(threshold=1e-4)
print(db.df_state['Converged'].value_counts())
fin = db.residuals.get_all_final_residuals()
```

Ver [residuals](#frodo/coda/residuals).

## 3. Extraer una superficie

```python
db.extract_inputs(id_groups=(3,))              # malla y condiciones de vuelo del grupo CAD 3
db.extract_outputs(stage=1, id_groups=(3,))    # variables de solución del stage 1
db.summary_data()                              # árbol de data_dict
```

La estructura de `data_dict` depende del formato; ver [Conceptos](#conceptos).

## 4. Describirla

```python
res = db.stats.compute_stats(id_group='3', stage=1)
print(res['table'][['mean', 'std', 'min', 'p50', 'max']])
```

Ver [stats](#frodo/coda/stats).

## 5. Tensor de entrenamiento

```python
jset = db.sets.create_jset(stage='1', id_group='3', sol=[2])   # sol: índice de la variable
X = jset['tensor']        # una fila por par (punto, caso): coordenadas, aoa, mach, salidas
db.df_data.head()         # la misma tabla como DataFrame
```

Ver [sets](#frodo/coda/sets). Para agrupar regiones del flujo sobre esa tabla, [GIMLI](#gimli).

## Siguientes pasos

- Todo junto sobre una base real, de la malla al Cp: [Recorrido: rans5](#recorrido).
- Mallas de HORSES3D antes de lanzar: [LEGOLAS](#legolas).
- Funciones que no dependen del formato: [SAM](#sam).
- Errores habituales: [Problemas frecuentes](#problemas).
