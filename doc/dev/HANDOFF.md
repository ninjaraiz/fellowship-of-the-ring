# HANDOFF — Fellowship of the Ring

> Lee esto primero. Para el detalle (arquitectura, contratos de datos, bugs
> localizados, cobertura de tests) → [`doc/dev/ANALISIS.md`](ANALISIS.md).
> Para usar una clase, `doc/index.html` (§7). No releas el repo entero.

## 1. Estado — `develop` @ `81da02a` (24/11/2026); trabajo en `fix/legolas_horses`

Suite: **565 passed** (25/11/2026, nibbler, `envkan_nvidia`, sin saltos: aquí están los datos
reales; en otra máquina los tests con rutas de `~/Documentos` se saltan). Por fichero:
LEGOLAS 179 (`io` 35, `viewer` 26, `census` 19, `quality` 24, `resolution` 19, `convert` 26,
`locate` 7, `solution` 23); HORSES3D: ring 45, reader 43, `.hsol` 27, `horses2plt` 12.

```bash
/home/m.jaraiz/miniconda/envs/envkan_nvidia/bin/python -m pytest FotR/tests/ -q
```

Todo está commiteado en `develop` (la rama `legolas` apunta al mismo commit):

* LEGOLAS ([`PLAN_LEGOLAS.md`](PLAN_LEGOLAS.md)): L0–L6 `2208226`, `0fe65c6`, `dd9e591`,
  `d9e61c4`, `ceaeaa4`; L8 (soluciones) `3df459d`; deslizador `00a1748`; estadísticas y
  `sample` `df663d9`. L7 cerrado sin puente con FRODO (lo sustituye `from_control`).
* HORSES3D ([`PLAN_HORSES3D.md`](PLAN_HORSES3D.md), §13): lector con estados y
  `Horses3DSets`/`horses2plt` `07f1760`; ring de GANDALF `d3a4f18`.
* graphify (§12) y retoques: `81da02a`.

**Rama `fix/legolas_horses`** (25/11/2026): auditoría de OpenCode (`4e39841`, capítulos
«Auditoría» de los dos planes) y sus correcciones, con la valoración de cada punto en las
secciones «Respuesta (25/11/2026)» de los planes. No se fusiona en `develop` hasta que el
usuario lo confirme.

Aviso sobre los tests: los ficheros usan **stubs mutuamente incompatibles** y el
aislamiento depende del orden de importación. El motivo original (no arrastrar
pyvista/torch/pyLOM) ya no existe desde §8, pero los stubs siguen ahí y siguen
siendo frágiles.

## 2. Decisiones vigentes que no están en el código

* `FlCc` = solo `design_vars` del usuario, nunca params del solver
  (`readers/coda.py`, `readers/horses3d.py`).
* HORSES3D: `p` único exigido en `extract_outputs`, `.hsol` header+lazy
  (`HorsesLazyField`, cuyo `load()` lanza `NotImplementedError` hasta M2, §9).
  `MESH/*.h5` es la geometría por defecto; se permite leer el `.hmesh` y los autosaves
  `*_<iter>.hsol`. bmesh/pmesh/cgns, nunca.
* HORSES3D, desde el 18/11/2026 (§13): la malla lleva `g<n>` en el nombre (= `Ngeo`); la
  solución de orden p es `RESULTS/<tag>_g<g>p<p>.hsol`; un caso sin ejecutar es
  `pending`, no un error; los controles se escriben **por claves** y sin comentarios.
* `GANDALF.Backpack` NO se delega: solo existe `BaseRing.Backpack`
  (`gandalf.py`, `_NON_DELEGATED`). Y `BaseRing` no se re-exporta en
  `FotR/__init__.py`, así que la ruta buena es
  `from FotR.characters.rings import BaseRing`.
* En CODA_SINGLE, `mesh` puede ser design var (factor numérico); la identidad de malla
  vive en `sim_metadata[*]['mesh_info']` y `df_state['mesh_file']`, nunca en la clave
  `mesh`, que colisionaría.
* `data_dict['CADGroup_X']` en CODA_SINGLE guarda geometría y `Vars` como **listas por
  caso** (los `npts` difieren).
* **LEGOLAS vaciado el 18/11/2026** y, desde el 20/11/2026, **dedicado a mallas**:
  lectura (HOPR `.h5`, CGNS/HDF5, Gmsh `.msh`, `.hmesh`) a una malla neutra en numpy, visor
  web propio (servidor + three.js, como `coda_monitor`) y censo, calidad, resolución LES y
  conversión, cada uno en una **clase anidada** (`LEGOLAS.Viewer`, `LEGOLAS.Census`…).
  L6 (24/11): `lg.convert` (`fix_order` arregla el `.msh` g4 de ANSA para PyHOPE, `to_vtu`,
  `to_vtm`, `write_msh`) y `lg.locate` (`points`, `horses3d_ad`, réplica de la búsqueda del
  disco actuador). L8 (24/11): `LEGOLAS.from_control(control)` y `lg.solution` (un `.hsol`
  evaluado en los nodos de la malla, validado contra el `.hmesh` del solver a 1e-14); el visor
  pinta la solución por nodo y tiene deslizador de autoguardados.
  Plan e hitos L0–L7 en [`PLAN_LEGOLAS.md`](PLAN_LEGOLAS.md). L1 hecho: lectores y
  `LEGOLAS.Census`. L2 hecho: `LEGOLAS.Viewer` (`lg.viewer.show()`), three.js **dentro del
  paquete**, sin internet. L3 hecho: `census.check_bcs(control=, ini=)`, `watertight`,
  `duplicates`, `compare`, `check`. L4 hecho: `lg.quality` (jacobianos, oblicuidad,
  no ortogonalidad…) y coloreado por métrica en el visor. L5 hecho: `lg.resolution` (Δ de DG,
  primera celda y primer nodo en pared, y⁺ estimado) y `lg.viewer.show(fields=…)` para
  cualquier campo por celda. Orden canónico: hex tensorial (i más rápido) **también el lineal**; el
  `.msh` v2.2 con parser propio (ANSA lo escribe big-endian y meshio no lo lee).
* Sin tocar a propósito: columnas 2-D
  `['x','y']` vs `['x','z']` en `PYLOMSets`, orden de args `(subset,cases_idx)` vs
  `(cases_idx,subset)` entre readers.
* `xgboost_preliminar.py` es un módulo huérfano: nadie lo importa, hereda de
  `XGBClassifier` en la propia definición de clase y declara una clase llamada
  `GANDALF` que no tiene nada que ver con la de verdad.

* `restart_stalled_cases` **reproduce el reinicio manual y no corrige** los dos bugs de
  reinicio de `run_sst_v5.py` (el stage reiniciado arranca desde corriente libre; §10).
  Decidido el 21/10/2026 para que los casos de rans5 sean coherentes entre sí.

Heredada del handoff anterior, **no verificable desde aquí**: `run_sst_v4.py` (fuera
del repo), solo se tocó `alt = ALT_PLACEHOLDER`. No tocar nada más de ese fichero.

## 3. Mapa

| pieza | dónde | qué es |
|---|---|---|
| `FRODO` | `FotR/characters/frodo.py` | coordinador: monta el cuarteto desde los registries, delega por `__getattr__`, y `merge_datasets` |
| `SAM` | `FotR/characters/sam.py` | namespace estático: `Gardener`, `HDF5reader`, `Backpack`, `Weapons`, `DifferentialOperators`, `DictVisualizer` |
| readers | `characters/readers/` | CODA · CODA_SINGLE · NUMPY · NUMPYFILE · PYLOM · HORSES3D |
| sets | `characters/sets/` | CODA (lo usa también NUMPY) · CODA_SINGLE · NUMPYFILE · PYLOM · HORSES3D (`to_tecplot`) |
| stats | `characters/stats/` | CODA (lo usa también NUMPY) · CODA_SINGLE |
| residuals | `characters/residuals/` | CODA (lo reusa CODA_SINGLE) · HORSES3D |
| generadores | `characters/rings/` + `gandalf.py` | DoE, SLURM, `cases_metadata.json` |
| mallas | `characters/legolas/` ([`PLAN_LEGOLAS.md`](PLAN_LEGOLAS.md)) | `LEGOLAS`: lectores HOPR/CGNS/Gmsh/hmesh → malla neutra numpy, `Census`, `Viewer` (web, three.js empaquetado) |
| imports perezosos | `FotR/_lazy.py` | `lazy_module`, `LazyRegistry` (§8) |
| monitor en directo | `solver_tools/coda_log.py`, `coda_monitor.py` | logs de CODA y servidor web, solo biblioteca estándar (§11) |
| documentación | `doc/index.html` ← `doc/build_docs.py` · `doc/contenido/` · `doc/marca/` | sitio único ES/EN (§7); fuentes JSON en `doc/frodo_sam/`, `doc/gandalf/`, `doc/legolas/` |

## 4. Trampas conocidas

* `db.<lo-que-sea>` puede venir de `sets`, `reader`, `residuals` o `stats`, en ese orden,
  y **la misma llamada tiene firma distinta según el formato** → ANÁLISIS §1 y §7.
  Ejemplo real: `extract_inputs` es `id_groups=(3,)` en CODA y `id_groups='1'` en NUMPY.
* `db.stats` es `None` en HORSES3D (sus `sets` solo tienen `to_tecplot`); `db.residuals`
  es `None` en NUMPY, PYLOM y NUMPYFILE → matriz completa en ANÁLISIS §2.
* Hay **dos espacios de índices de caso** (global sobre `df_cases` vs local sobre el
  `FlCc` ya extraído) y los subsets solo viven en el global → ANÁLISIS §3.4.
* **SAM no tiene ni un test.** De FRODO solo se testea `merge_datasets`.
  `stats/coda.py` está a cero → ANÁLISIS §6.
* `EarendilsLight` **reescrito el 17/10/2026** y ya con tests (20). Antes lanzaba
  `TypeError: expected str instance, Syntax found` en toda consulta que encontrase un
  docstring. Ahora hace dos cosas y solo dos: resolver la cadena de delegación sobre un
  objeto vivo (`db.some_light('extract_inputs')` → qué reader te tocó y su firma real) y
  buscar un nombre en el paquete con `ast`, sin importar nada. Render en texto plano:
  `rich` fuera, y con él ~49 ms de cada arranque de FRODO.
* `SAM.Backpack` y `BaseRing.Backpack` **no son la misma cosa** y no comparten un solo
  método: la primera lleva ficheros y mallas, la segunda atmósfera, viscosidad y Slurm.
* `BaseRing.Backpack.normalize_airfoil` **muta el array de entrada** si es `float64`
  (`np.asarray` solo copia al cambiar dtype); con enteros no. El docstring ya lo avisa;
  el arreglo sería `np.array` en vez de `np.asarray`, pero cambia comportamiento y está
  sin hacer.
* Dos examples están rotos: `basic.ipynb` llama `add_to_data_dict(key_location=...)`
  (es `array_name`) y hay notebooks de `examples/gandalf/` que llaman
  `GANDALF.Backpack.*` → ANÁLISIS §5.5.
* **CODA_SINGLE está completo**: los 14 bugs auditados están arreglados, B12 incluido
  (§8). Catálogo en [`BUGS_CODA_SINGLE.md`](BUGS_CODA_SINGLE.md); diseño de
  sets en [`DISENO_SETS_CODA_SINGLE.md`](DISENO_SETS_CODA_SINGLE.md).
  Lo que **no** se tocó: la misma conectividad errónea sigue en la ruta de CODA.
* Los dos [ALTO] de ANÁLISIS §4: el de `find_files(file_end=...)` **ya no está** (no
  queda ningún `file_end=` en `readers/coda.py`); el de `CODAReader.extract_inputs`
  **sigue**: un caso que falla avisa «This case was skipped», pero entra en el dataset
  con `FlCc` e `idx_sort` a cero (`readers/coda.py`, `except` del bucle por caso).
* **Slurm y clústeres.** Los casos de TIFON corren en **flexo**, cuyo `ClusterName` es
  **`linux`** (así lo usa `restart_TIFON.py`). El defecto `cluster='flexo'` de
  `restart_stalled_cases` no casa con ese nombre: con `dry_run=False` lanza
  `RuntimeError` salvo que se pase `cluster='linux'`. Las sesiones de Claude suelen
  correr en **nibbler** (`ClusterName = nibbler`), donde `squeue` contesta con otra
  cola, y desde nibbler **no hay ssh a flexo** (comprobado el 27/10/2026). El NFS sí
  es compartido: los ficheros de los casos se ven desde los dos.

## 5. Siguiente paso previsto

* **Monitor en directo (§11): probado por el usuario en su navegador (11/12/2026), bien.**
  Es la forma de ver los casos de CODA: `plot_state_calculation` se retiró ese día. Lo que
  falta probar es el directo (refresco, ritmo vivo, `running`/`quiet`) con una campaña en
  marcha.
* **Turbina** (§13): FSP p2 superada; el disco actuador, los recursos por orden y la
  escalera p2→p5 ya están (diario de `PLAN_HORSES3D.md`, 22/11). Lo que falta lo decide el
  usuario: modelo de rotor definitivo, IBM y condiciones iniciales.
* **HORSES3D M2** (§9) sigue pendiente: `HorsesLazyField.load()` aún lanza
  `NotImplementedError`. Después, monitor en directo para HORSES3D y M3–M5.
* **LEGOLAS** ([`PLAN_LEGOLAS.md`](PLAN_LEGOLAS.md)): L0–L6, L8, deslizador y estadísticas en
  `develop`; visor probado por el usuario en su navegador el 11/12/2026 (Mariño A p4, con
  solución y autoguardados): bien. Pendiente: dibujar al orden de la
  solución cuando p > Ngeo, gradientes, superficies, p-adaptación.
* **La conectividad de CODA** sigue con el defecto que se arregló en la ruta
  CODA_SINGLE. El arreglo está disponible en `SAM.Backpack.cell_connectivity_in_order`.
* **Declarar pyLOM** en `requirements.txt`/`setup.py` si se quiere que el formato
  PYLOM funcione de serie. B12 ya no es un fallo silencioso, pero la dependencia sigue
  sin declararse.
* **Los stubs de los tests** ya no hacen falta por coste de import. Simplificarlos
  quitaría la fragilidad de orden, pero no es urgente.

## 6. Arranque mínimo

```bash
git log --oneline -8 && git status --short
/home/m.jaraiz/miniconda/envs/envkan_nvidia/bin/python -m pytest FotR/tests/ -q
uv run -q --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python -I doc/build_docs.py --comprobar     # la documentación, al día
```

## 7. Documentación

Un único HTML autocontenido, `doc/index.html` (ES/EN, se abre con `file://`), generado por
`doc/build_docs.py` (14/12/2026; sustituye a los tres visores de `doc/frodo_sam/`,
`doc/gandalf/` y `doc/legolas/`, retirados). Plan, estado y decisiones en
[`PLAN_DOCS.md`](PLAN_DOCS.md); diseño en [`DESIGN.md`](../DESIGN.md); marca en
`doc/marca/` (`build_marca.py`, `tokens.css`, `fotr.mplstyle`).

| fuente | qué aporta |
|---|---|
| `doc/contenido/{es,en}/*.md` + `indice.toml` | la narrativa y el índice de páginas |
| `doc/<carpeta>/docs.json` | la referencia del API (derivada de los docstrings) |
| `doc/frodo_sam/notebooks.json` + `img/` | los notebooks de FRODO y SAM (las figuras se enlazan, no se incrustan) |
| `doc/gandalf/examples.json`, `doc/legolas/examples.json` | los ejemplos de GANDALF y LEGOLAS |

`--comprobar` sale con 1 si `index.html` está desactualizado; un enlace interno roto (página,
`#pagina:ancla` o fichero) para la generación con código 2. `guides.json` e `i18n.json`, la
narrativa de los visores retirados, se borraron el 14/12/2026.

Reglas de mantenimiento:

* `docs.json` es **100 % derivado**: nunca se edita a mano. Se regenera con
  `python3 doc/<carpeta>/generate_docs.py`. Lee los registries por AST y entiende la
  forma `LazyRegistry(__name__, {...})`; si cambias la forma de un registry, hay que
  tocar ese parser (ya pasó una vez y dejó las tablas vacías).
* La narrativa va a mano en `doc/contenido/es/` y `doc/contenido/en/`: **los dos idiomas**,
  con los mismos apartados.
* `examples.json`: ejemplos tomados de `examples/`, no inventados. En FRODO/SAM solo se
  muestran donde no hay notebook (hoy, NUMPYFILE).
* **Notebooks de FRODO/SAM** (`notebooks.json`, 27/11/2026): cada pieza de cada formato y
  cada área de SAM tiene un notebook (método → explicación → esquema `flow` → celda →
  salida real), que sustituye a los ejemplos y deja la referencia del API debajo. **Nunca
  se edita a mano**: la fuente son los `.py` de `doc/frodo_sam/notebooks_src/` (KEY,
  INTRO, DATASETS, CELLS; tipos `method`, `md`, `note`, `flow`, `code`) y se reconstruye
  uno a uno con
  `python -W ignore doc/frodo_sam/notebooks_src/build_nb.py doc/frodo_sam/notebooks_src/<f>.py .`
  (env `envkan_nvidia`; añade `PYTHONPATH=~/repos/pyLowOrder` para `coda_sets`,
  `numpy_sets`, `pylom_*`). Ejecuta las celdas contra los datos reales de
  `~/Documentos/DATASETS` y `~/Documentos/COMAC`, guarda la salida y las figuras
  (`img/<Formato>_<pieza>/`, `img/<Área>/`) y deja un fragmento en `notebooks_src/out/`;
  `merge_nb.py` junta los fragmentos. Todo lo que escriben las celdas va a
  `tempfile.mkdtemp()`; lo que lanza trabajos, solo en seco. El texto es Markdown en
  línea (`build_docs.py` lo pasa por markdown-it). Varias celdas enseñan a
  propósito fallos reales de la librería (try/except); si se arregla uno, hay que
  reconstruir su notebook y reescribir el texto que lo explica.
* Los docstrings son la fuente de verdad del API y van **en inglés**; el tono del
  repositorio vive solo en la narrativa. El generador entiende numpydoc y estilo
  Google (`Args:`), que es el que usan los rings.
* No hay node ni deno, pero **sí se puede ejecutar JS**: QtWebEngine de PySide6 en
  modo headless carga la página, devuelve los errores de consola y hace capturas (ver
  la nota de §11). La comprobación en tu navegador sigue siendo tuya.
* **WebGL** (el visor de LEGOLAS) no funciona con `offscreen`: hace falta una pantalla
  virtual. Receta en [`PLAN_LEGOLAS.md`](PLAN_LEGOLAS.md), L2 (Xvnc de TurboVNC en `:77`,
  `QT_QPA_PLATFORM=xcb`, ANGLE/SwiftShader).

## 8. Imports perezosos (10/10/2026)

Medido antes: `import FotR` **3362 ms**. Después: **3 ms**, y `from FotR import FRODO`
292 ms. Un flujo CODA completo no llega a cargar torch, seaborn, scikit-learn ni plotly.

Tres mecanismos, todos en `FotR/_lazy.py`:

1. **`lazy_module('torch')`** — sustituto que importa en el primer acceso a un atributo.
   Se asigna a nivel de módulo y **los cuerpos de las funciones no cambian**.
2. **`LazyRegistry`** — los cuatro registries y el de rings mapean
   `formato → '.modulo:Clase'` e importan en el primer `.get()`. Abrir CODA ya no carga
   los demás readers.
3. **`__getattr__` de `FotR/__init__.py`** (PEP 562) — cada personaje se carga al
   nombrarlo.

**Reglas al añadir código pesado:**

* `from libreria import Nombre` **no se puede diferir** con el proxy (el nombre se liga
  al importar): va dentro de la función que lo usa.
* Un módulo con anotaciones que mencionen una librería diferida necesita
  `from __future__ import annotations`.
* PEP 562 **no vale** para nombres globales dentro de funciones, solo para atributos del
  objeto módulo. Da `NameError`. Por eso el mecanismo 1 es un objeto y no un hook.

**Imports pesados que quedan a propósito:** `rich` en `EarendilsLight` (4 ms), `pyLOM`
en `readers/pylom.py` (ahí pyLOM *es* el formato, y el registry perezoso ya evita
cargarlo salvo que pidas PYLOM), y `xgboost_preliminar.py` (huérfano, §2).

**B12 arreglado de paso:** `sets/coda.py` importa pyLOM de forma perezosa, así que sin
pyLOM instalado CODA y NUMPY **conservan** su clase Sets y solo fallan los métodos de
exportación. Antes perdían Sets entero en silencio.

**Cambio de comportamiento menor:** iterar un registry lista los formatos *declarados*,
no solo los importables; tras un `.get()` fallido el formato se descuelga de la
iteración. Hay `.available()` si hace falta la verdad completa a costa de importar.

## 9. Lector HORSES3D `.hsol` (10/10/2026)

Encargo: leer las soluciones de HORSES3D para **visualizarlas, validarlas y sacar
conclusiones en equipo**. La exportación a tensor (`create_jset`) queda para después.
Formato verificado contra `HexMesh_SaveSolution`/`SolutionFile.f90` del solver.

**M1 hecho y commiteado (`6316468`) — `FotR/solver_tools/horses3d.py`**, solo numpy (sirve en el `pvpython` de
MN5; un test comprueba que importarlo no carga torch, pandas, h5py…):

* `read_header` (cabecera de 204 B, `complete` = marcador 99 al final), `scan` (offsets
  de cada elemento; N uniforme por tamaño o recorrido si hay p-adaptación),
  `read_solution(path, elements=None)` (`Q` y, según el tipo, `U_x/U_y/U_z`, `sensor`,
  `mu_total/mu_sgs` de LES deducidos del tamaño), `read_mesh` (`.hmesh`), `to_nodes`,
  `primitive_variables` (NS e iNS, adimensional o SI) y `find_solutions`.
* Por elemento devuelve `[k, j, i, var]` sin copiar; `to_nodes` aplana a
  `(n_nodos, n_var)` con el nodo local `i + (Nx+1) j + (Nx+1)(Ny+1) k`. Índices de
  elemento desde 0 (`globID - 1`).
* **Validado:** 24 tests (ficheros sintéticos escritos con `struct` como el solver, más
  la esfera y el fan reales si están); idéntico a `horses2plt` nodo a nodo en la esfera
  (coordenadas y `Q`, error relativo 5·10⁻¹⁰ = redondeo del `.tec`); el fan
  (704 736 elementos, 775 MB) se lee entero en 1.4 s.
* No lee aún los ficheros de superficie (tipos 5–7) ni los de estadísticas (4).

**Siguiente, M2** (toca `sam.py` y `readers/horses3d.py`; mejor tras commitear el
bloque 1): `HorsesLazyField.load()` sobre este núcleo, `Coord_p[str(p)]` en el CADGroup
junto a `Vars[str(p)]` (los campos viven en Σ(N+1)³ nodos de solución, no en los de
`NodeCoords`), opción `geometry='h5'|'hmesh'`, `list_snapshots` y actualizar el test que
exige el `NotImplementedError`. Después: M3 escritores VTU/Tecplot, M4 planos
(`extract_plane.py` de `~/Documentos/utils_H3d/hsol_reference/`) y `Horses3DSets`, M5
derivadas, integrales y `Horses3DStats` (registrados con `LazyRegistry`). Datos de
prueba: la esfera (`~/Documentos/COMAC/my_ESPHERE_1`, pequeña, con gradientes) y
`~/Documentos/COMAC/fan_duct_AD_pressure` (grande).

## 10. Reinicio de casos estancados (21/10/2026, en `6126066`)

`db.residuals.restart_stalled_cases(cases, cpus, node, stage=None, cluster=…,
dry_run=True, submit=False)` automatiza el reinicio manual de un stage que llegó al
límite de iteraciones sin converger:

1. renombra `output_<stage>.h5` a `ci.h5` y borra el resto de `output_<stage>*`;
2. en el script pone `custom_ci = True` y `stages = ['stage<stage>']`;
3. en `run.sh` cambia el nodo y las CPUs;
4. con `submit=True`, hace el `sbatch`.

Valida cada caso antes de escribir nada y devuelve un DataFrame con lo que hizo (o
haría) por caso. Con `dry_run=False` exige estar en el clúster de los casos (ver §4:
en flexo es `cluster='linux'`). Ejemplo real: `examples/gandalf/restart_TIFON.py`.
El docstring explica por qué el stage reiniciado arranca desde corriente libre con
`run_sst_v5.py`.

## 11. Monitor en directo de casos CODA (27/10/2026, en `6126066`)

```python
mon = db.residuals.monitor_cases([219, 228, 243])     # case_idx o carpetas
mon = db.residuals.monitor_cases(query='mach > 0.78') # o subset=, o un DataFrame, o 'all'
mon.url; mon.stop()
```

Página web pequeña que sigue una lista de casos mientras corren: un caso cada vez
(flechas para cambiar, `t` para la tabla de todos), refresco cada 5 s. Cabecera con
estado, stage, iteración frente al límite, s/iteración, tiempo hasta el límite, job,
nodo y si arrancó de `<ci_name>.h5` (nombre leído de los `.py` del caso con
`coda_log.case_ci_file`, el mismo que usa `restart_stalled_cases`); un chip por criterio de parada frente a su umbral; y una
gráfica con los residuos relativos (con su umbral), un panel por coeficiente con el
tubo de Cauchy y la CFL.

**Piezas** (las dos primeras, solo biblioteca estándar; hay test de que no cargan
numpy ni pandas):

| pieza | qué hace |
|---|---|
| `solver_tools/coda_log.py` | `CodaLog`: lector incremental del `-out.txt` (solo lee lo nuevo, hasta la última línea completa). `CodaCase`: una carpeta de caso; sigue el log más nuevo (por job id), lee `run.sh` y `-err.txt`, calcula estado, ritmo y criterios |
| `solver_tools/coda_monitor.py` | `MonitorServer` (`http.server` en 127.0.0.1, hilo que relee cada `interval`, se para solo tras `idle_timeout` sin peticiones), `launch()` (proceso aparte, manifiesto y log en `~/.cache/FotR/coda_monitor/`) y CLI `python -m FotR.solver_tools.coda_monitor <carpetas>` |
| `solver_tools/coda_monitor.html` | la página; Plotly básico desde cdnjs, modo oscuro, pensada para ~500 px de ancho |
| `CODAResiduals.monitor_cases` | elige los casos desde FRODO (`case_idx`, carpeta, `subset`, `query`, DataFrame, `'all'`) y llama a `launch` |

**Hechos medidos** sobre rans5 corriendo en flexo y leído desde nibbler por el NFS:

* Durante la ejecución **solo crece el `-out.txt`**; los `output_<s>__monitors_*.dat`
  se exportan al acabar cada stage. Va línea a línea, sin buffer, a ~5 s por iteración
  con 40 CPUs. El log completo (3,5 MB) se lee en ~0,2 s; una actualización, en <1 ms.
* Trae por iteración la CFL, las tres reducciones de residuo y CD, CL y CMy (con 10
  decimales), y por stage los criterios de parada completos. CODA escribe además
  `Iteration N: Cauchy convergence achieved over 1000 samples.` en cada iteración
  en que se cumple Cauchy, y el `StopResidualStagnation` de `run_sst_v5.py` escribe
  `residual stagnation achieved ...`. El monitor muestra los dos.
* **Criterio de Cauchy, deducido de los logs** (el código de CODA no se puede leer, ver
  la nota de abajo): por variable, `max |x_i − x_actual|` sobre el valor actual y las
  N=1000 muestras anteriores del stage, menor que su umbral. Reproduce el mensaje de
  CODA en **las 2,1 millones de iteraciones de los 329 logs de rans5**, sin una sola
  discrepancia; `max − min` sobre la ventana falla en ~2 %. Contrastado también
  contra los `.dat`: iteraciones, reducciones (= absoluto / residuo inicial) y
  coeficientes coinciden (hay test con el caso real `aoa_0.0222_mach_1.0715`).
* **Estados:** `pending` (sin log), `queued` (el último log acabó y su
  `output_<s>.h5` ya es `ci.h5`: reinicio preparado, job aún sin log), `starting`,
  `running`, `quiet` (>15 min sin escribir), `finished`, `limit`, `diverged` (NaN),
  `cancelled` (`CANCELLED` en `-err.txt`) y `error` (acabó con `-err.txt` no vacío).
  Desde nibbler no hay Slurm de flexo, así que todo se deduce de los ficheros.
* El ritmo es «vivo» (iteraciones vistas llegar en los últimos 10 min) o, al abrir,
  la media desde la primera línea `date`, que incluye el arranque.

**Notas:**

* **No se lee nunca el código fuente de CODA** (`~/flowsimulator2024`): orden
  explícita del usuario. Lo de CODA se deduce de sus salidas y de los scripts de caso.
* El servidor escucha en 127.0.0.1 de nibbler: cualquier usuario de nibbler puede
  llegar a ese puerto. Solo sirve la página y los logs de los casos que se le dieron,
  que de todos modos son legibles por todos (`-rw-r--r--`).
* **Manual de uso** (11/12/2026): sección `monitor_cases` del notebook de residuals de CODA
  (`doc/frodo_sam/notebooks_src/coda_residuals.py`): lanzar, abrir por la pestaña PUERTOS, leer
  la página (capturas en `doc/frodo_sam/img/coda_monitor/`, hechas con QtWebEngine a 560 px de
  ancho, y la tabla a 900) y los estados. Los pasos completos para abrir páginas web, en la
  página `legolas/visor` de `doc/index.html`.
* **Sí hay forma de ejecutar JS aquí**: QtWebEngine de PySide6 (en `envkan_nvidia`) con
  `QT_QPA_PLATFORM=offscreen` y `QTWEBENGINE_CHROMIUM_FLAGS='--disable-gpu
  --no-sandbox'`. Carga una URL `http://`, devuelve los mensajes de consola
  (`javaScriptConsoleMessage`), ejecuta JS (`runJavaScript`) y hace capturas
  (`view.grab()`). Con `file://` no carga los scripts del CDN. Vale también para
  `doc/index.html`.

## 12. Grafo de graphify (10/11/2026; cifras del 25/11/2026)

Mapa del código para no releer ficheros: `graphify-out/graph.json` (2865 nodos, 6206
aristas, 142 comunidades) y `graphify-out/GRAPH_REPORT.md`. Solo código: `FotR/`
(tests incluidos) y los `.py` de `examples/`. Fuera: notebooks (graphify no lee
`.ipynb`), `doc/` salvo los `generate_docs.py`, HTML y logs (`.graphifyignore`).

* **Herramienta:** graphify 0.9.105, clonado en `~/repos/graphify`, instalado en el venv
  `~/.local/share/graphify-venv` (Python de miniconda) y enlazado en `~/.local/bin`.
  Skill global en `~/.claude/skills/graphify/` (registrada en `~/.claude/CLAUDE.md`).
* **Construir sin gastar tokens:** `GRAPHIFY_BACKEND=none graphify extract . --code-only`
  y `GRAPHIFY_BACKEND=none graphify cluster-only .` (unos 5 s). Sin `GRAPHIFY_BACKEND=none`
  puede usar `claude -p` para poner nombre a las comunidades. Tras cambios: `graphify
  update .`.
* **Consultas útiles:** `graphify explain "<símbolo>"` (vecinos exactos con fichero y
  línea, el más preciso), `graphify path A B`, `graphify query "<pregunta>"` (BFS,
  más ruidoso: ~4000 tokens en la prueba).
* **Se commitea** `graphify-out/` para trabajar desde otra máquina, salvo `cache/`,
  `graph.html` y `.graphify_python` (en `.gitignore`: locales o regenerables).
* **Integración:** `graphify claude install` (sección en `CLAUDE.md` y hooks
  `PreToolUse` en `.claude/settings.json`, modo normal) y `graphify hook install`
  (reconstrucción en cada commit y checkout). Tras un `git pull`, `graphify update .`.

## 13. Pipeline HORSES3D: ring de GANDALF + reader (18/11/2026, en `07f1760` y `d3a4f18`)

Plan y decisiones en [`PLAN_HORSES3D.md`](PLAN_HORSES3D.md).

* **Tecplot (24/11/2026):** `db.to_tecplot(binary, script=None, p, kinds, …)` (`Horses3DSets`,
  núcleo en `solver_tools/horses2plt.py`, ejecutor `solver_tools/horses2plt_batch.slurm`,
  versionado el 25/11; lo ya convertido solo se salta si el control es el mismo)
  convierte finales, estadísticas y autoguardados a `outputs/<caso>/POST/tec/p<p>/`. Validado
  con Mariño 2024 A p2. Detalles y trampas del binario en el diario del plan y en la guía de
  HORSES3D §8.1.

* **Ring `horses3d`** (`GANDALF(root, ring='horses3d')`, sin `eq_type` ni `num_stages`):
  `define_cases`/`compute_param` heredados; `generate_folders(control_template,
  mesh_path, tag, folder_fmt, p_levels, control_values, p_values, extra_dirs,
  data_to_update, setup_dir, run_script, fsp, fsp_steps)` escribe por caso `MESH/`
  (copia), `RESULTS/`, `LOG/`, `run.sh`, un `file_control_p<p>.control` por p (escalera
  de restart) y `fsp_p<p>.control`; `submit_cases(p, repo, arch, node, …, fsp, dry_run=True)` (`repo` obligatorio: `HORSES3D_REPO` de `run.sh`, 20/11; `p` puede ser una lista ascendente de órdenes encadenados con `afterok`, 22/11)
  llama a `./run.sh`; `fsp_report(p)` compara la solución de la prueba con la inicial; `load_campaign()`
  recupera la campaña de `cases_metadata.json` (lo hacen solos los dos anteriores).
* **FSP (Free-Stream Preservation):** `Inflow` en todas las fronteras de la malla (las
  `BCType` 100, interiores, fuera), sin actuador, IBM, monitores, superficies ni
  restart, `fsp_steps` pasos, salida en `RESULTS/FSP/`. Comprueba la malla, no la física.
  FRODO no lee esos controles.
* **Reader:** `g` del token `g<n>` del nombre (vale `_cgns_g2_` y `_v2g2_`) o del
  atributo `Ngeo`; nombre y `Ngeo` distintos → error. Cada solución tiene `status`
  (`pending`/`started`/`finished`, este por el terminador 99 del `.hsol`), `snapshots`
  y `actuator_files`; `df_state` añade `p_finished` y `state`. Ya no son error: `.hsol`
  ausente, restart desde otro p del mismo caso aún sin correr, `restart polorder >= p`
  (aviso). `extract_outputs` exige soluciones terminadas.
* **Comprobado con datos reales:** `my_ESPHERE_1` y `fan_duct_AD_pressure` se leen en modo
  estricto (re_400 pendiente; el fan pasa a `g = 2`). El ring, probado en el scratchpad
  con la malla g2 de la turbina y el control del tutorial como plantilla.
* **19/11/2026:** HORSES3D exige `restart file name` aunque `restart = .false.` (el primer
  intento de FSP murió por eso); el ring la escribe siempre y comprueba las claves
  obligatorias antes de escribir nada. `overwrite=True` ya no borra la carpeta: nunca toca
  `RESULTS/` ni `LOG/`. HORSES3D exige también un `type` para **cada zona con caras en
  la malla**, interiores incluidas (`BCType` 100: tienen caras en el fichero, aunque el solver
  luego no les asigna ninguna y su tipo no se aplica nunca); las zonas sin caras en el
  fichero, como `fluid` de la esfera, no lo necesitan: si la plantilla no las declara, el ring añade `type = FreeSlipWall` y lo
  imprime; la FSP las declara todas; falta una frontera real → error. `fsp_report` juzga
  por la desviación de la solución (los residuos a Mach bajo no bajan del redondeo). FSP
  de la turbina superada (job 4271). Diario del caso de la turbina en
  [`PLAN_HORSES3D.md`](PLAN_HORSES3D.md).
* **Qué se puede cambiar del `.control`** desde el ring: página `gandalf/rings/horses3d` de
  `doc/index.html` y ejemplo `examples/horses3d/horses3d_campana.ipynb` (Mach y Re por caso, p2 → p3).
* **Ejemplos (25/11/2026)**: `examples/horses3d/` (`horses3d_campana.ipynb`,
  `horses3d_resultados.ipynb`, script `marino2024_casos.py`) y `examples/legolas/`
  (`legolas_mallas.ipynb`, `legolas_soluciones_marino.ipynb`, script `revisar_caso.py`).
  Sustituyen a los sueltos de `examples/gandalf/horses3d*`, `examples/horses3d/`,
  `examples/legolas/` y `examples/esphere_3D_HORSES3D/`.
* **No hay módulo común ring/reader**: como en CODA, cada uno por su lado y
  `cases_metadata.json` de puente; la regla de `g` está duplicada y la cubre el test de
  ida y vuelta (`test_rings_horses3d.py`).

## 14. Fallos de la librería que destaparon los notebooks (27/11/2026)

Salieron al ejecutar de verdad cada método para `notebooks.json` (§ reglas del visor). Se van
arreglando uno a uno en `fix/handoff_bugs` (✅ = arreglado; su notebook ya está reescrito). Por
gravedad:

* ✅ **`CODAReader.extract_inputs`: `Conec` mal** — arreglado en `fix/handoff_bugs`: usa
  `cell_connectivity_in_order(celdas)` + `_reindex_connectivity` (subido de CODA_SINGLE a
  `CODAReader`), y `eltype` sigue el orden de `Coord`. `crop_bounding_box` ya funciona en
  superficies y conserva el `-1` de relleno. Tests en `test_coda_single.py`.
* ✅ **`CODASets.create_pylom_mesh` falla siempre** — arreglado: malla = `NodeCoord` + `Conec`
  (antes pasaba los centroides), sin eje de caso, órdenes identidad y tabla VTK→pyLOM completa
  (`_vtk_to_pylom_eltype`, también en `create_NN_pylom`). Probado en superficie y volumen
  (hexaedros + prismas) de `rans5`.
* ✅ **`CODASets.save_to_npy`** — arreglado: escribe el layout que documenta `NUMPYReader` (geometría
  tal cual, con `NodeCoord`/`Conec`/`pointOrder`; `idx_sort`/`idx_sort_nodes` con todos los stages y
  los casos recortados; `stage` admite lista o `'all'`). `NUMPYReader` expone `design_vars`
  (`dv_0`…) sin `cases_metadata.json` y sigue leyendo los `.npy` antiguos (`eltype` por caso →
  primera fila, `cellOrder` → identidad, `idx_sort` de un stage → repetido). Sobre una base NUMPY ya
  funcionan `save_to_npy`, `change_order_coord`, `crop_bounding_box` (también sin nodos),
  `save_to_h5`, `create_jset`, `create_pylom_mesh` y `create_NN_pylom`.
* ✅ **`CODAReader.extract_outputs` no seguía los casos de `extract_inputs`** (salió al probar lo
  anterior): por defecto leía todos los de `df_cases` e indexaba `idx_sort` por la posición en su
  propia lista (`IndexError`, o el ordenador de otro caso en silencio). Ahora `'all'` = los casos de
  `extract_inputs` y otra selección distinta da `ValueError`.
* ✅ **`SAM.Weapons.compute_3dgrad_greengauss` daba gradientes erróneos** — arreglado: normal de
  arista hacia fuera (`e × n`) y unitaria, multiplicada una sola vez por la longitud. Exacto para un
  campo lineal en el interior de una malla regular (`test_sam_greengauss.py`, también en un plano
  inclinado y con triángulos de orientación mezclada).
* ✅ **`id_groups` entero** (`extract_inputs`/`extract_outputs` de CODA y CODA_SINGLE) — arreglado:
  `CODAReader._normalise_id_groups` acepta un entero (también de numpy) como un grupo; el docstring
  ya no dice que una tupla de enteros fusiona (fusiona la tupla interna).
* ✅ Residuals — arreglado: `integrals_convergence_criteria` usa un solo stage (el último de cada caso
  o `stage=`), sin juntar monitores; `get_df_metrics(subset=…)` pasa el subset a
  `get_all_final_residuals`; `plot_all_final_residuals` tiene `exclude_residuals` con el mismo
  defecto que `update_converged_state` (ya no quita SA a mano), así que clasifican igual, y su
  `mode='absolute'` ya encuentra columnas; `plot_state_calculation` buscaba `<ci_name>.h5` según el
  script (retirado el 11/12/2026; la búsqueda vive en `coda_log.case_ci_file` y la usa el monitor,
  también para el estado `queued`). En la vista 1-D,
  `print_non_converged` también escribe el CSV (ver «Figuras»).
* ✅ `change_order_coord`: no reordenaba `Aux`, rechazaba permutaciones `ndarray`, copiaba todo
  `data_dict` y **no renumeraba los nodos de `Conec`** al permutar `NodeCoord` (salió al probar
  `create_pylom_mesh`). Arreglado; valida que las permutaciones lo sean.
* ✅ `save_to_h5` guarda la geometría que tenga cada grupo (más su `Aux`), salta entradas que no
  son grupos, escribe en un temporal y lo mueve (no deja ficheros a medias) y comprueba
  `overwrite=False` sobre el nombre final con `.h5`. `create_jset` acepta `Aux` 1-D (lo repite por
  caso). `plot_wall_integrals` en un formato sin carpetas de caso (NUMPY, PYLOM) da
  `NotImplementedError` claro en vez de un `KeyError` sobre la lista de casos.
* ✅ SAM Gardener: `create_final_tensor_scored` acepta numpy y `sol` entero/lista (conserva el eje
  de canal); `reduce_dataset_per_frequency` puntúa la columna de salida (`ninputs + c`) y su figura
  es de 10×8, `.png`, cerrada.
* ✅ SAM `HDF5reader`: comprueba el fichero antes de abrirlo, `labels` = todos los datasets (también
  los de la raíz), `load_to_numpy` devuelve texto como `str` y tiene `dtype=` (`None` conserva el
  tipo); `load_to_tensor` da `TypeError` claro con texto.
* ✅ SAM Backpack: `eval_formula` ve `pi` y `np.pi`; `read_cfd_times` admite cualquier zona horaria
  (con desfase para CET/CEST/UTC…, bien a través del cambio de hora); `FilenamePattern`: las
  plantillas con `{}` eligen solas el dialecto numérico, `format` rellena `{}` en orden o por
  nombre, `search` mira el nombre base como `match`, `from_files` no parte los decimales;
  `create_tensors_from_h5` lee lo que escribe `save_to_h5` (y el formato `Mesh/` antiguo);
  `read_horses_hsol_header` lee la cabecera real; `HorsesLazyField` del reader mide elementos ×
  (p+1)³ (antes, nodos de malla); `delim_whitespace` → `sep=r"\s+"` (también en `xfoil_tools`).
* ✅ SAM Weapons/DifferentialOperators: `jacobian`/`divergence` aceptan listas;
  `sort_closed_curve_by_kdtree` reinserta los puntos que la cadena dejó al final
  (`_reinsert_stragglers`; en rans5, longitud 1,376 → 0,69–0,71, salto máx. 0,33 → 0,012);
  `sort_points_by_hull_projection` proyecta vectorizado (`_project_on_polyline`; 8181 puntos en ~4 s);
  `finite_diff_derivative` usa la fórmula de tres puntos para espaciado irregular (1.ª derivada de
  segundo orden) y la segunda derivada de tres puntos (antes no convergía en nodos irregulares).
* Docstrings que no dicen la verdad: ✅ `sort_lexsort` (clave principal: la primera columna),
  ✅ `finite_diff_derivative` (ahora cierto), ✅ `CODASingleSets.compute_var` (documenta el aviso y el
  `None` por caso).
* ✅ `CODA_SINGLE` `mesh_map` con claves en otra forma (`f10.0` para `f10`): se unen a cada caso por
  el valor de sus variables (`_mesh_map_by_case`), ya no caen al escaneo.
* ✅ PYLOM: `to_pylom_dataset` conserva el `idim` del fichero de origen (antes 0, 1, … convertía la
  lista de casos en una malla y `mach` desaparecía al reabrir); `extract_inputs` sin `keys_aux`
  obligatorio; `extract_outputs` añade campos en vez de vaciar `outputs`; el docstring de
  `create_jset` explica que `sol` elige componentes dentro de cada campo.
* ✅ `CODAStats`: las tablas por caso llevan `df_case_idx` (número en `df_cases`; `case_idx` sigue
  siendo la posición) y el scatter lo usa de etiqueta; el `.npz` de `save_dir` ya no lleva el
  espacio de `db.name`.
* ✅ Figuras: `plot_integrals_from_case` rotula el eje x (`total_iter`) y mide 8×4,5;
  `plot_all_final_residuals` acepta `figsize`, rotula la barra de color de lado (ya no pisa el
  título), quita los paneles vacíos, escribe el stage sin `.0`, deja la leyenda fuera de los ejes y
  `print_non_converged` también escribe el CSV (con las variables de diseño) en la vista 1-D;
  `stage_difference_stats_variable` mide 8×4 por defecto y documenta que sin `plots` no dibuja.
* Aclaración (no es fallo): la columna `exist` de `df_cases`, que el reader copia a `df_state`, no
  dice si el caso existe: la escribe `generate_folders` del ring y vale `True` si la carpeta **ya
  existía** cuando iba a crearla (así `submit_cases` la salta). En `rans5` es `False` en los 280 casos
  porque el ring los creó todos.
* ✅ `GMM`: `format_to_save=None` no guarda la tabla y la carpeta se crea si falta; el análisis global
  solo escribe con `save_pictures`; ejes «(standardised)», componentes en enteros, `groupby` de un
  solo texto. `DictVisualizer.plot_graph`: nodos por ruta (ya no se funden), dibujo en árbol estable,
  `figsize`/`max_label`, devuelve la figura.
