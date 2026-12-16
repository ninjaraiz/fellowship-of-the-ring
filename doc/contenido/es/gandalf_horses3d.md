# horses3d

Un caso de HORSES3D es una escalera: el mismo caso físico a varios órdenes polinómicos `p`, cada
uno reiniciando desde el anterior. El ring escribe un `file_control_p<p>.control` por orden a
partir de una plantilla que **ya funciona**, cambiando claves (`mach number = ...`) en lugar de
sustituir marcadores: la plantilla se puede lanzar tal cual.

| Lo pone | Qué |
|---|---|
| el ring | `mesh file name`, `Polynomial order`, `solution file name` = `RESULTS/<tag>_g<g>p<p>.hsol` y la escalera de reinicios |
| `control_values` | claves comunes, con el valor de una columna de `df_cases` o un valor fijo |
| `p_values` | claves de un orden concreto, por ejemplo un `final time` absoluto mayor para `p=3` |
| `extra_dirs` + `data_to_update` | carpetas como `ActuatorDef/`, con marcadores como en CODA |

El nombre de la malla tiene que llevar `g<n>` y coincidir con el atributo `Ngeo` del `.h5`, y
ningún `p` puede ser menor que él. Si no se cumple, el ring da error antes de escribir nada.

> [!NOTE]
> **Superficies interiores.** HORSES3D crea una zona por cada nombre de `BCNames` y exige un
> `type` para todas, también para las superficies interiores que se dejan en la malla para
> refinarla (en la turbina, `rotor_cylinder` y `disk_side`). Esas superficies tienen un elemento a
> cada lado, así que el solver las trata como caras interiores y la zona queda vacía
> (`Number of faces: 0` en el log): su tipo no se aplica nunca. No hace falta declararlas: si
> faltan, el ring añade `#define boundary ... type = FreeSlipWall` a cada control y lo indica en la
> salida. Si lo que falta es una frontera real, es un error, porque cambiaría la física.

## Qué se puede cambiar del .control

Cualquier línea `clave = valor` de la plantilla **fuera** de un bloque `#define ... #end` se puede
cambiar; si la clave no existe, se añade antes del primer bloque. Mayúsculas y espacios de la
clave no cuentan (`'Reynolds number'` y `'reynolds  number'` son la misma).

| Clave | Quién la pone | Se puede cambiar |
|---|---|---|
| `mesh file name`, `Polynomial order`, `solution file name` | el ring | **no**: pasarlas en `control_values` o `p_values` es un error |
| `restart`, `restart file name`, `restart polorder` | el ring, según la escalera (el primer `p` desde cero, cada siguiente desde el anterior) | sí, con `p_values[p]`; por ejemplo, para que el primer `p` reinicie desde otro caso |
| cualquier otra fuera de `#define` (`mach number`, `Reynolds number`, `final time`, `cfl`, `dcfl`, `Number of time steps`, `autosave ...`, `LES model`, `use actuatorline`...) | la plantilla | sí: `control_values` (todos los `p`) y `p_values[p]` (uno) |
| lo que va dentro de `#define ... #end` (fronteras, monitores, sondas, IBM, estadísticas) | la plantilla | **no**: se copia tal cual; para cambiarlo, otra plantilla |
| ficheros que no son el control (`ActuatorDef/`, `SETUP/`) | `extra_dirs`, `setup_dir` | sí, con marcadores y `data_to_update`, como en CODA |

Orden de aplicación: plantilla → `control_values` → escalera de reinicios → `p_values[p]` →
claves del ring. Gana la última.

| Valor en Python | Se escribe | Ejemplo |
|---|---|---|
| nombre de una columna de `df_cases` | el valor de ese caso | `'mach number': 'M'` |
| `float`, `int` | el número | `'final time': 150.0` → `150.0` |
| `True` / `False` | `.true.` / `.false.` | `'save gradients with solution': True` |
| `str` que no es una columna | tal cual, **comillas incluidas** si el solver las espera | `'autosave mode': '"time"'`, `'riemann solver': 'roe'` |
| `None` | borra la línea | `'write dt restriction': None` |

> [!NOTE]
> Antes de escribir, el ring comprueba que cada control conserva las claves sin las que HORSES3D
> no arranca (`mesh file name`, `restart`, `restart file name`, `solution file name`,
> `number of time steps`, `output interval`, `convergence tolerance`; en Navier–Stokes también
> `mach number` y `reynolds number`). Borrar una con `None` es un error inmediato, no un trabajo
> que muere en la cola. Los comentarios (`!`) se eliminan.

## Prueba FSP

**Free-Stream Preservation.** Junto a cada control, el ring escribe `fsp_p<p>.control`: mismo
flujo, misma malla y mismo orden, pero con `Inflow` en todas las fronteras y sin actuador, IBM,
monitores ni reinicio. La corriente uniforme es entonces solución exacta, y una malla sana la
conserva hasta el redondeo. También salen las claves `wall function...`, porque HORSES3D aplica la
ley de pared a las zonas que nombra sea cual sea su `type`; además se pone `use trip = .false.`
(el forzado de transición) y se quitan las `acoustic ...` (FWH). Se lanza con `submit_cases(p, repo, fsp=True)` y se evalúa con
`fsp_report(p)`, que compara la solución final con la inicial: si cambia más que la tolerancia
(por defecto `1e-6` relativo), la malla tiene un defecto (jacobianos, caras mal cosidas) y el
informe indica el elemento. Los residuos no sirven para esto: a Mach bajo no bajan del redondeo
de unos flujos de energía muy grandes aunque la solución no cambie. FRODO no lee estos controles.

*Golpear la roca antes de entrar en Moria.*

```python
repo = '~/repos/horses3d-gpu'                       # el solver, siempre explícito
gdf = GANDALF(root, ring='horses3d')                # sin eq_type ni num_stages
gdf.define_cases(method='external', external_dataframe=df)
gdf.generate_folders(control_template=..., mesh_path=..._g2_mesh.h5,
                     tag='wt', folder_fmt='tsr_{tsr:.1f}', p_levels=[2, 3])
gdf.submit_cases(2, repo, fsp=True, dry_run=False)  # prueba de la malla
gdf.fsp_report(2)
gdf.submit_cases(2, repo, dry_run=False)            # cálculo real
gdf.submit_cases([2, 3], repo, ngpu=4, dry_run=False)   # p2 → p3 encadenados
```

### Conservar condiciones en la FSP

Algunas condiciones también admiten la corriente uniforme como solución exacta, y conviene que la
FSP las pruebe junto con la malla:

- **Las caras `Periodic` de un sector**, si U∞ es paralela al eje de rotación (AOA 0): el estado
  uniforme no cambia al girar alrededor del eje. Conservarlas comprueba además el emparejamiento
  de caras, que es lo más delicado de una malla de sector.
- **Un `TotalInflow` con p₀∞ y T₀∞**, o **un `Outflow` con p∞**: imponen el mismo estado libre.

`generate_folders(..., fsp_keep_zones=[...])` copia del control del caso el `#define boundary` de
esas zonas y los monitores de superficie cuyo `marker` es una de ellas; el resto de zonas va a
`Inflow`. `fsp_keep_defines=[...]` conserva además otros bloques por su cabecera, como el
controlador `mass flow balance`. Si una frontera tiene `mass flow statistics = .true.`, HORSES3D
exige un monitor `mass-flow` activo sobre ella; por eso los monitores de las zonas conservadas
también se quedan, renumerados 1…n: HORSES3D cuenta los bloques `#define surface monitor` y solo
lee los de número 1…n.

| Error o aviso | Cuándo |
|---|---|
| `ValueError` | una zona `Periodic` sin su `coupled boundary` en la lista; un bloque `a__b` con una zona conservada y otra no (hay que separarlo en la plantilla); una zona que no es de la malla; un bloque de `fsp_keep_defines` que el control no tiene |
| aviso | `minimum settle steps` de un bloque conservado no supera `fsp_steps`: el controlador podría mover una presión durante la prueba, y con áreas distintas en las dos fronteras `equal-mass-flow` no se cumple con flujo uniforme |

Todo se comprueba antes de escribir ninguna carpeta. `fsp_report` no cambia, y las listas quedan
en `cases_metadata.json`.

```python
gdf.generate_folders(control_template=..., mesh_path=..._g2_mesh.h5, tag='adp',
                     folder_fmt='adp_M_{M:.2f}', p_levels=[2, 3],
                     fsp_keep_zones=['periodic_1', 'periodic_2', 'core_sink', 'core_source'],
                     fsp_keep_defines=['mass flow balance'])
```

## Lanzamiento

`assign_jobs` no existe en este ring (lanza `NotImplementedError`): `run.sh` recibe nodo, GPUs y
CPUs como argumentos y comprueba control, solver y `SETUP` antes de llamar a `sbatch`. En una
sesión nueva, `submit_cases` y `fsp_report` recuperan la campaña de `cases_metadata.json`.

**El solver se elige en cada lanzamiento.** `submit_cases(p, repo, ...)` exige la ruta del
repositorio de HORSES3D (por ejemplo, el clon de una rama de desarrollo) y la pasa a `run.sh`
como `HORSES3D_REPO`, ignorando la del entorno. Antes de planificar nada comprueba que el
repositorio tenga `Solver/bin/horses3d.<solver>` y que esté en una rama; `branch` es por defecto
la rama actual y, si se indica, tiene que coincidir. El `SETUP` de cada caso debe compilarse
contra el mismo repositorio (`HORSES3D_REPO=<repo> build_setup.sh GPU`), y `run.sh` lo comprueba.

**Órdenes encadenados.** `p` admite una lista ascendente, por ejemplo `[2, 3, 4, 5]`. En cada
caso, cada orden se envía con `DEPENDENCY=afterok:<trabajo del orden anterior>`, y `run.sh` se lo
pasa a `sbatch` junto con `--kill-on-invalid-dep=yes`: Slurm arranca p3 solo cuando p2 termina
bien, y lo cancela si p2 falla. Mientras tanto `run.sh` no exige el fichero de reinicio, porque lo
escribirá el trabajo al que espera.

- Un orden ya empezado se salta y no deja trabajo al que esperar: el siguiente se envía sin
  dependencia y necesita su fichero de reinicio.
- Si un orden falla, o no tiene control, el resto de la cadena de ese caso no se envía.
- El resultado tiene una fila por caso y orden, con las columnas `p` y `depends_on`.
- Las pruebas FSP no se encadenan.
- `ngpu` y `ncpus` admiten un diccionario `{p: n}` con los recursos de cada orden, por ejemplo
  `ngpu={2: 1, 3: 1, 4: 1, 5: 2}`.
