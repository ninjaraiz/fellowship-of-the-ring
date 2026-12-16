# PLAN — Pipeline HORSES3D: GANDALF → casos → lanzamiento → FRODO

> Acordado con el usuario el 18/11/2026. Estado de cada paso al final. Resumen operativo en
> [`HANDOFF.md`](HANDOFF.md).

## Objetivo

Que una campaña de HORSES3D se cree, se lance y se lea con FotR sin montar nada a mano, con
la misma estructura que CODA:

```
<raíz>/
├── metadata/   cases_metadata.json, df_cases.csv, (LEEME.md del usuario)
├── sources/    (opcional, del usuario: mallas de partida, plantillas)
└── outputs/<caso>/
    ├── file_control_p2.control      ← uno por p (escalera de restart)
    ├── file_control_p3.control
    ├── fsp_p2.control               ← prueba FSP (no la lee FRODO)
    ├── run.sh -> utils_H3d/run.sh
    ├── MESH/<malla>_g<g>_mesh.h5    ← copia
    ├── ActuatorDef/ … SETUP/ …      ← opcionales
    ├── RESULTS/<tag>_g<g>p<p>.hsol  (+ FSP/<tag>_g<g>p<p>_fsp.*)
    └── LOG/
```

Primer uso: la turbina del Blind Test de la NTNU (`~/Documentos/COMAC/wind_turbine_ansa`,
malla `Wind_turbine_disk_fluid_cgns_g2_mesh.h5`). Sus condiciones iniciales y su física
quedan para después: el pipeline no depende de ellas.

## Decisiones

| tema | decisión |
|---|---|
| nombres | la malla lleva `g<g>` en el nombre; cada solución es `RESULTS/<tag>_g<g>p<p>.hsol` (etiqueta corta de campaña + g de la malla + p del control) |
| plantilla | un `.control` real; el ring reescribe **claves** (`key = value`), no marcadores, y los comentarios se quitan (ficheros de caso sin comentarios). Los `#define` se copian tal cual salvo tres excepciones: claves dentro de un bloque con `'<cabecera>: <clave>'`, `#define boundary` añadidos para zonas interiores que falten, y la FSP, que quita todos los bloques y escribe los suyos |
| malla | se **copia** en `MESH/` de cada caso |
| caso sin `.hsol` | estado **pendiente**, no error |
| módulo común ring/reader | **no hay**: como en CODA, el ring escribe y el reader lee por su cuenta; el puente es `cases_metadata.json` (columna `folder`). Excepción desde el 25/11: la regla de `g` (`MESH_G_RE`/`mesh_name_orders`) y la de «terminado» (`is_finished`) viven en `solver_tools/horses3d.py` y las usan los dos; un test parametrizado de ida y vuelta lo comprueba con nombres límite |

## 1. Ring `horses3d` — `FotR/characters/rings/horses3d.py`

`Horses3DRing(BaseRing)`, registrado como `RING_REGISTRY['horses3d']`.

- `__init__` propio: sin `num_stages` ni `eq_type` de CODA (acepta y guarda lo que pase la
  fachada). Crea `metadata/`.
- Hereda `define_cases`, `add_param`, `compute_param`.
- `generate_folders(control_template, mesh_path, tag, folder_fmt, p_levels=(2,),
  control_values=None, p_values=None, extra_dirs=None, data_to_update=None,
  setup_dir=None, run_script=None, fsp=True, fsp_steps=..., overwrite=False)`:
  - malla: existe, `Ngeo` del `.h5` y `g<Ngeo>` en el nombre; todo `p ≥ g`;
  - por caso: `MESH/` (copia), `RESULTS/`, `LOG/`, enlace a `run.sh`;
  - por p: `file_control_p<p>.control` con `mesh file name`, `Polynomial order`,
    `solution file name` y la escalera de restart (el primer p desde cero; cada siguiente
    reinicia desde el anterior con `restart polorder`); `control_values` =
    `{clave: columna de df_cases | valor}`, `p_values` = `{p: {clave: valor}}`;
  - `extra_dirs` (p. ej. `ActuatorDef/`) copiados, con marcadores vía `data_to_update`
    (reutiliza `_resolve_update_value` de `rings/coda.py`);
  - `setup_dir` → `SETUP/` (se compila aparte con `build_setup.sh`);
  - `cases_metadata.json` con `solver`, `tag`, `mesh` (fichero, g), `p_levels`, `fsp`.
- **Modo FSP (Free-Stream Preservation)** — prueba de la malla, no física: `fsp_p<p>.control`
  con `Inflow` en todas las fronteras de la malla (las de `BCType` 100, interiores, fuera),
  sin línea/disco actuador, IBM, monitores ni superficies, sin reinicio activo
  (`restart = .false.`, pero con `restart file name`, que HORSES3D exige siempre), pocos pasos y salida en
  `RESULTS/FSP/`. Una malla válida conserva la corriente libre: la solución final no se mueve de la inicial
  más que el redondeo (`fsp_report` compara las dos; los residuos no sirven de criterio).
  FRODO no lo lee (el nombre no es `file_control_p<p>.control`).
- `submit_cases(p, repo, arch='GPU', node='n001', ngpu=1, cpus_per_gpu=16, ncpus=48,
  branch=None, solver='ns', fsp=False, cases=None, dry_run=True)`:
  `HORSES3D_REPO=<repo> ./run.sh <control> …` en cada caso; `run.sh` detecta el clúster.
  `repo` es obligatorio (diario, 20/11). `p` puede ser una lista ascendente de órdenes
  encadenados con `afterok` (22/11) y `ngpu`/`ncpus` un `{p: n}`. Un orden **terminado** se
  salta y el siguiente va sin dependencia (su reinicio existe); uno **empezado sin terminar**
  se salta y corta la cadena del caso (25/11); uno fallido o sin control, también.
- `load_campaign()`: recupera la campaña de `cases_metadata.json` en una sesión nueva. `assign_jobs` (plantillas `%NODO` de CODA)
  no aplica: error explicativo.
- `fsp_report(p)`: compara por caso la solución final de la FSP con la inicial (tolerancia
  relativa, 1e-6 por defecto) y da el peor elemento; los residuos de `RESULTS/FSP/` solo se
  informan (a Mach bajo no bajan del redondeo: diario, job 4271).

## 2. Reader — `FotR/characters/readers/horses3d.py`

- `g`: token `g<n>` del nombre de la malla (vale `..._cgns_g2_mesh.h5` y `..._v2g2_mesh.h5`),
  con el atributo `Ngeo` del `.h5` como respaldo.
- Estado por solución (`status`: `pending` / `started` / `finished`, por `.hsol` final con
  terminador 99, autosaves y `.residuals`; `started` cubre «corriendo» y «cortado antes de
  acabar»); en `df_state`, `p_finished` y `state`.
- Ya no son error: `.hsol` ausente (pendiente), restart cuyo fichero producirá un p anterior
  del mismo caso, `restart polorder ≥ p` (aviso: continuar un p desde otro caso es legítimo).
  Siguen siendo error: p del nombre ≠ control, p < g, mallas distintas en un caso, malla
  inexistente y, en modo estricto (el de defecto), `g` del nombre distinto del `Ngeo` del
  `.h5` (`test_horses3d.py::test_g_in_name_disagreeing_with_ngeo_raises_strict`).
- Ficheros relacionados: autosaves `<stem>_<iter10>.hsol`, salidas del actuador
  `<stem>_Actuator_*`, sondas `<stem>.<n>.probe`.
- `extract_outputs`: error claro si alguna solución pedida no está terminada.

## 3. Tests

- `test_rings_horses3d.py`: carpetas, controles por clave, escalera de restart, copia de
  malla, marcadores, JSON, FSP, errores; `submit_cases` en seco.
- Ida y vuelta: ring → `Horses3DReader(strict=True)` (todo pendiente) → `.hsol` sintético
  completo (terminado).
- `test_horses3d.py`: `g` nuevo, estados; los que esperaban error por `.hsol` ausente.

## 4. Documentación

`doc/gandalf/` (TARGETS, tabla de rings ES/EN, i18n, `examples.json`), `doc/frodo_sam/`
regenerado, ejemplo `examples/gandalf/horses3d_wind_turbine.py`, HANDOFF, `graphify update .`.

## 5. Después (fuera de este plan)

Turbina: modelo de rotor, IBM, condiciones iniciales y física (las decide el usuario); FSP y
prueba corta antes de producción. Luego: monitor en directo para HORSES3D (hecho, ADP-06), hitos M2–M5 del
`.hsol`, LEGOLAS desde cero.

## Estado

| paso | estado |
|---|---|
| 1. Ring + FSP | hecho (18/11/2026) |
| 2. Reader | hecho (18/11/2026) |
| 3. Tests | hecho: 39 nuevos, 354 en total (19/11/2026) |
| 4. Documentación | hecho: visores regenerados, ejemplo, HANDOFF §13 |
| 5. Turbina | FSP p2 superada (job 4271, 19/11/2026); disco actuador, recursos y escalera p2→p5 lanzados (22/11); queda del usuario: modelo de rotor, IBM y condiciones iniciales |
| 6. Tecplot con `horses2plt` | hecho (24/11/2026): `db.to_tecplot`, validado con Mariño 2024 A p2; script versionado y huella de opciones (25/11) |
| 7. Auditoría | 25/11/2026: valorada y corregida en `fix/legolas_horses` (ver «Respuesta») |
| 8. Caso ADP fan (NASA) | **en curso** (15/12/2026): formato HORSES3D en LEGOLAS y FRODO con un caso nuevo; ver «Incidencias abiertas» (ADP-01 a ADP-06 resueltos). Rama del área: `fix/horses` |

## Incidencias abiertas

Fallos que salen al usar el formato HORSES3D con casos nuevos. Desde el 16/12/2026 se trabajan
todos en la rama del área, `fix/horses` (los de LEGOLAS, en la suya), un commit por fallo con su
identificador en el mensaje: `git log --grep ADP-03` da el arreglo (skill `fotr-desarrollo`).
ADP-01 y ADP-02 se hicieron antes de esa regla, en `fix/legolas_viewer_adp` y
`fix/horses3d_fsp_wall_function`, ya fusionadas y borradas. ADP-03 empezó en
`feat/horses3d_fsp_keep_zones`, renombrada a `fix/horses`.

### ADP-01 — El visor de LEGOLAS da error en el navegador (15/12/2026, resuelto en `fix/legolas_viewer_adp`)

- **Caso:** `~/Documentos/COMAC/ADP_fan_NASA/sources/legolas.ipynb`, malla gmsh
  `adp_sector22.5_nth2_ngeo2.msh` (sector de 22,5°, 31 198 hex p2, 315 544 nodos, 11 zonas,
  `periodic_1`/`periodic_2` con 15 619 caras cada una). `LEGOLAS(mesh, fmt='gmsh')` y
  `lg.viewer.show()` → `http://127.0.0.1:8767/`; al abrirlo, el navegador del usuario da error.
- **No se conocía:** el plan y el diario no lo recogían. La prueba del 11/12 (Mariño A p4) fue
  con una malla HOPR `.h5`, no con gmsh.
- **Comprobado en nibbler (rama `fix/legolas_viewer_adp`):**
  - el servidor del 8767 contesta 200 a `/`, `/api/info`, las 11 `/api/surface` (las periódicas,
    7,2 MB cada una) y `/api/section` en los tres ejes, todo en menos de 0,05 s;
  - la página, abierta en QtWebEngine con WebGL (Xvnc `:77`), carga sin errores de consola y
    dibuja la malla entera (260 928 triángulos, por debajo del tope de 1 M).

  El lector gmsh y el visor funcionan con esta malla: el fallo está entre el navegador y el
  puerto.
- **Hallazgo lateral:** `show()` se ejecutó dos veces en el mismo kernel. La primera vez
  levantó el 8766 (pid 1230384) y la segunda el 8767 (pid 1287926), sin parar la primera.
  `Viewer.show()` no detiene `self.handle` antes de lanzar otro servidor, así que cada
  repetición deja un proceso vivo (30 min) y cambia de puerto. Si el navegador o el reenvío de
  VS Code siguen en el puerto anterior, el usuario ve otro servidor o ninguno.
- **Ruido en el log:** cada servidor escribe un `RuntimeWarning` de `runpy`, porque
  `legolas/__init__.py` ya importa `viewer` antes de que `-m` lo ejecute. No afecta.
- **Causa (confirmada por el usuario):** VS Code no reenvió el puerto. Lanzado desde el notebook,
  el 8767 no apareció en la pestaña *Puertos*, y hubo que añadirlo a mano (*Add Port*). El
  docstring de `Viewer` y la guía decían que desde un notebook suele reenviarse solo.
- **Hecho:**
  - `Viewer.show()` para antes el servidor que lanzó ese mismo `Viewer`, así que el nuevo
    reutiliza su puerto y un reenvío ya hecho sigue valiendo;
  - el lanzador entra por `-c '... import main; main()'` en vez de `-m`, sin el aviso de `runpy`;
  - test `test_show_again_replaces_the_previous_server`, que falla sin el arreglo;
  - guía «Visor» (paso 3 y nota) y «Problemas frecuentes» de LEGOLAS, en ES y EN, y el docstring
    de `Viewer`.

### ADP-02 — La FSP conserva la ley de pared (16/12/2026, resuelto en `fix/horses3d_fsp_wall_function`)

- **Caso:** `~/Documentos/COMAC/ADP_fan_NASA`, plantilla `sources/adp.control`, con tres claves
  de nivel superior:
  - `wall function = standard`;
  - `wall function boundaries = "[nacelle,hub,splitter]"`;
  - `wall function use average = .false.`.
- **Qué pasa:** `fsp_control` (`FotR/characters/rings/horses3d.py:654`) pone `Inflow` en todas
  las zonas, pero deja esas claves en `fsp_p<p>.control`. No están en `_FSP_DROP_PREFIXES`
  (`:53`), y como no van dentro de un `#define`, `drop_defines` tampoco las quita.
- **Por qué importa:** HORSES3D aplica la ley de pared **por zona, sea cual sea su `type`**
  (comprobado en `~/repos/horses3d-gpu_swirl-xs` @ d6148319):
  - `libs/physics/common/bcs/WallFunctionConnectivity.f90:91-108` marca `useWallFunction` en
    las zonas de la lista;
  - `NavierStokesSolver/SpatialDiscretization.f90:1866` sustituye el flujo viscoso en sus caras
    sin mirar la BC.

  En la FSP, las caras de `nacelle`, `hub` y `splitter` llevan `Inflow` y además el modelo de
  pared. La corriente libre deja de ser solución exacta, y la prueba falla (o queda
  enmascarada) por algo que no es la malla.
- **Rodeo de hoy:** `coupled_fsp` en `ADP_fan_NASA/sources/adp_casos.py` borra las líneas
  `wall function*` de `fsp_p<p>.control` después de `generate_folders`. La primera FSP (job
  58084 en Flexo) se generó con una plantilla sin esas claves.
- **Propuesta:**
  - añadir `'wall function'` a `_FSP_DROP_PREFIXES`;
  - revisar si hay otras claves de nivel superior que actúen sobre zonas por nombre y deban
    salir también;
  - test: una plantilla con las tres claves da un `fsp_p2.control` sin ninguna y un
    `file_control_p2.control` con las tres.

- **Otras claves de nivel superior revisadas** (HORSES3D @ d6148319):
  - la familia `wall function` se activa solo con que exista la clave `wall function`
    (`WallFunctionDefinitions.f90:77`). `wall roughness` y `wall plane displacement` se leen
    después de esa comprobación, así que sin ella no hacen nada;
  - `use trip` (`TimeIntegrator.f90:608`) activa un forzado volumétrico sobre `trip zone`
    (`TripForceClass.f90:104`), que también rompe la corriente uniforme;
  - `acoustic analogy` activa FWH sobre las zonas de `acoustic solid surface`. Solo produce
    salida, como `boundaries to save`;
  - `mass flow balance` y los bloques periódicos van dentro de `#define`: son de ADP-03.
- **Hecho:**
  - `_FSP_DROP_PREFIXES` gana `'wall function'` y `'acoustic '`;
  - `use trip` entra en `_FSP_OFF_KEYS` (se escribe `.false.` si la plantilla lo tiene);
  - test `test_fsp_control_drops_wall_function_trip_and_acoustics`: el control del caso conserva
    las claves y la FSP no; falla sin el arreglo;
  - guía en ES y EN: la sección «Prueba FSP» de `gandalf/rings/horses3d` y una entrada de
    GANDALF en «Problemas frecuentes»;
  - el rodeo `coupled_fsp` de `adp_casos.py` ya no hace falta para esto: basta con volver a
    llamar a `generate_folders`.

### ADP-03 — FSP que conserve la periodicidad y las BCs acopladas (16/12/2026, resuelto en `fix/horses`)

- **Qué falta:** la FSP descarta todos los `#define` (`drop_defines=True`) y escribe un único
  bloque `Inflow` para todas las zonas (`horses3d.py:699`).
  - Con periodicidad rotacional (PR #145), las caras periódicas quedan como `Inflow`. Esa
    periodicidad son las claves `periodic enabled`, `rotation axis` y `rotation center` de
    nivel superior, más `type = Periodic` y `coupled boundary` en cada lado.
  - Así, la FSP no prueba el emparejamiento, que es lo más delicado de una malla de sector. El
    solver empareja las caras por las esquinas en (x, r) y saca el ángulo de los centroides;
    si falla, quedan caras sin pareja o el ángulo sale mal.
  - Las claves periódicas de nivel superior ya pasan a la FSP, porque no están en
    `_FSP_DROP_PREFIXES`; lo que se pierde son los bloques.
- **Por qué se puede:**
  - la corriente libre axial uniforme (AOA 0, eje de rotación paralelo a U∞) no cambia al girar
    alrededor del eje, así que con `Periodic` sigue siendo la solución exacta;
  - lo mismo pasa con las BCs que imponen el estado libre: `TotalInflow` con p₀∞ y T₀∞, y
    `Outflow` con p∞.
- **Caso ADP:** además del par periódico (`periodic_1`/`periodic_2`), el núcleo lleva las BCs
  de Xinsheng (rama `xs/mass-flow-BC` del repo del grupo):
  - `core_sink`: `Outflow` con `pressure` y `mass flow statistics = .true.`;
  - `core_source`: `TotalInflow` con `mass flow statistics = .true.`;
  - el bloque `#define mass flow balance`.

  Con `mass flow statistics = .true.` en una frontera, HORSES3D exige un monitor de superficie
  `mass-flow` activo sobre ella (`libs/monitors/MassFlowMonitorManager.f90:176`, `Fatal`).
  Conservar el bloque de frontera obliga, por tanto, a conservar esos monitores, que la FSP de
  hoy quita.
- **Rodeo de hoy:** `coupled_fsp` en `adp_casos.py`, con
  `KEEP_IN_FSP = ('periodic_1', 'periodic_2', 'core_sink', 'core_source')`:
  - quita el bloque `Inflow` final y escribe otro `Inflow` solo para las zonas que no están en
    `KEEP_IN_FSP`;
  - copia de `file_control_p<p>` los `#define boundary` de esas zonas, el
    `#define mass flow balance` y los `#define surface monitor` cuyo `marker` está en
    `KEEP_IN_FSP`.
- **Propuesta:** parámetros nuevos en `generate_folders`, que pasan a `fsp_control`:
  - `fsp_keep_zones=None`: las zonas de la lista conservan su `#define boundary` de la
    plantilla. Si una es `Periodic`, su `coupled boundary` tiene que estar también en la lista:
    error si falta;
  - se conservan los monitores de superficie cuyo `marker` esté en `fsp_keep_zones` (como
    mínimo, los `mass-flow` de las fronteras con `mass flow statistics`);
  - **hay que renumerarlos de forma seguida (1…n):** HORSES3D cuenta los bloques
    `#define surface monitor` y lee los de número 1…n (`libs/monitors/Monitors.f90:376-379`). Con
    los números saltados, los que faltan salen vacíos («Marker not specified … disabled») y los
    últimos no se leen (visto en el job 60627 de Flexo, 16/12);
  - `fsp_keep_defines=()`: bloques que no son de frontera y se conservan por su cabecera, p.
    ej. `('mass flow balance',)`;
  - `fsp_report` no cambia: el criterio sigue siendo la desviación frente a la solución
    inicial.
- **Cuidado con el controlador de gasto:** en el ADP, las áreas de `core_sink` y `core_source`
  no son iguales, así que con flujo uniforme `equal-mass-flow` no se cumple. Si el controlador
  llegara a mover la presión, la corriente libre dejaría de ser solución. Hoy no actúa dentro
  de la FSP, porque `minimum settle steps` (85 000) es mayor que `fsp_steps` (200). Habría que
  avisar si `minimum settle steps ≤ fsp_steps`.
- **Tests:** una plantilla con el par `Periodic`, un bloque con `mass flow statistics` y su
  monitor:
  - la FSP conserva los tres, y el resto va a `Inflow`;
  - si falta la pareja de un `Periodic` en `fsp_keep_zones`, error.
- **Validación pendiente:** la FSP del ADP con `coupled_fsp`, en nibbler GPU con
  `horses3d-gpu_swirl-xs` (16/12). Si se conserva la corriente libre, el planteamiento sirve.
- **Hecho (16/12/2026, rama `feat/horses3d_fsp_keep_zones`, sin fusionar):**
  - `generate_folders(..., fsp_keep_zones=None, fsp_keep_defines=())`, que pasan a
    `fsp_control(..., keep_zones, keep_defines)`. Las zonas conservadas mantienen su
    `#define boundary` y sus monitores de superficie (por `marker`); el resto va a un único bloque
    `Inflow` (ninguno si no queda zona). Los bloques de `keep_defines` se conservan por cabecera.
  - `ValueError`, antes de escribir nada: una `Periodic` sin su `coupled boundary` en la lista;
    un bloque `a__b` que mezcla zonas conservadas y no conservadas; una zona que no es de la malla;
    un bloque de `keep_defines` que no está en el control. Aviso si `minimum settle steps ≤
    fsp_steps`.
  - Las listas quedan en `cases_metadata.json` (`fsp_keep_zones`, `fsp_keep_defines`).
  - Helpers `_define_blocks` y `_block_values` en el ring.
  - 7 tests nuevos en `test_rings_horses3d.py` (53 en total).
  - Guía ES/EN: «Conservar condiciones en la FSP» en `gandalf/rings/horses3d`.
  - **Con el caso real:** con `KEEP_IN_FSP` y `fsp_keep_defines=['mass flow balance']`, el ring
    genera un `fsp_p2.control` y un `fsp_p3.control` idénticos línea a línea (sin contar líneas en
    blanco) a los de `coupled_fsp`. El job 14000 prueba, por tanto, exactamente lo que genera FotR.
- **Monitores renumerados (16/12/2026, `fix/horses`):** la FSP numera 1…n los monitores que
  conserva. Además, todo control (del caso o FSP) con monitores numerados con huecos es un
  `ValueError` antes de escribir nada (`_check_zones`). En el ADP, la FSP queda con
  `mflow_core_sink`, `mflow_core_source`, `p_core_sink` y `p_core_source` como 1–4, y el control
  del caso, con los monitores 1–7, pasa la comprobación. Tests: el monitor conservado era el 2 y
  sale como 1; una plantilla con 1 y 3 da error. Guía: frase en «Conservar condiciones en la FSP»
  y entrada en «Problemas frecuentes».
- **Validación:** el usuario lanzó la FSP con el par periódico y las BCs acopladas (job 60780 de
  Flexo) y salió una desviación de 2,85·10⁻⁸ (con el rodeo de ADP-04): **FSP superada**. El
  planteamiento sirve. `adp_casos.py` ya puede llamar a `generate_folders` con
  `fsp_keep_zones=KEEP_IN_FSP` y `fsp_keep_defines=['mass flow balance']` en lugar de
  `coupled_fsp`.

### ADP-04 — `read_solution` rechaza los `.hsol` con estadística de gasto (16/12/2026, resuelto en `fix/horses`)

- **Caso:** FSP del ADP con la rama `xs/mass-flow-BC` (job 60780 de Flexo), con
  `mass flow statistics = .true.` en dos fronteras.
- **Qué pasa:** el `.hsol` final ocupa 35 368 045 bytes, frente a los 34 318 008 del inicial.
  - Lleva la solución completa, cerrada con el marcador 99, y detrás los registros de la
    estadística ADF de cada frontera (nombre de la frontera, historia…), con otro 99 al final.
    El código está en `MassFlowMonitorManager.f90`: «embedded boundary statistics», hacia
    `:965` y `:1011-1033`. El bloque `mass flow balance` también guarda ahí su registro
    (`MassFlowBalanceController.f90:765-790`).
  - `is_finished` y `read_header(...).complete` dan `True`, pero `read_solution` lanza
    `ValueError: no record layout matches the file size`. Por eso `_fsp_deviation` devuelve
    `None` y `fsp_report` deja el caso en `running`, sin desviación.
  - Pasará igual con **todas** las soluciones de producción de este caso (FRODO, LEGOLAS).
- **Rodeo de hoy:** `_fsp_deviation` sobre una copia recortada al tamaño de la solución. Dio
  2,85·10⁻⁸: FSP superada.
- **Propuesta:** que `read_solution` lea los registros de la solución según la cabecera y
  acepte datos de más detrás del primer 99, ignorándolos o, mejor, exponiéndolos como «registros
  incrustados» para leer la estadística de gasto más adelante. Test: un `.hsol` sintético con
  bytes de más detrás del marcador.
- **Formato (comprobado en HORSES3D @ d6148319 y en el fichero real):** `SaveMassFlowState`
  (`TimeIntegrator.f90:108-133`) reabre la solución ya cerrada y escribe:
  - un int32 con el número de fronteras;
  - por frontera, el int64 `next` (posición 1-based del registro siguiente), el nombre en 132
    caracteres y la estadística ADF;
  - el registro `MASSFLOW-CONTROL` del controlador;
  - un pie con el int64 `start` (posición 1-based del primer byte de la extensión) y un int32 99.

  En la FSP del ADP, `start − 1` = 34 318 008 bytes, el tamaño exacto del `.hsol` inicial. Los
  registros son `core_sink` y `core_source` (524 900 bytes cada uno) y `MASSFLOW-CONTROL` (221).
- **Hecho:**
  - `read_header` detecta el pie y lo comprueba: 99 final, 99 de la solución justo antes de
    `start` y número de fronteras ≥ 1. Lo deja en `HorsesHeader.extension` (`(inicio, fin)`, 0-based);
  - `HorsesHeader.data_size` es el tamaño sin la extensión, y `scan` y `read_stats` lo usan en
    vez de `size`;
  - `read_extension(path)` lista los registros (`name`, `kind`, `offset`, `size`) sin descifrarlos;
  - 3 tests: uno sintético con órdenes uniformes y otro con órdenes variables (`_walk`), más el
    fichero real del ADP (se salta si no está). Los tres fallan sin el arreglo; pasan los 162
    tests de HORSES3D y de las soluciones de LEGOLAS;
  - con el caso real, sin recortar nada, `fsp_report(2)` da `done` con desviación 2,85·10⁻⁸ y
    `preserved=True`, el mismo valor del rodeo;
  - guía: párrafo «Soluciones con estadística de gasto» en `legolas/soluciones` y fila en
    «Problemas frecuentes» (ES/EN).
- **Queda:** descifrar el contenido de los registros (historia de gasto, estado ADF, presiones
  del controlador) cuando haga falta. El formato de cada registro está en `FlowSave`
  (`MassFlowMonitorManager.f90:930-965`) y en `BalanceSave`
  (`MassFlowBalanceController.f90:740-790`).

### ADP-05 — El visor no puede seguir un caso en marcha (16/12/2026, resuelto en `fix/horses`)

- **Caso:** producción p2 del ADP corriendo en la GPU 1 de nibbler (job 14031). En
  `sources/legolas.ipynb`, punto 7:
  - `LEGOLAS.from_control('file_control_p2.control')` y luego `lg.solution.series()` daban
    `RuntimeError: no solution loaded and no path given`.
- **Causa:**
  - la `solution file name` del control (`RESULTS/adp_g2p2.hsol`) solo existe al terminar el
    caso, así que `from_control` no cargaba nada y no avisaba;
  - `series()` sacaba el nombre de la serie de la solución cargada, y no había ninguna.

  El autoguardado `adp_g2p2_0000000000.hsol` sí existía.
- **Hecho:**
  - si la solución final no existe y no se pasa `solution=`, `from_control` carga el último
    autoguardado completo de esa serie (`<stem>_<iteración>.hsol` con el 99) y lo avisa con un
    `UserWarning`. Si no hay ninguno, avisa de que no carga nada;
  - `Solution.case_path` guarda la ruta del control, para que `series()` funcione aunque no haya
    nada cargado;
  - test `test_from_control_of_a_running_case_loads_the_latest_autosave`: sin autoguardados;
    luego dos completos y uno a medio escribir, y carga el de la iteración 1000. Falla sin el
    arreglo;
  - guía: fila de `from_control` en `legolas/soluciones` y entrada en «Problemas frecuentes»
    (ES/EN);
  - con el caso real: carga `adp_g2p2_0000000000.hsol` (t = 0), y el visor arranca con sus 9
    variables.
- **Nota del caso:** el control guarda por tiempo (`autosave mode = "time"`,
  `autosave interval = 1.0`). A las 18:37 iba por t ≈ 0,098 en la iteración 8199, así que el
  primer autoguardado después del inicial llegará hacia la iteración 84 000. Hasta entonces el
  visor solo puede enseñar t = 0. Para seguirlo más de cerca, el intervalo tiene que ser menor.

### ADP-06 — Monitor en directo para HORSES3D (16/12/2026, resuelto en `fix/horses`)

- **Petición:** CODA tiene `db.residuals.monitor_cases`, una página que sigue los casos mientras
  corren. HORSES3D no la tiene. Para la producción p2 del ADP (job 14031) solo se puede abrir
  `.residuals` a mano o pintar `plot_residuals_from_case`, que no se refresca.
- **Qué escribe un caso en marcha** (comprobado en `outputs/adp_M_0.20`):
  - `RESULTS/<stem>.residuals`: una fila por iteración (29 300 filas y 7 MB en 40 min);
  - `<stem>.<nombre>.surface` y `<stem>.<nombre>.probe`: `Iteration Time <variable>`;
  - `<stem>.<frontera>.massflow`: líneas `check` del test de estacionariedad (ADF, p, desviación
    relativa y motivo);
  - `<stem>.massflow-control`: arranque y cambios de presión del control de gasto;
  - autoguardados `<stem>_<iteración>.hsol`;
  - `LOG/out<job>.log` y `LOG/err<job>.log`. Se sabe a qué control corresponde cada uno por su
    línea `Job name` (o `Control file`), y acaba con `Solver exit code`.
- **Plan:**
  - sacar de `coda_monitor` el servidor genérico a `solver_tools/live_monitor.py`, sin cambiar la
    API de CODA;
  - `solver_tools/horses3d_live.py`: lectura incremental de esos ficheros, solo con la
    biblioteca estándar. Guarda como mucho unos miles de puntos por serie, diezmados, porque un
    caso largo pasa de 800 000 iteraciones. Calcula estado, s/iteración y tiempo restante hasta
    `final time` o `number of time steps`;
  - `solver_tools/horses3d_monitor.py` y su página;
  - `Horses3DResiduals.monitor_cases`, con la misma selección de casos que en CODA y `p`;
  - tests, guía (ES/EN) y prueba con el caso real.
- **Hecho:**
  - `live_monitor.py` tiene el servidor, el proceso aparte (`launch`) y la línea de órdenes.
    `coda_monitor.py` queda como subclase y sus 35 tests pasan sin cambios;
  - la selección de casos (`cases`/`subset`/`query`) pasó a `BaseResiduals._monitor_folders`.
    HORSES3D elige sobre `df_state` (columna `case`) y sus subsets;
  - `horses3d_live.py` define `Stream` (lectura incremental, diezmado a 4000 filas, NaN buscado
    en el texto de cada línea, reinicio si el fichero se reescribe) y `Horses3DRun` (estado,
    ritmo, tiempo restante, próximo autoguardado, test de gasto, log de Slurm). El log se elige
    por fecha de escritura, no por número de job, porque el ADP mezcla nibbler (14031) y Flexo
    (607xx);
  - `horses3d_monitor.py` y su página: grupos residuos, monitores, sondas y gasto; eje en
    iteración o tiempo; tabla. Puerto 8766, para poder tener a la vez el de CODA;
  - `Horses3DResiduals.monitor_cases(cases | subset | query, p='all', fsp=False, …)`;
  - 24 tests en `test_horses3d_monitor.py`, entre ellos uno con el caso real (se salta si no
    está);
  - con el caso real (job 14031, iteración 33 800): la primera lectura de sus 15 ficheros tardó
    0,5 s. Da 0,078 s/iteración y unas 17 h hasta `final time = 10`, y el próximo autoguardado
    en t = 1, a una hora vista. La página, probada en QtWebEngine sin pantalla, no da errores
    de consola;
  - guía: sección `monitor_cases` en `frodo/horses3d/residuals` (ES/EN, con dos capturas) y la
    fila de residuals en la página de FRODO/HORSES3D.

## Diario

- **18/11/2026, 21:04.** El usuario escribió `sources/wind_turbine.control` (plantilla con
  BC FSP propias), generó `tsr_6.0` (sin `ActuatorDef`) y lanzó la FSP p2 (job 4265). El
  solver paró al leer el control: «Input file is missing entry for keyword: restart file
  name». El ring quitaba esa clave con `restart = .false.`, y HORSES3D la exige siempre
  (`Setup.f90`, guía §4.3).
- **19/11/2026.** Arreglado en el ring:
  - `restart file name` siempre presente (sin restart apunta a la propia solución, como en
    `my_ESPHERE_1`);
  - antes de escribir nada se comprueban las claves obligatorias de HORSES3D (`mesh file
    name`, `restart`, `restart file name`, `solution file name`, `number of time steps`,
    `output interval`, `convergence tolerance`; en NS además `mach number` y `reynolds
    number`);
  - `overwrite=True` reescribe controles, malla, `extra_dirs`, `SETUP` y `run.sh` pero
    **nunca** borra `RESULTS/` ni `LOG/` (regla de no borrar resultados);
  - `submit_cases` en una sesión nueva recupera la campaña antes de nombrar soluciones.

  Controles de `tsr_6.0` regenerados con `overwrite=True` (los logs del job 4265 se
  conservan) y FSP p2 relanzada: job 4270.
- **19/11/2026, job 4270.** Pasó el control y paró al leer la malla: «Missing boundary
  condition type for boundary rotor_cylinder» (`ZoneClass.f90:344`). HORSES3D crea una zona
  por cada nombre de `BCNames` y exige un `type` para todas, también las interiores (que se
  quedan sin caras: cualquier tipo vale). Los nombres se pasan a minúsculas, así que
  `sideA`/`sidea` da igual. Arreglado: la FSP declara todas las zonas; antes de escribir, el
  ring exige un `#define boundary` para cada zona de la malla y avisa de monitores o
  `boundaries to save` sobre zonas inexistentes (la plantilla de la turbina tiene monitores
  sobre `nacelle__edge`, que esta malla no tiene).
- **19/11/2026, job 4271.** FSP p2 completa: 200 pasos, 12 s de solver (0,057 s por millón
  de GdL e iteración), salida 0. **Malla válida:** la solución se mueve como mucho 4,9e-9
  (ρu) y 7,5e-8 (ρE; 3,6e-11 relativo) respecto al estado inicial; mediana por nodo 3e-12.
  Peor elemento 36418, en (6,24; 1,11; 0,61), dentro del cilindro de refinado aguas abajo.
  Los residuos, en cambio, valen hasta 1,6e-4 desde la iteración 0 con la solución aún
  uniforme: redondeo de flujos de energía grandes (M = 0,029) sumado sobre 10⁶ GdL. Por eso
  `fsp_report` ya no juzga por residuos sino por la desviación de la solución final frente a
  la de la iteración 0 (tolerancia por defecto 1e-6 relativo) y da el peor elemento.
- **19/11/2026, zonas interiores.** Duda del usuario: en un caso real, las superficies
  interiores (`rotor_cylinder`, `disk_side`) deberían ser «interior», y HORSES3D no tiene esa
  opción. No hace falta: el log del job 4271 da `Number of faces: 0` para las dos zonas, y las
  4682 caras de frontera son exactamente las exteriores (2·478 + 2·729 + 2·1134).
  `Zone_AssignFaces` (`ZoneClass.f90`) salta las caras con elemento a los dos lados, así que
  el `type` de esas zonas es un requisito del lector y no se aplica nunca. Decidido: la
  plantilla solo declara fronteras reales; si faltan zonas interiores (`BCType` 100), el ring
  añade a cada control `#define boundary … type = FreeSlipWall` y lo imprime en la salida
  (`print`, para que se vea en el notebook aunque se repita la celda). Si falta una frontera
  real, error.
- **19/11/2026, documentación.** Segundo ejemplo del ring en el visor de GANDALF:
  `examples/gandalf/horses3d_sphere_re_mach.py` (esfera de `my_ESPHERE_1`, 2×2 casos de Mach y
  Reynolds escritos por caso en el control, p = 2 → 3 con `p_values[3]`; probado en el
  scratchpad). Nueva sección de la guía «Qué se puede cambiar del .control desde GANDALF»:
  claves del ring (malla, p, solución: no), escalera de restart (sí, con `p_values`), resto
  fuera de `#define` (sí), bloques `#define` (no, se copian), orden de aplicación y cómo se
  escribe cada tipo de valor Python. Las claves del ring en `p_values` pasan a ser error,
  igual que en `control_values` (antes se ignoraban sin avisar).
- **20/11/2026, repositorio del solver explícito.** Para el disco actuador hace falta la rama
  `arr/actuator_disk` (PR #121 de horses3d-gpu), clonada y compilada aparte en
  `~/repos/horses3d-gpu-ad` (los repos de siempre son de solo lectura). `run.sh` y
  `build_setup.sh` aceptan `HORSES3D_REPO=<clon>`, y `submit_cases(p, repo, …)` lo exige: lo
  pasa siempre a `run.sh`, ignora el que haya en el entorno y, antes de planificar, comprueba
  que exista `Solver/bin/horses3d.<solver>` y que el repo esté en una rama. `branch` pasa a
  ser opcional (por defecto, la rama del repo; si se da, tiene que coincidir). El `SETUP` se
  compila con el mismo `HORSES3D_REPO` y `run.sh` lo comprueba. Para compilar el solver en
  nibbler: `utils_H3d/build_solver.sh <clon>` (lleva `-gpu=cuda12.6`, sin la cual nvfortran
  falla donde no ve una GPU).
- **20/11/2026, Flexo.** El `git` de Flexo no acepta `git -C`: los scripts usan `repo_git` y el
  ring llama a `git symbolic-ref HEAD` con `cwd`. Un `Marker` de monitor de superficie nombra una
  sola zona: HORSES3D no lo divide por `__` y, si no existe, se cae (job 52370, SIGSEGV en
  `VectorSurfaceIntegral`). Por eso el ring lo trata como error, y un nombre desconocido en
  `boundaries to save` como aviso.
- **22/11/2026, órdenes encadenados.** `submit_cases` acepta `p` como lista ascendente
  (`[2, 3, 4, 5]`). En cada caso, cada orden se envía con `DEPENDENCY=afterok:<job anterior>`.
  `run.sh` lo pasa a `sbatch` con `--kill-on-invalid-dep=yes` y no exige el fichero de reinicio
  que escribirá ese trabajo. Un orden ya empezado no deja dependencia; uno fallido corta la
  cadena del caso. El resultado gana las columnas `p` y `depends_on`. Primer uso: la turbina con
  disco actuador (`~/Documentos/COMAC/wind_turbine_ansa_AD`), p2 → p5 con 4 GPU en nibbler.
- **22/11/2026, recursos por orden.** `ngpu` y `ncpus` aceptan `{p: n}`. Se midió en n001 (H200
  NVL): ninguna GPU pasa del 30 % de uso, porque el caso es pequeño (38718 elementos) y el disco
  actuador copia a la CPU, en cada paso, el elemento de cada uno de sus 2304 puntos (unos 33–45 ms
  por paso). Con 1 GPU, p2 tarda 0.112 s/paso y p5 0.340; con 4 GPU, 0.065 y 0.134. Para la turbina
  se eligió `{2: 1, 3: 1, 4: 1, 5: 2}` (unas 37 h y 49 GPU·h). El notebook
  `examples/gandalf/horses3d.ipynb` prepara y lanza ese caso.
- **24/11/2026, `horses2plt` desde FRODO** (decisiones del usuario: FotR + script de
  `utils_H3d/POST`; salida en `POST/tec/`, `RESULTS/` intacto; por defecto finales,
  estadísticas y autoguardados; unidades SI).
  - `FotR/solver_tools/horses2plt.py` (solo biblioteca estándar): elige los ficheros completos
    del stem (`select_files`), la malla del mismo orden (`mesh_for`: `MESH/<stem>_<iter>.hmesh`),
    enlaza en `POST/tec/p<p>/` (`stage`, rutas relativas: el modo control lee 132 caracteres) y
    escribe el control (`control_text`): FE, Gauss → `Homogeneous` con orden p (sin huecos entre
    elementos), `has gradients` en estadísticas si el caso guarda gradientes.
  - `Horses3DSets` (registrado: HORSES3D ya tiene sets) con `to_tecplot(binary, script, p, kinds,
    cases, variables, stats_variables, dimensionless, iterations, run='sbatch'|'local', node,
    cpus, mem_gb, overwrite, dry_run=True)`. El simulacro no escribe nada; un `sbatch` por caso
    (log en `LOG/horses2plt_<job>.log`); lo convertido se salta; estados `planned`, `skipped`,
    `incomplete`, `no-mesh`, `submitted`, `converted`, `failed`.
  - `utils_H3d/POST/horses2plt_batch.slurm`: módulos por clúster (`H2P_CLUSTER`,
    `SLURM_CLUSTER_NAME` o `slurm.conf`), `xargs -P`, comprueba que el `.tec` existe.
  - Reader: `stats` (`<stem>.stats[.<iter>].hsol`) y `tec` (`POST/tec/*/`) por solución.
  - **Validado en n008 (`run='local'`) con A p2**: final + 2 estadísticas en 22 s; coordenadas
    iguales a las de FotR interpoladas de Gauss a equiespaciado (4e-11, redondeo del `.tec`),
    ρ = ρ_ref·ρ*, ρu = ρ_ref·V_ref·(ρu)* (SI); `umean` = media de las sondas en el eje (x/D = 1,
    3, 5: diferencias ≤ 0,007 m/s). `Vfrms` daba `NaN` (estela estacionaria: √ de redondeo
    negativo) → fuera de las variables por defecto de estadísticas.
  - En n008 no hay `sbatch` (solo `squeue`): el envío se hace desde el maestro de flexo o
    desde nibbler. Superficies (`.surf.hsol`) fuera: el binario no las lee.
  - Guía de HORSES3D §8.1–8.2 (binario = `ab3b02326`, no `7624e34ed`), clave `output variables`
    corregida en `POST/horses2plt-surface.control`. 492 tests (11 nuevos).
- **25/11/2026, correcciones de la auditoría** (rama `fix/legolas_horses`; detalle en
  «Respuesta» al final):
  - Cadena de órdenes: solo un orden **terminado** (`.hsol` final con el 99) deja pasar al
    siguiente sin dependencia. Uno empezado y sin terminar (corriendo, reencolado o muerto)
    corta la cadena del caso con «p<n> has not finished: chain stopped»: antes, el siguiente
    salía sin `DEPENDENCY` y arrancaba contra un reinicio que aún no existía.
  - `to_tecplot`: un `.tec` se reutiliza solo si es más nuevo que el `.hsol` **y** el control
    escrito a su lado es idéntico al que se escribiría ahora (variables, unidades,
    gradientes). Antes bastaba la fecha y cambiar `variables` sin `overwrite` no hacía nada.
  - `horses2plt_batch.slurm` pasa a `FotR/solver_tools/` (copia exacta del de `utils_H3d/POST`,
    que no es un repositorio git); `script` es opcional y por defecto ese. El test de la
    ejecución local ya no se salta fuera de nibbler.
  - Regla de `g` y de «terminado» en un solo sitio (`solver_tools/horses3d.py`).
  - 565 tests (ring 45, reader 43, `.hsol` 27, `horses2plt` 12).
- **25/11/2026, ejemplos renovados.** `examples/horses3d/horses3d_campana.ipynb` (esfera
  Mach × Re: carpetas, FSP, cadena p2 → p3, seguimiento), `horses3d_resultados.ipynb` (Mariño A
  con FRODO: estados, residuos, C_P del disco, campos en numpy, Tecplot) y el script
  `marino2024_casos.py` (las dos campañas de Mariño: sin opciones solo informa; `--generate`,
  `--submit A|B`). Sustituyen a `examples/gandalf/horses3d*.{py,ipynb}`,
  `examples/horses3d/marino2024_tecplot.py` y `examples/esphere_3D_HORSES3D/basic_load.ipynb`.

## Auditoría (25/11/2026)

> Revisión del plan contra código, tests, documentación generada e historial Git. Se han
> documentado las propuestas para que Claude las valore; **no se ha corregido ningún fallo**
> ni se han tocado otros ficheros. Método: `graphify query/explain/path` antes de leer código;
> lectura puntual de las líneas localizadas; recogida de tests con
> `/home/migueljaraiz/anaconda3/envs/envkan_nvidia/bin/python -m pytest FotR/tests/
> --collect-only -q -p no:cacheprovider` (551 tests recogidos).
> Línea base verificada: `HEAD=81da02a`, rama `develop`, árbol limpio.

### Resumen

| ID | Prioridad | Tipo | Hallazgo |
|---|---|---|---|
| HS-01 | Media | Documentación | La firma de `submit_cases` y el criterio de `fsp_report` del plan están desactualizados. |
| HS-02 | Media | Documentación | El plan dice que los `#define` no se tocan y que la FSP no tiene restart; el código hace ambas cosas. |
| HS-03 | Media | Cobertura | La regla `g` duplicada no se comprueba de ida y vuelta en los casos límite. |
| HS-04 | Media | Decisión/code | La cadena de `submit_cases` pierde la dependencia si el p anterior solo tiene `.hsol`/`.residuals`. |
| HS-05 | Media | Documentación | `Ngeo` no es solo respaldo: desajuste con el nombre es error en modo estricto. |
| HS-06 | Media | Bug latente | `to_tecplot` decide “ya convertido” solo por `mtime`. |
| HS-07 | Alta | Trazabilidad | `horses2plt_batch.slurm` se declara hecho pero no está versionado. |
| HS-08 | Media | Reproducibilidad | Ejemplos/tests usan rutas externas absolutas. |
| HS-09 | Media | Documentación | `HORSES3D` tiene `sets`, pero README/HANDOFF/examples dicen lo contrario. |
| HS-10 | Baja | Documentación | Cifras de tests y el estado de la física del caso real quedaron obsoletos. |

### HS-01 — Firma de `submit_cases` y criterio de FSP

- **Evidencia:** el plan describe `submit_cases(p, repo, arch='GPU', node='n001', ngpu=1,
  cpus_per_gpu=16, branch=None, fsp=False, dry_run=True)` en `doc/PLAN_HORSES3D.md:66-69`,
  pero la firma real en `FotR/characters/rings/horses3d.py:817-831` añade `ncpus`, `solver`,
  `cases`, admite `p` como lista y recursos `{p: n}`. El propio diario ya documenta esos
  cambios en `doc/PLAN_HORSES3D.md:188-199`.
- **FSP:** el plan dice en `:72` que `fsp_report` lee `RESULTS/FSP/*.residuals` y decide con
  ellos; `FotR/characters/rings/horses3d.py:1030-1099` decide por la desviación entre la
  solución inicial y la final (`:1102-1119`) y usa los residuos solo como información. El
  diario en `:153-154` ya recoge la decisión correcta.
- **Propuesta:** actualizar la sección 1 del plan con la firma real y el contrato real de
  `fsp_report`, o marcar explícitamente esa sección como especificación histórica.

### HS-02 — `#define` y restart en la FSP

- **Evidencia:** `doc/PLAN_HORSES3D.md:35` afirma “los `#define` no se tocan”, pero
  `FotR/characters/rings/horses3d.py:112-124` permite modificarlos con
  `'<block header>: <key>'`, `:651-653` añade bloques `#define boundary` para zonas
  interiores y `:700` elimina todos los bloques en `fsp_control`. La guía en
  `doc/PLAN_HORSES3D.md:168-172` ya describe el comportamiento real.
- **Restart:** `doc/PLAN_HORSES3D.md:60-64` resume la FSP como “sin restart”, pero
  `FotR/characters/rings/horses3d.py:691-699` escribe `restart=False` **y**
  `restart file name`; el diario en `:123-128` explica que HORSES3D exige esa clave.
- **Propuesta:** corregir esas dos frases del plan; distinguir “sin reinicio activo” de
  “sin clave de reinicio”.

### HS-03 — Regla `g` duplicada sin prueba de ida y vuelta

- **Evidencia:** la regex está duplicada en `FotR/characters/rings/horses3d.py:40` y
  `FotR/characters/readers/horses3d.py:188`. El plan afirma en `:38` que un test de ida y
  vuelta la garantiza, pero `FotR/tests/test_rings_horses3d.py:341-356` solo usa el nombre
  canónico `wt_cgns_g2_mesh.h5`; los casos `_v2g2`/tokens múltiples se prueban solo en el
  lector (`FotR/tests/test_horses3d.py:336-345`).
- **Propuesta:** añadir un test parametrizado que pase por ring y reader los mismos nombres
  límite, o extraer la regex a un único helper compartido.

### HS-04 — Cadena de órdenes sin dependencia tras un orden “ya empezado”

- **Evidencia:** `FotR/characters/rings/horses3d.py:946-971,975-988` pone `prev_job=None`
  cuando existe `.hsol` o `.residuals`; el docstring `:846-849` y el test
  `FotR/tests/test_rings_horses3d.py:476-491` codifican ese comportamiento. El plan también
  lo describe en `:189-191`, así que **no es una contradicción documental**.
- **Riesgo:** un `.hsol` presente no garantiza que el reinicio del orden anterior esté
  completo y válido; el siguiente `p` se envía sin `DEPENDENCY` y puede fallar o leer un
  fichero a medio escribir.
- **Propuesta:** decidir si “ya empezado” debe significar solo “finished” para encadenar, o
  si se mantiene el salto pero se valida el reinicio antes de lanzar el siguiente orden.
  Documentar la decisión en el plan.

### HS-05 — `Ngeo` como respaldo, no solo como dato informativo

- **Evidencia:** el plan en `:76-84` presenta el atributo `Ngeo` como respaldo y no incluye
  el desajuste nombre/`Ngeo` entre los errores. El reader
  `FotR/characters/readers/horses3d.py:647-662` lanza `ValueError` en modo estricto (que es
  el default, `:196`); `doc/HANDOFF.md:404-405` sí lo refleja.
- **Propuesta:** añadir ese caso a la lista de errores del plan y citar el test
  `FotR/tests/test_horses3d.py:358-364`.

### HS-06 — Reutilización silenciosa de `.tec` por `mtime`

- **Evidencia:** `FotR/solver_tools/horses2plt.py:246-251` devuelve `True` si el `.tec` existe
  y es más reciente que el `.hsol`; `FotR/characters/sets/horses3d.py:234-236` marca entonces
  `skipped/already converted`. La decisión de salto no consulta `variables`,
  `stats_variables`, `dimensionless`, gradientes ni la versión del control generado en
  `:248-251`.
- **Impacto:** cambiar las opciones sin `overwrite=True` puede dejar un `.tec` con el
  contenido anterior, sin aviso.
- **Propuesta:** guardar una huella de las opciones en el control/nombre del `.tec`, o
  incluir esas opciones en la decisión de `is_converted`.

### HS-07 — Script de conversión no versionado

- **Evidencia:** `doc/PLAN_HORSES3D.md:201-216` da por hecho
  `utils_H3d/POST/horses2plt_batch.slurm`. `git ls-files` no contiene ese fichero, y
  `FotR/characters/sets/horses3d.py:183-186` lanza `FileNotFoundError` si `script` no existe.
  El test real `FotR/tests/test_horses2plt.py:30` depende de una ruta externa
  `/home/m.jaraiz/Documentos/utils_H3d/POST/...`.
- **Impacto:** el flujo documentado no es reproducible desde un checkout limpio y el
  contrato `OK/ERROR <path>` usado en `:300-315` no se puede verificar en el repo.
- **Propuesta:** versionar el script (o un equivalente mínimo) o cambiar el plan para dejar
  explícito que `script` es una dependencia externa con contrato documentado.

### HS-08 — Rutas externas y entorno

- **Evidencia:** `examples/horses3d/marino2024_tecplot.py:5-7`, `FotR/tests/test_horses2plt.py:30`
  y `doc/HANDOFF.md:12` usan `/home/m.jaraiz/...`, que no existe en este workspace. El entorno
  real con `h5py`, `meshio`, `pyvista`, `vtk` y `pytest` es
  `/home/migueljaraiz/anaconda3/envs/envkan_nvidia/bin/python`.
- **Propuesta:** sustituir rutas absolutas por variables de entorno o rutas relativas, y
  actualizar el comando de tests del handoff.

### HS-09 — `HORSES3D` sí tiene `sets`

- **Evidencia:** `FotR/characters/sets/__init__.py:33` registra
  `'HORSES3D': '.horses3d:Horses3DSets'`. Sin embargo `README.md:80`,
  `examples/README.md:15`, `doc/HANDOFF.md:98` y `:112` dicen lo contrario. Este plan
  `:208-212` y `doc/frodo_sam/docs.json` ya reflejan la realidad.
- **Propuesta:** alinear README, examples y HANDOFF con el registry; no requiere cambiar código.

### HS-10 — Cifras y estado narrativo

- **Evidencia:** `doc/PLAN_HORSES3D.md:224` dice 492 tests; la recogida actual da 551
  (de ellos, 35 en `test_rings_horses3d.py`, 43 en `test_horses3d.py`, 27 en
  `test_horses3d_hsol.py` y 11 en `test_horses2plt.py`). `doc/HANDOFF.md:9` dice 542 passed.
  Además `:116` dice que falta decidir la física del caso real, mientras el diario `:188-199`
  ya registra disco actuador, recursos y lanzamiento p2→p5.
- **Propuesta:** unificar la cifra tras ejecutar la suite con `-rs` en el entorno correcto y
  precisar que lo pendiente es el modelo de rotor/IBM/condiciones iniciales, no la decisión
  de usar actuador.

### Revisado sin incidencias confirmadas

- Escalera `p` ascendente y `p >= g` en generación (`FotR/characters/rings/horses3d.py:425-436`).
- Criterio FSP por desviación de la solución, con residuos informativos
  (`FotR/characters/rings/horses3d.py:1030-1119`).
- Detección `pending`/`started`/`finished` por solución
  (`FotR/characters/readers/horses3d.py:1664-1697`). Un caso sin soluciones queda
  `pending`, no `finished` (`:1442-1448`): se descarta el falso positivo contrario.
- Nombres `<tag>_g<g>p<p>` y puente `cases_metadata.json` coherentes con el plan.

## Respuesta a la auditoría (25/11/2026)

> Valoración de Claude, comprobada contra el código en `fix/legolas_horses @ 4e39841`, y lo
> que se hizo en esa misma rama. La auditoría se hizo en otra máquina
> (`/home/migueljaraiz/...`), lo que explica HS-08.

| ID | veredicto | qué se hizo |
|---|---|---|
| HS-01 | correcto | §1 con la firma real de `submit_cases` (órdenes encadenados, recursos por orden, `solver`, `cases`) y el contrato real de `fsp_report` (desviación de la solución; residuos solo informativos) |
| HS-02 | correcto | Decisiones: los `#define` se copian salvo tres excepciones (claves de bloque, zonas interiores añadidas, FSP). FSP: «sin reinicio activo», con `restart file name` |
| HS-03 | correcto | Regla de `g` en un solo sitio (`solver_tools/horses3d.py`: `MESH_G_RE`, `mesh_name_orders`), usada por ring y reader. Tests: ida y vuelta ring → reader con 4 nombres límite, y 3 nombres que el ring rechaza |
| HS-04 | **riesgo real** | Ver diario del 25/11: solo un orden terminado deja pasar al siguiente sin dependencia; uno empezado sin terminar corta la cadena. «Terminado» es `is_finished` (el 99 final), la misma regla del reader. Tests: el caso terminado y tres formas de «empezado» (`.residuals`, final sin 99, autoguardado) |
| HS-05 | correcto | Añadido a la lista de errores de §2, con el test que lo cubre |
| HS-06 | **bug latente real** | La huella es el control: el `.tec` se reutiliza solo si el `<stem>.horses2plt` de al lado es idéntico al que se escribiría. No hace falta guardar nada nuevo: ese control ya se escribía. Tests: `is_converted` con control, y `to_tecplot` con otras `variables` o `dimensionless` vuelve a planificar |
| HS-07 | correcto | El script existía solo en `~/Documentos/utils_H3d/POST` (no es un repo git). Ahora es `FotR/solver_tools/horses2plt_batch.slurm` (copia exacta), en `package_data`, y `script` es opcional. El test de la ejecución local corre siempre |
| HS-08 | en parte | Los tests con datos reales ya se saltan si faltan los ficheros: se quedan así (en nibbler corren todos). La única dependencia real era el script de HS-07, ya resuelta. Las rutas de los ejemplos son los casos reales del usuario y están a la vista al principio de cada uno |
| HS-09 | correcto | README (tabla de formatos), `examples/README.md` y HANDOFF (§3, §4): HORSES3D tiene `sets` con `to_tecplot` |
| HS-10 | correcto | Cifras al día (565; ring 45, reader 43, `.hsol` 27, `horses2plt` 12) y estado de la turbina: lo pendiente es rotor, IBM y condiciones iniciales |
