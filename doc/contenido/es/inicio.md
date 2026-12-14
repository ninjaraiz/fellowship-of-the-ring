# FotR

FotR (Fellowship of the Ring) es un paquete de Python para preparar, leer y analizar bases
de datos de simulaciones CFD: define el espacio de casos y lo envía al clúster, lee las
soluciones de varios solvers en una estructura común y calcula sobre ellas.

*Cada módulo es un personaje de la Compañía; el nombre es un guiño y, a la vez, la API.*

## Instalación

```bash
pip install -e .
```

Las dependencias del núcleo (numpy, torch, pandas, scipy, matplotlib, meshio, pyvista,
h5py) se instalan con el paquete. `requirements.txt` añade las de visualización interactiva
y utilidades.

> [!WARNING]
> pyLOM no se instala con el paquete ni está declarado como dependencia. Sin él, el formato
> `PYLOM` aparece como no disponible y los métodos de exportación a pyLOM de `CODASets`
> fallan al llamarlos. El resto de CODA y NUMPY funciona con normalidad.

## Arranque mínimo

```python
from pathlib import Path
from FotR import FRODO

DATASETS = Path('/ruta/a/DATASETS')
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA', name='rans5')

db.extract_inputs(id_groups=(3,))              # malla y condiciones de vuelo
db.extract_outputs(stage=1, id_groups=(3,))    # variables de solución de un stage

db.summary_data()        # árbol de data_dict
print(db.df_state)       # una fila por caso
```

Casi nada de lo que se llama como `db.metodo(...)` está definido en FRODO: se resuelve por
delegación en `sets`, `reader`, `residuals` y `stats`, en ese orden. Los detalles, en
[FRODO](#frodo).

## Módulos

| Módulo | En el código | Qué hace |
|---|---|---|
| [GANDALF](#gandalf) | `FotR.GANDALF` | Define el espacio de casos, genera las carpetas de simulación y envía los trabajos a SLURM. |
| [FRODO](#frodo) | `FotR.FRODO` | Lee bases de datos CFD y deja mallas, condiciones de vuelo y variables en `data_dict`, con una fila por caso en `df_state`. |
| [SAM](#sam) | `FotR.SAM` | Cálculo independiente del formato: tensores de entrenamiento, HDF5, derivadas por mínimos cuadrados, interpolación y clustering. |
| [LEGOLAS](#legolas) | `FotR.LEGOLAS` | Mallas CFD: lectura de HOPR, CGNS y Gmsh, censo, calidad, resolución LES, conversión y visor web. |
| [GIMLI](#gimli) | `FotR.GIMLI` | Aprendizaje no supervisado para posprocesado CFD. Implementa modelos de mezcla gaussiana (GMM); la interfaz admite más algoritmos. |
| [ARAGORN](#aragorn) | `FotR.ARAGORN` | Lanza herramientas externas: gmsh y XFOIL. |
| [SMEAGOL](#smeagol) | pyLOM | Reducción de modelos con pyLOM, dependencia externa y opcional. |
| La Luz de Eärendil | `FotR.EarendilsLight` | `some_light()`: qué implementación resuelve un método delegado y dónde está un método por su nombre, sin importar nada. |

## Los nombres

Cada nombre es también una sigla, en inglés como el código:

| Módulo | Sigla |
|---|---|
| GANDALF | **G**reat **A**lgorithm to **N**avigate **D**esign spaces **A**nd **L**aunch **F**lows |
| FRODO | **F**ramework for **R**eusable **O**rganized **D**ata **O**utput |
| SAM | **S**imulations & **A**nalytics **M**odule |
| LEGOLAS | **L**ightweight **E**xploratory **G**raphics **O**f **L**oaded **A**erodynamic **S**imulations |
| GIMLI | **G**rouping **I**nterface for **M**ultivariate **L**earning and **I**nference |
| ARAGORN | **A**utomated **R**unner for **A**erodynamic and **G**eneral **O**perational **R**esearch **N**umerical-solvers |
| SMEAGOL | **S**napshot **M**odal **E**xtraction **A**nd **G**eneration **O**f **L**ow-order models |

## Coste de importar

Cada módulo y cada formato se cargan la primera vez que se nombran, y las librerías pesadas
la primera vez que se usan.

| Operación | Tiempo |
|---|---:|
| `import FotR` | 3 ms |
| `from FotR import FRODO` | 292 ms |
| Flujo CODA completo (abrir, extraer, estadísticos) | 1,6 s |

Un flujo CODA no carga `torch`, `seaborn`, `scikit-learn` ni `plotly` en ningún momento. El
mecanismo está en [`FotR/_lazy.py`](../FotR/_lazy.py).
