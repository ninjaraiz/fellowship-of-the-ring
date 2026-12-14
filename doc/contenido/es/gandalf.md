# GANDALF

GANDALF (*Great Algorithm to Navigate Design spaces And Launch Flows*) prepara una campaña antes
de que exista un solo resultado: define el espacio de casos, escribe las carpetas de simulación y
envía los trabajos a Slurm. Cuando el solver termina, los resultados se leen con
[FRODO](#frodo). La malla que GANDALF copia en `MESH/` de cada caso se puede revisar antes con
LEGOLAS (condiciones de contorno, caras, áreas y orden de nodos).

*Llega cuando la cola se lo permite.*

## Arquitectura

```text
GANDALF(root_dir, eq_type, num_stages, ring=...)      fachada, sin lógica propia
  └─ _ring ──► CODARing, CODASingleRing o Horses3DRing
                 └─ hereda de BaseRing
                      ├─ define_cases          espacio de diseño
                      ├─ define_geom_file      geometría del perfil
                      ├─ add_param             columna desde un array
                      ├─ compute_param         columna desde una fórmula
                      ├─ assign_jobs           reparto por nodos
                      ├─ submit_cases          sbatch
                      ├─ recover_pending_jobs
                      └─ Backpack              no se delega
                 └─ generate_folders           lo único propio de cada ring
```

`GANDALF` guarda un único atributo propio, `_ring`, y le reenvía el resto de lecturas **y de
escrituras**: `gdf.df_cases = otro` modifica el ring, así que fachada y ring nunca divergen. El
ring se elige con `ring=` en el constructor; por defecto es `'coda'`. Los rings se describen en
[Rings](#gandalf/rings).

La fachada existe por compatibilidad: cuando la lógica se dividió en rings, la clase `GANDALF` se
mantuvo con la misma firma para no romper el código existente.

## Qué implementación se ejecuta

`help(gdf.generate_folders)` muestra el método del ring, pero antes hay que saber qué ring se
eligió. `some_light` lo resuelve sobre el objeto:

```python
gdf.some_light('generate_folders')

#   GANDALF.generate_folders  →  CODASingleRing.generate_folders
#       reached through ._ring
#       FotR/characters/rings/coda_single.py:35
#
#     generate_folders(base_files, mesh_paths, script_dir,
#                      folder_fmt='aoa_{AoA:.2f}_mach_{Mach:.3f}_h_{h:.0f}',
#                      overwrite=False, update_base_files=False,
#                      data_to_update=None) -> None
```

La firma ya muestra la diferencia entre rings: `mesh_paths`, una lista, en `coda_single`; con
`ring='coda'` la misma consulta devuelve `CODARing.generate_folders` con un único `mesh_path`.
`some_light` recorre `_LIGHT_DELEGATES` (`('_ring',)` en GANDALF), la misma ruta que sigue
`__getattr__` al llamar al método.

## Métodos especiales

| Método | Qué resuelve |
|---|---|
| `__getattr__` | Busca en el ring. Falla si el nombre es un dunder, si está en `_NON_DELEGATED` o si el ring tampoco lo tiene. |
| `__setattr__` | Reenvía las escrituras al ring, salvo la de `_ring`. |
| `__delattr__` | Lo mismo, para `del`. |
| `__dir__` | Añade los atributos del ring, para el autocompletado y `help()`. |
| `__copy__` / `__deepcopy__` | Copian el ring en lugar de compartirlo: dos GANDALF nunca comparten el mismo `df_cases`. |
| `__getstate__` / `__setstate__` | Pickle, guardando solo el ring. |

## La excepción: Backpack

`_NON_DELEGATED` es un `frozenset` con un solo nombre, `'Backpack'`. Es deliberado: las
utilidades viven en un único sitio, `BaseRing.Backpack`, descrito en
[Backpack](#gandalf/backpack).

> [!NOTE]
> Son dos fallos distintos. `gdf.Backpack` falla por `_NON_DELEGATED`; `GANDALF.Backpack` falla
> porque `__getattr__` solo actúa sobre instancias, nunca sobre la clase. Por eso el mensaje de
> error dice `type object`.
