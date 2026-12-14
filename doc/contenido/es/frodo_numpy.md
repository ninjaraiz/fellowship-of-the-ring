# NUMPY

Un `.npy` con un diccionario que ya tiene la forma de un grupo CODA (`Coord`, `FlCc`, `Conec`,
`Vars[stage][variable]`). Lo escribe `CODASets.save_to_npy` y se abre con
`FRODO(..., format='NUMPY', file=...)`. El reader carga el fichero entero al construir `FRODO`;
no recorre carpetas ni lee `.vtu`.

| Pieza | Qué hace |
|---|---|
| [reader](#frodo/numpy/reader) | Copia los arrays del `.npy` a `data_dict` con el esquema de CODA. |
| [sets](#frodo/numpy/sets) | `CODASets`, la misma clase que CODA. Quedan fuera los métodos que necesitan un grupo de volumen o las carpetas de los casos. |
| [stats](#frodo/numpy/stats) | `CODAStats`. Para comparar stages, el `.npy` debe llevar los dos: `save_to_npy(stage='all')`. |

Las explicaciones completas de cada método de `sets` y `stats` están en [CODA](#frodo/coda);
aquí se ve su comportamiento sobre un `.npy`.
