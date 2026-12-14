# SAM

SAM (*Simulations & Analytics Module*) reúne el cálculo que no depende del formato: tensores de
entrenamiento, lectura de HDF5, ordenación de nubes de puntos, derivadas por mínimos cuadrados,
interpolación entre mallas y utilidades de los readers. **No se instancia**: todo se llama como
`SAM.Area.funcion(...)` y casi todo es `@staticmethod`. La única excepción es `SAM.HDF5reader`,
que guarda la ruta del fichero y su índice de datasets.

*Lleva la mochila. Y al poni.*

```python
from FotR import SAM

SAM.DictVisualizer.rich_tree(db.data_dict)
files = SAM.Backpack.pattern_pocket.find_files(path, endswith='.vtu')
grad  = SAM.DifferentialOperators.gradient(X, f)

h5  = SAM.HDF5reader('results.h5')        # la excepción: se instancia
arr = h5.load_to_numpy('group/dataset')
```

## Áreas

| Área | Qué hace | Quién la usa |
|---|---|---|
| [Gardener](#sam/gardener) | Tabla 2-D `[coordenadas, condiciones de vuelo, aux, salidas]`, una fila por par (punto, caso), y su normalización. | código de usuario |
| [HDF5reader](#sam/hdf5reader) | Datasets de un `.h5` como array de NumPy o tensor de PyTorch. | código de usuario |
| [Backpack](#sam/backpack) | Patrones de nombre de fichero, logs de CODA, conectividad de PyVista, malla y cabecera `.hsol` de HORSES3D, evaluador seguro de fórmulas. | readers y sets |
| [Weapons](#sam/weapons) | Ordenación de nubes de puntos de superficie, derivadas de superficie y volumen, clustering GMM y núcleos de interpolación entre mallas. | sets y código de usuario |
| [DifferentialOperators](#sam/differentialoperators) | Gradiente, jacobiano y divergencia por mínimos cuadrados móviles, sin conectividad. | código de usuario |
| [DictVisualizer](#sam/dictvisualizer) | Árbol de un diccionario anidado con la forma y el tipo de cada hoja. | `FRODO.summary_data` y código de usuario |

## Buscar una función

Con seis áreas y clases anidadas, la ruta completa (`SAM.Backpack.pattern_pocket.find_files`)
es difícil de recordar, y `help()` necesita el objeto, no el nombre. `SAM.some_light` busca por
nombre leyendo el código con `ast`, sin importar torch, pyvista ni seaborn:

```python
SAM.some_light('find_files')
#   2 matches for 'find_files':
#       SAM.Backpack.pattern_pocket.find_files       (FotR.characters.sam)
#       SAM.Backpack.pattern_pocket_ant.find_files   (FotR.characters.sam)
```

## Ordenar antes de derivar

Una extracción de superficie llega sin orden, y una derivada a lo largo de una curva sin orden
no tiene sentido. `Weapons` ofrece cuatro ordenaciones; la adecuada depende de si la curva es
cerrada y de lo irregular que sea el muestreo. `DifferentialOperators` no necesita orden: ajusta
un polinomio local en cada vecindad.

## Importaciones diferidas

`torch`, `pyvista`, `scikit-learn`, `seaborn` y `matplotlib` son sustitutos perezosos
([FotR/_lazy.py](../FotR/_lazy.py)) que se importan la primera vez que se pide un atributo.

> [!NOTE]
> `from libreria import Nombre` no se puede diferir así, porque el nombre se liga al importar:
> esas importaciones van dentro de la función que las usa. El módulo lleva
> `from __future__ import annotations` para que una anotación como `x: torch.Tensor` no dispare
> la importación al definir la función.

## Avisos

> [!WARNING]
> `Backpack.pattern_pocket_ant` es la versión anterior de `pattern_pocket` y se mantiene solo por
> compatibilidad. El código nuevo usa `pattern_pocket`.

> [!WARNING]
> `Backpack.HorsesLazyField.load()` lanza `NotImplementedError`: SAM todavía no lee el binario
> Fortran `.hsol`, solo su cabecera, con `read_horses_hsol_header`.
