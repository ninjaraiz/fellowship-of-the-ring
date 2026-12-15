<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="doc/marca/logo/imagotipo_oscuro.svg">
    <img src="doc/marca/logo/imagotipo.svg" alt="Fellowship of the Ring" width="560">
  </picture>
</h1>

<p align="center">
  <a href="https://ninjaraiz.github.io/fellowship-of-the-ring/"><b>Guía de usuario</b></a> ·
  <a href="https://ninjaraiz.github.io/fellowship-of-the-ring/#empezar">Empezar</a> ·
  <a href="https://ninjaraiz.github.io/fellowship-of-the-ring/#recorrido">Recorrido: rans5</a> ·
  <a href="https://ninjaraiz.github.io/fellowship-of-the-ring/?lang=en"><b>User guide (English)</b></a> ·
  <a href="https://ninjaraiz.github.io/fellowship-of-the-ring/marca/libro_de_marca.html">Libro de marca</a>
</p>

<p align="center">
  <a href="https://github.com/ninjaraiz/fellowship-of-the-ring/actions/workflows/docs.yml"><img src="https://github.com/ninjaraiz/fellowship-of-the-ring/actions/workflows/docs.yml/badge.svg" alt="docs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-1F5AA6" alt="Licencia MIT"></a>
</p>

**FotR** es una caja de herramientas en Python para aerodinámica computacional.
Prepara campañas de simulación (espacio de diseño, mallas, envío a Slurm), sigue
los casos mientras corren y lee los resultados de CODA, HORSES3D, NumPy y pyLOM
en una estructura común sobre la que calcular estadísticos, agrupar casos y
entrenar modelos de orden reducido. Cada módulo es un personaje: FRODO (datos),
SAM (cálculo), GANDALF (diseño y lanzamiento), ARAGORN (programas externos),
LEGOLAS (visualización), GIMLI (agrupamiento) y SMEAGOL (pyLOM).

> **In English.** FotR is a Python toolkit for CFD-driven aerodynamics. It sets up
> simulation campaigns (design-space sampling, meshes, Slurm submission), follows
> cases while they run, and reads CODA, HORSES3D, NumPy and pyLOM results into one
> structure for statistics, clustering and reduced-order models. This README and
> most code comments are in Spanish; the [user guide](https://ninjaraiz.github.io/fellowship-of-the-ring/?lang=en) is bilingual
> and opens in English from that link.

## Intro y los panas

Buenos días.

Si estás por aquí es que vienes a conocer una de las más grandes obras de la literatura, cine y cultura humana que ha existido jamás. Vienes a conocer a la Comunidad del Anillo, ese grupo de héroes y personajes cuya misión es devolver el Anillo Único a su lugar de creación para destruirlo, y así frustar la vuelta del Señor Oscuro, Sauron.

Sin más dilación, y currándome esto menos de lo que debería, vamos a introducir a los personajes principales:
- FRODO (Framework for Reusable Organized Data Output): Es el personaje principal de nuestro grupo y se dedica a manejar la base de datos (el anillo que nadie quiere pero te da toda la información) para que la moldeemos a nuestro gusto. Podemos calcular variables internas, elegir parámetros y organizar los datos.

- SAM (Simulations & Analytics Module): Como en los personajes originales, FRODO se lleva el mérito sin llevar la mochila de los juguetes que nos salvan la vida. SAM lleva ahora y siempre esa mochila donde tenemos las herramientas principales de cálculo y distribución. Cuando FRODO se ralle la cabeza con diccionarios más largos que una clase de Certi y operaciones dignas de un examen de Aerodinámica, habrá un rayo de esperanza, un abrazo consolador, un héroe sin capa que nos sostiene. Ese héroe es SAM.

- SMEAGOL (Snapshot Modal Extraction And Generation Of Low-order models): Jodido pero necesario de tragar, SMEAGOL (pyLOM en el fondo) es un personaje que nos muestra caminos que no nos gustan con formas y comportamientos que no nos dan buena espina, pero que en el fondo funcionan. ¿Tienes que llevarle contigo? Si. ¿Debes fiarte de él? Nunca. ¿Es complicado de manejar? Hasta para pedir la hora. ¿Puede que te traicione de vez en cuando? Tenlo por seguro. Es lo que hay.

- GIMLI (Grouping Interface for Multivariate Learning and Inference): Bajo tierra y sin pedir permiso, GIMLI parte los datos en grupos con un hachazo bien dado. Es el aprendizaje no supervisado de la Comunidad: hoy agrupa con modelos de mezcla gaussiana (GMM) y la interfaz está lista para que lleguen más algoritmos.

- ARAGORN (Automated Runner for Aerodynamic and General Operational Research Numerical-solvers): El montaraz que sale fuera de la Comunidad. Lanza programas externos desde la terminal (gmsh para mallar, XFOIL para las polares), recoge lo que devuelven y lo trae ordenado.

- LEGOLAS (Lightweight Exploratory Graphics Of Loaded Aerodynamic Simulations): En todo grupo de amigos de aventuras siempre hay alguien guapo que nos deja en segundo plano. Alguien que libra todas sus batallas con un glamur y una elegancia que no sabes si es admiración o envidia lo que sientes. Alguien que no se le mueve un pelo de su impresionante imagen a pesar de que llevéis 11 horas luchando contra orcos. Y no por eso se le tiene que dejar de querer a nuestro elfo favorito, a nuestro Orlando Bloom, a nuestro lanzaflechas infinito, a nuestro Légolas. Él nos va a ayudar a darle un poco de color y vida a los datos que manejamos en la Comunidad, aportando sus ojos e imagen para dislumbrar problemas en la más absoluta oscuridad.

- EarendilsLight (o la Luz de Earendil): No es un personaje, sino el frasco que Galadriel le dio a Frodo para los lugares oscuros «cuando todas las demás luces se apaguen». Y ésa es justo la condición de uso: para casi todo, `help(objeto)` alumbra mejor y nunca se desactualiza. El frasco se enciende en los dos sitios donde `help()` se queda a oscuras. Uno: `db.some_light('extract_inputs')` te dice **qué implementación te ha tocado de verdad** según el formato con el que abriste la base, porque FRODO reenvía esa llamada y su firma es `(*args, **kwargs)`. Dos: `FRODO.some_light('compute_param')` encuentra un método por su nombre en todo el paquete sin importar nada —lee el código con `ast`—, así que buscar no te cuesta ni torch ni pyvista.

- GANDALF (Great Algorithm to Navigate Design spaces And Launch Flows): Todo buen grupo tiene alguien que lo forma y lo dirige en sus comienzos. Y ese alguien dirige a los distintos personajes en sus primeros pasos al menos para establecer la misión principal y el rol de cada uno. En nuestro caso, necesitamos una entidad del mundo que transcienda a las demás criaturas, alguien que organice las carpetas de simulaciones, los parámetros a elegir y el espacio de diseño que queremos estudiar. Y tiene que tener un poder especial, ya que será el encargado de enviar los trabajos al cluster. Si vas a empezar una nueva aventura (base de datos), primero habla con Gandalf.

No dudes en escribirme si tienes dudas sobre la convivencia en esta comunidad (miguel.jaraizga@upm.es)

<div align="center">
  <img src="./pictures/frodo_sam_2.png" width="600">
</div>


## Instalación

```bash
pip install -e .
```

Las dependencias del núcleo (numpy, torch, pandas, scipy, matplotlib, meshio,
pyvista, h5py) se instalan solas. `requirements.txt` añade las de visualización
interactiva y utilidades.

> **pyLOM no se instala con el paquete** y no está declarado como dependencia.
> Sin él, el formato `PYLOM` se reporta como no soportado y los métodos de
> exportación a pyLOM de `CODASets` fallan al llamarlos. El resto de CODA y
> NUMPY funciona con normalidad. Si lo necesitas, instálalo aparte.

## Qué cuesta importar esto

Nada, a propósito. Cada personaje y cada formato se cargan la primera vez que
los nombras, y las librerías pesadas la primera vez que alguien las usa de
verdad:

| | |
|---|---:|
| `import FotR` | 3 ms |
| `from FotR import FRODO` | 292 ms |
| Flujo CODA completo (abrir, extraer, estadísticos) | 1,6 s |

Un flujo CODA no llega a cargar `torch`, `seaborn`, `scikit-learn` ni
`plotly` en ningún momento. Antes de la limpieza del 10/10/2026, `import FotR`
costaba 3362 ms porque cargaba los seis personajes, los cinco readers y toda
esa pila.

El mecanismo está en [`FotR/_lazy.py`](FotR/_lazy.py). **Si añades código
pesado**, hay tres reglas: usa `lazy_module('libreria')` a nivel de módulo en
vez de `import libreria`; un `from libreria import Nombre` no se puede diferir
así, ponlo dentro de la función que lo use; y si una anotación menciona una
librería diferida, el módulo necesita `from __future__ import annotations`.

## Formatos soportados

FRODO monta cuatro piezas por formato; no todos los formatos las tienen todas.

| formato | reader | sets | stats | residuals | kwarg obligatorio |
|---|:---:|:---:|:---:|:---:|---|
| `CODA` | ✓ | ✓ | ✓ | ✓ | — |
| `CODA_SINGLE` | ✓ | ✓ | ✓ | ✓ | — (una malla por caso) |
| `NUMPY` | ✓ | ✓ | ✓ | — | `file=` |
| `NUMPYFILE` | ✓ | ✓ | — | — | `file=` (obsoleto) |
| `PYLOM` | ✓ | ✓ | — | — | `file=` |
| `HORSES3D` | ✓ | ✓ (`to_tecplot`) | — | ✓ | — (acepta `strict=`) |

## Arranque mínimo

```python
from FotR import FRODO, SAM

db = FRODO(root_dir='/ruta/a/la/base', format='CODA', name='mi_base')

db.extract_inputs(id_groups=(3,))                 # malla y condiciones de vuelo
db.extract_outputs(stage=1, id_groups=(3,))      # variables de solución (un stage)

db.summary_data()        # árbol de data_dict
print(db.df_state)       # una fila por caso
```

Casi nada de lo que llames como `db.algo(...)` vive en FRODO: se resuelve por
delegación en `sets`, `reader`, `residuals` o `stats`, **en ese orden**. Por eso
la misma llamada puede tener firma distinta según el formato.

## Seguir simulaciones mientras corren

Para CODA y CODA_SINGLE, una ventanita que se refresca sola y sigue una lista de
casos, uno a uno o en tabla:

```python
mon = db.residuals.monitor_cases([219, 228, 243])        # case_idx o carpetas
mon = db.residuals.monitor_cases(query='mach > 0.78')    # o una consulta sobre df_cases
mon.url, mon.stop()
```

Arranca un servidor en un proceso aparte, en `127.0.0.1:8765`. Desde VS Code
con Remote-SSH el puerto se reenvía solo (pestaña *Ports*); en tu PC,
`brave --app=http://localhost:8765/` lo abre como una aplicación pequeña. Lo lee
todo del `-out.txt` de Slurm, así que sigue también casos que corren en otro
clúster con el mismo disco. Se para solo a los 30 minutos sin nadie mirando.

## Documentación

| dónde | qué es |
|---|---|
| `doc/index.html` | **Documentación (ES/EN)**: un solo HTML generado con FRODO, SAM, GANDALF, LEGOLAS, GIMLI, ARAGORN y SMEAGOL, más conceptos, problemas frecuentes y un buscador. Publicada en <https://ninjaraiz.github.io/fellowship-of-the-ring/>; en local se abre directamente con `file://`, sin servidor |
| `doc/marca/libro_de_marca.html` | Libro de marca: logotipo, paleta, tipografía y reparto |
| `doc/dev/` | Documentos internos: estado entre sesiones (`HANDOFF.md`), planes (`PLAN_*.md`), análisis de arquitectura y deuda técnica (`ANALISIS.md`) y auditorías |
| `examples/` | Notebooks por formato y base de datos |

`doc/index.html` se regenera desde `doc/contenido/` (Markdown ES/EN e `indice.toml`) y
desde los JSON de `doc/frodo_sam/`, `doc/gandalf/` y `doc/legolas/` (referencia del API,
notebooks y ejemplos):

```bash
uv run --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python doc/build_docs.py              # --comprobar: sale con 1 si está desactualizado
```

La generación se para si un enlace interno está roto. Los enlaces a ficheros de
fuera de `doc/` (`examples/`, `FotR/`) se comprueban en local y se escriben como
enlaces a GitHub (`repo` y `rama` en `[sitio]` de `indice.toml`).

Al llegar a `main` un cambio en `doc/`, el flujo
[`.github/workflows/docs.yml`](.github/workflows/docs.yml) comprueba que
`doc/index.html` y el libro de marca están al día con sus fuentes y los publica
en GitHub Pages. No regenera nada: si la comprobación falla, regenera en local y
commitea.

Para regenerar la referencia de métodos tras tocar un docstring:

```bash
python3 doc/frodo_sam/generate_docs.py    # FRODO y SAM
python3 doc/gandalf/generate_docs.py      # GANDALF y los rings
python3 doc/legolas/generate_docs.py      # LEGOLAS
```

El generador lee los cuatro registros (`readers/`, `sets/`, `stats/`,
`residuals/__init__.py`) para construir el mapa formato → pieza, así que un
formato nuevo aparece solo en la documentación. Lo único que hay que mantener a
mano es la lista `TARGETS` del generador, la narrativa ES/EN de `doc/contenido/` y
`examples.json` (ejemplos, tomados de `examples/`).

Las páginas de cada pieza de FRODO y de cada área de SAM son notebooks: cada
método se explica con un esquema y una celda con su salida real. Su fuente está
en `doc/frodo_sam/notebooks_src/`. `build_nb.py` ejecuta las celdas sobre los
datos reales y escribe `notebooks.json`; ese fichero no se toca a mano.

## Licencia

[MIT](LICENSE). Las tipografías de la marca (`doc/marca/fuentes/`) tienen su
propia licencia SIL OFL, y la copia de three.js que usa LEGOLAS, la MIT de
three.js (`FotR/characters/legolas/static/three/LICENSE`).
