# SMEAGOL

SMEAGOL (*Snapshot Modal Extraction And Generation Of Low-order models*) es el nombre que FotR da
a pyLOM (pyLowOrder), la biblioteca externa de modelos de orden
reducido (POD, DMD, SPOD y modelos basados en redes neuronales). En el código aparece como
`import pyLOM as SMEAGOL`.

*Hay que llevarlo. No hay que fiarse. Por eso va solo en contorno.*

> [!WARNING]
> pyLOM no se instala con el paquete ni está declarado como dependencia. Hay que instalarlo aparte
> o añadirlo al `PYTHONPATH` antes de importar FotR, por ejemplo
> `sys.path.append('<ruta>/pyLowOrder')`.

## Dónde entra en FotR

| Punto | Qué hace | Sin pyLOM |
|---|---|---|
| [`FRODO(format='PYLOM')`](#frodo/pylom) | lee un `Dataset` de pyLOM (`.h5`) en `data_dict` (`inputs`, `outputs`, `aux`) | el formato no está disponible |
| `PYLOMSets.to_pylom_dataset()` | reconstruye un `Dataset` desde `data_dict` | — |
| `CODASets.create_pylom_mesh`, `CODASets.create_NN_pylom` | `Mesh` y `Dataset` de pyLOM desde un grupo CAD de CODA o NUMPY | fallan al llamarlos |
| `CODASingleSets.to_pylom` | un `Dataset` por caso (cada caso tiene su malla) | falla al llamarlo |

En `sets/coda.py`, pyLOM se importa de forma diferida (`lazy_module('pyLOM')`): si no está, CODA y
NUMPY funcionan y solo fallan los métodos de exportación. En `readers/pylom.py` se importa al
cargar el módulo, porque ahí pyLOM es el formato.

## Ida y vuelta

```python
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA')
db.extract_inputs(id_groups=(3,))
db.extract_outputs(stage=1, id_groups=(3,))
[ds] = db.sets.create_NN_pylom(id_groups='3', stage=1, save_path='pylom_format')   # escribe el .h5

pl = FRODO(DATASETS / 'data_TIFON/rans5/pylom_format', format='PYLOM', file='CADGroup_3_stage_1.h5')
pl.extract_inputs(keys_inputs={'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'}, keys_aux={})
pl.extract_outputs({'cp': 'BoundaryValues_CoefPressure'})
ds = pl.sets.to_pylom_dataset()                                   # de vuelta a pyLOM
```

`keys_inputs` y `extract_outputs` reciben diccionarios de alias: la clave es el nombre en
`data_dict` y el valor, el nombre de la variable en el `Dataset`.
