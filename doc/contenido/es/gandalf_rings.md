# Rings

Un ring fija **el solver y la política de mallas** de una campaña. Entre los dos rings de CODA es
lo único que cambia: casos, geometría, parámetros y Slurm viven en `BaseRing` y se comparten. El
de HORSES3D hereda casos y parámetros, pero escribe y lanza a su manera: un `.control` por orden
polinómico y `run.sh` en lugar de plantillas de Slurm.

| Ring | Malla | Método propio | Se lee con |
|---|---|---|---|
| [`coda`](#gandalf/rings/coda) | Una, compartida por todos los casos | `generate_folders(mesh_path=...)` | `FRODO(format='CODA')` |
| [`coda_single`](#gandalf/rings/coda_single) | Una por caso | `generate_folders(mesh_paths=[...])` | `FRODO(format='CODA_SINGLE')` |
| [`horses3d`](#gandalf/rings/horses3d) | Una, compartida, con `g<n>` en el nombre | `generate_folders(control_template=..., p_levels=[...])`, `submit_cases`, `fsp_report` | `FRODO(format='HORSES3D')` |

Se elige con `ring=` en el constructor. Por defecto es `'coda'`, el comportamiento anterior a la
división en rings.

## El orden de la campaña

Cada método comprueba que el anterior ha dejado su parte hecha y, si no, lanza `RuntimeError`.

```text
define_cases        →  case_tensor, design_vars, df_cases
define_geom_file    →  df_geom, array_ptos            (opcional)
add_param /
compute_param       →  columnas nuevas en df_cases    (opcional)
generate_folders    →  outputs/<caso>/, columnas 'folder' y 'exist'
                       + metadata/cases_metadata.json
assign_jobs         →  nodo y CPUs en cada .sh; fija file_sh
submit_cases        →  sbatch
```

> [!NOTE]
> `define_geom_file` y los parámetros son opcionales, pero una columna que se use en
> `compute_param` o en `folder_fmt` tiene que existir antes.

## Carga diferida

`RING_REGISTRY` asocia cada ring con `'.modulo:Clase'` e importa la clase en el primer acceso:
construir un GANDALF con `ring='coda'` no carga `coda_single`. En `rings/base.py`,
`scipy.stats` no se importa hasta `define_cases` (que usa `qmc`) o el warp de `Backpack` (que
usa `truncnorm`). Las reglas para añadir código pesado están en [FotR/_lazy.py](../FotR/_lazy.py).

Los ejemplos siguen el orden de la campaña.
