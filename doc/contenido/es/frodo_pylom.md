# PYLOM

Un `Dataset` de pyLOM guardado en `.h5`: coordenadas `xyz`, variables por caso (`aoa`, `mach`…)
y campos por punto. A diferencia de CODA y NUMPY, `data_dict` tiene tres cubos, `inputs`,
`outputs` y `aux`, y un diccionario de alias decide qué entra en cada uno.

| Pieza | Qué hace |
|---|---|
| [reader](#frodo/pylom/reader) | Abre el `Dataset` y reparte variables y campos en los tres cubos según los alias. |
| [sets](#frodo/pylom/sets) | Acceso a coordenadas, variables y campos; tensor de entrenamiento; vuelta a un `Dataset` de pyLOM. |

> [!WARNING]
> Necesita pyLOM instalado o en el `PYTHONPATH` antes de importar FotR. Sin él,
> `format='PYLOM'` no está disponible.
