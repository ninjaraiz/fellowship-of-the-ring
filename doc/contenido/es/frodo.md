# FRODO

FRODO (*Framework for Reusable Organized Data Output*) lee una base de datos de simulaciones y la deja en dos estructuras: `data_dict`, con
mallas, condiciones de vuelo y variables por grupo CAD, y `df_state`, con una fila por caso y
su estado en disco. Es un coordinador: al construirse elige, según `format`, cuatro objetos
—`reader`, `sets`, `residuals` y `stats`— y les delega el trabajo. Lo único que calcula por
sí mismo es `merge_datasets`.

*Alguien tenía que cargar con los datos.*

## Formatos

| Formato | reader | sets | stats | residuals | Argumento obligatorio |
|---|:---:|:---:|:---:|:---:|---|
| [`CODA`](#frodo/coda) | sí | sí | sí | sí | — |
| [`CODA_SINGLE`](#frodo/coda_single) | sí | sí | sí | sí | — (una malla por caso) |
| [`NUMPY`](#frodo/numpy) | sí | sí | sí | no | `file=` |
| `NUMPYFILE` | sí | sí | no | no | `file=` (obsoleto) |
| [`PYLOM`](#frodo/pylom) | sí | sí | no | no | `file=` |
| [`HORSES3D`](#frodo/horses3d) | sí | sí (`to_tecplot`) | no | sí | — (acepta `strict=`) |

## Construcción

```python
db = FRODO(DATASETS / 'data_TIFON/rans5', format='CODA', name='rans5')
db.extract_inputs(id_groups=(3,), vtu_type='surface')            # malla y condiciones de vuelo
db.extract_outputs(stage=0, id_groups=(3,), vtu_type='surface')  # solución
```

- El `reader` es obligatorio: si el formato no está registrado, el constructor lanza
  `ValueError`. Los otros tres son opcionales; si faltan, el atributo vale `None` y se emite
  un `UserWarning`.
- FRODO se queda con dos argumentos, `name` (por defecto `'FRODO Database'`) y
  `update_df_state` (por defecto `False`), y pasa el resto sin tocar al constructor del
  reader. Por eso los argumentos obligatorios dependen del formato, y si falta uno el
  `TypeError` lo lanza el reader, no FRODO.
- `extract_inputs` va antes que `extract_outputs`: el reader escribe las variables de
  solución dentro del grupo CAD que crea `extract_inputs`.

## Delegación

Cuando un atributo no existe en FRODO, `__getattr__` lo busca en `sets`, `reader`,
`residuals` y `stats`, **en ese orden**, y devuelve el primero que lo tenga. `db.add_aux(...)`
es `db.sets.add_aux(...)`.

| Consecuencia | Qué implica |
|---|---|
| Solo actúa si falla la búsqueda normal | Los atributos de la instancia (`format`, `root_dir`, `data_dict`, `df_state`, `name`…) no se delegan nunca. |
| La firma depende del formato | `db.extract_inputs` llega a `CODAReader.extract_inputs` en una base y a `NUMPYReader.extract_inputs` en otra. Vale el docstring del reader concreto, no el de FRODO. |
| Las colisiones se resuelven en silencio | Si dos objetos definen el mismo nombre, gana el primero del orden anterior. |

`help(db.extract_inputs)` no ayuda, porque FRODO declara `extract_inputs` y `extract_outputs`
como `(*args, **kwargs)`. `some_light` dice qué implementación se alcanza con **esta** base:

```python
db.some_light('extract_inputs')
#   FRODO.extract_inputs  →  CODAReader.extract_inputs
#       reached through .reader   (format 'CODA')
#       FotR/characters/readers/coda.py:767
#
#     extract_inputs(id_groups, vtu_type='surface', method_to_sort='lexsort',
#                    cases_idx='all', subset=None, verbose=False) -> None
```

Recorre la misma tupla `_LIGHT_DELEGATES` que `__getattr__`, en el mismo orden, así que la
respuesta es exacta. `FRODO.some_light('compute_param')` busca un método por su nombre en
todo el paquete leyendo el código con `ast`, sin importar nada.

## Atributos

| Atributo | Contenido |
|---|---|
| `format` | Clave con la que se eligen las cuatro piezas en los registros. |
| `root_dir` | Raíz de la base de datos, en ruta absoluta. |
| `reader` | Lector del formato. Siempre presente. |
| `sets`, `residuals`, `stats` | Las otras tres piezas, o `None`. |
| `sim_metadata` | Metadatos por caso recogidos al recorrer la base. |
| `df_state` | Una fila por caso con su estado en disco. No existe si `initial_parse=False`. |
| `data_dict` | Datos extraídos. Vacío hasta llamar a `extract_inputs`. |

`db.metadata` no es un atributo de FRODO: se delega en `reader.metadata`, donde están
`df_cases`, `design_vars`, `eq_type`, `folder_fmt` y `num_stages`. Las instancias que
devuelven `copy()` y `merge_datasets()` sí lo fijan como atributo propio, que a partir de ahí
tapa al del reader. Antes de modificar `db.metadata`, conviene saber cuál de los dos es.

## Fusionar bases: `merge_datasets`

Método estático. Interpola todas las mallas de origen sobre una de referencia, concatena los
`FlCc` y reconstruye `df_cases` (y `df_state`, y `df_post` en CODA) para que describan
exactamente los casos extraídos. Dos reglas explican casi todos sus errores:

- `FlCc` decide qué casos se fusionan.
- No hay deduplicación silenciosa: si el mismo caso físico aparece en dos fuentes, lanza
  `ValueError`.

> [!NOTE]
> Necesita una clase `Sets`, porque la homogeneización de malla pasa por
> `sets.interpolate_msh2msh`. Con CODA_SINGLE, que guarda una malla por caso, lanza
> `NotImplementedError`.
