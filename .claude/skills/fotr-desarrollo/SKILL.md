---
name: fotr-desarrollo
description: "Flujo obligatorio para cualquier cambio de código en FotR (funcionalidad, arreglo, refactor, formato, ring, área de SAM, personaje): rama propia desde develop, tests, y su explicación en la guía doc/index.html en la misma rama. Úsala antes de tocar código de FotR/ o de examples/, y antes de crear una rama, commitear o fusionar."
---

# Desarrollo en FotR: una rama por línea, y la guía va con el código

Dos reglas del dueño del repositorio, desde el 15/12/2026:

1. **Toda línea de desarrollo va en su propia rama**, y su documentación va en esa misma rama.
2. **Cada avance añade a la guía su contribución o su explicación.** La guía es el sitio único
   `doc/index.html`, publicado en GitHub Pages desde `main`. Un cambio de código sin su parte de la
   guía no está terminado.

Esta skill dice cómo cumplir las dos. El diseño de la guía está en `doc/DESIGN.md` y su estado en
`doc/dev/PLAN_DOCS.md`.

## 1. Antes de empezar

- Consulta el grafo antes de leer código: `graphify explain "<símbolo>"` o `graphify query "<pregunta>"`
  (regla del `CLAUDE.md` del repositorio).
- `git status`: el árbol de trabajo puede tenerlo abierto otra sesión. Lo que no sea tuyo no se toca
  ni se commitea.
- Parte siempre de `develop` al día:

```sh
git switch develop
git switch -c <tipo>/<área>       # o la del área, si ya está abierta
```

`git fetch` y `git push` fallan desde la sesión de Claude (sin agente SSH con permisos): si hace falta
traer o publicar, pídeselo al usuario.

### Nombre de la rama

`<tipo>/<área>`: **una rama por área de trabajo, no por fallo** (regla del usuario, 16/12/2026). El
área es la parte de la librería que se toca, en minúsculas, corta y con guiones bajos:

| tipo | para qué | ejemplo |
|---|---|---|
| `feat/` | funcionalidad nueva | `feat/horses`, `feat/legolas_viewer` |
| `fix/` | arreglos de fallos de un área | `fix/horses`, `fix/legolas_interpretation`, `fix/coda` |
| `refactor/` | reorganizar sin cambiar el comportamiento | `refactor/lazy_registry` |
| `doc/` | solo la guía, sin código | `doc/problemas_legolas` |
| `chore/` | herramientas, CI, configuración del repositorio | `chore/skill-desarrollo` |

**Varios fallos de la misma área van en la misma rama**, uno por commit. La trazabilidad no la da
la rama sino el identificador del fallo:

- cada fallo tiene un identificador y una entrada en el `PLAN_*.md` de su línea (por ejemplo,
  `ADP-04` en `doc/dev/PLAN_HORSES3D.md`), con su estado y la rama donde se trabaja;
- el mensaje del commit que lo arregla lo nombra (`HORSES3D: … (ADP-04)`), así que
  `git log --grep ADP-04` encuentra el arreglo;
- su test lo cita en un comentario.

Un fallo de **otra área** no se mezcla: se apunta en su plan y va a la rama de esa área. Excepción:
un arreglo pequeño sin el que el trabajo actual no funciona va en la misma rama, en su propio commit y
explicado en el mensaje.

## 2. Mientras desarrollas

- **Docstrings en inglés**, estilo numpydoc (los rings, estilo Google). El primer párrafo entero es el
  resumen que muestra la guía. La API de la guía se genera de ellos: nunca se edita `docs.json` a mano.
- **Tests** en `FotR/tests/test_<área>_<tema>.py`. Un fallo arreglado lleva el test que lo reproduce.
  Los ficheros sueltos se pasan en el maestro; la suite completa tarda más de dos minutos y va a Slurm
  (skill `slurm-trabajos`):

```sh
PY=/home/m.jaraiz/miniconda/envs/envkan_nvidia/bin/python
$PY -m pytest FotR/tests/test_<área>_<tema>.py -q
```

- **Commits pequeños por grupo lógico**, añadiendo los ficheros por ruta (nunca `git add -A` ni
  `git add .`). Mensaje en inglés, en imperativo, con la parte en primer lugar
  (`ARAGORN: accept default_program`, `Docs: …`).
- El hook `post-commit` de graphify reconstruye `graphify-out/`. Esos cambios van en su propio commit
  (`graphify: graph rebuilt after …`); un diff grande en `graph.json` es lo esperado.

## 3. La parte de la guía (en la misma rama)

La guía se genera desde `doc/contenido/` (Markdown en `es/` y `en/`, más `indice.toml`) y desde los JSON
de `doc/frodo_sam/`, `doc/gandalf/` y `doc/legolas/`. Qué tocar según el cambio:

| Cambio de código | Qué añadir a la guía |
|---|---|
| Método o clase pública nuevos, o firma cambiada | Docstring → `python3 doc/<visor>/generate_docs.py`. Si la clase es nueva, añadirla a `TARGETS` (`CLASS_TARGETS` en LEGOLAS) y a `api = [...]` de su página en `indice.toml` |
| Método de una pieza de FRODO (reader, sets, stats, residuals) o de un área de SAM | Una celda `method` en `doc/frodo_sam/notebooks_src/<fmt>_<pieza>.py` o `sam_<área>.py` con su ejemplo real, y regenerar ese notebook (ver abajo) |
| Formato nuevo de FRODO | Portal `frodo_<fmt>.md` (ES y EN), una página por pieza en `indice.toml` con su `notebook` y su `api`, y los notebooks de sus piezas. El generador lee los registros, así que el formato entra solo en `docs.json` |
| Ring nuevo de GANDALF | Página `gandalf_<ring>.md` (ES y EN), entrada `gandalf/rings/<ring>` y sus ejemplos en `doc/gandalf/examples.json` |
| Función de LEGOLAS | Su guía `legolas_<tema>.md` (ES y EN) y, si hay ejemplo, `doc/legolas/examples.json` |
| Personaje nuevo | Página propia con `personaje`, su sigla en la tabla de `inicio.md` (ES y EN) y en `SIGLAS` de `doc/marca/build_marca.py`, y su pictograma en `doc/marca/logo/` |
| Arreglo de un fallo que el usuario pudo ver | Corregir el texto que describía el comportamiento antiguo y, si era una trampa conocida, su entrada en `problemas.md` (ES y EN) |
| Refactor sin cambio visible | Revisar que ningún texto ni ejemplo de la guía quede falso; si nada cambia, decirlo en el resumen final |

Si de verdad no hay nada que añadir a la guía (por ejemplo, un cambio de CI), dilo de forma explícita al
cerrar la rama; no se omite en silencio.

### Reglas de redacción

- **ES y EN siempre a la vez**, con el mismo contenido. Los docstrings no se traducen.
- **Registro técnico** para un lector con matemáticas, ingeniería y ciencia de datos avanzadas: qué
  hace, con qué datos, qué devuelve, qué supuestos y qué limitaciones. El guiño a la saga se limita a
  una sola línea en cursiva por página.
- Solo datos comprobados: cada afirmación sale del código o de una ejecución real, no de memoria.
- Rutas de datos como `DATASETS/...`; nunca rutas personales (`/home/<usuario>/...`).
- Los enlaces internos son `#pagina` o `#pagina:ancla`; un enlace roto para la generación.
- Las figuras siguen `doc/marca/fotr.mplstyle` (lo aplica `build_nb.py`), y el estado nunca se
  codifica solo por color.

### Regenerar y comprobar

```sh
# referencia de la API (la del visor que corresponda)
python3 doc/frodo_sam/generate_docs.py

# un notebook de FRODO o SAM: ejecuta sus celdas sobre datos reales
# (pyLOM, si hace falta: PYTHONPATH=~/repos/pyLowOrder; si tarda más de un minuto, por Slurm)
TMPDIR=<scratchpad> $PY doc/frodo_sam/notebooks_src/build_nb.py doc/frodo_sam/notebooks_src/<x>.py .

# el sitio; --comprobar sale con 1 si index.html está desactualizado y con 2 si hay un enlace roto
uv run -q --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python -I doc/build_docs.py
uv run -q --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python -I doc/build_docs.py --comprobar
```

Tras regenerar un notebook, compara `notebooks.json` con el anterior: solo deben cambiar las celdas
tocadas y los valores aleatorios (puertos, PIDs, tiempos). Un `ModuleNotFoundError` o un `NameError`
nuevo es un fallo del entorno, no una salida válida.

`doc/index.html` se commitea regenerado: la acción de GitHub solo comprueba (`--comprobar`) y publica.
Si se toca la marca, regenera también `doc/marca/build_marca.py`. Mira el resultado en un navegador
(Firefox headless con perfil propio) en las páginas tocadas, en claro y en oscuro.

## 4. Cerrar la rama

Lista de comprobación antes de proponer la fusión:

- [ ] Tests nuevos y los del área, en verde.
- [ ] Docstrings al día y `docs.json` regenerado.
- [ ] Guía: páginas ES y EN, `indice.toml`, notebooks y ejemplos que correspondan.
- [ ] `build_docs.py --comprobar` sale con 0.
- [ ] `doc/dev/PLAN_DOCS.md` (o el `PLAN_*.md` de la línea) actualizado si cambia el estado.
- [ ] `graphify update .` y su commit.
- [ ] Nada ajeno en los commits de la rama (`git diff develop --stat`).

**Cuándo se fusiona** (regla del usuario, 16/12/2026): cada arreglo lleva su parte de la guía en la
misma rama y, si puede, en el mismo commit que el código: las fuentes de `doc/contenido/` en ES y EN,
`doc/index.html` regenerado y su entrada en el `PLAN_*.md`. Con eso la rama está **lista**, pero no se
fusiona todavía. Se informa al usuario de qué hace la rama, qué se añadió a la guía y qué queda, y la
rama sigue abierta mientras **él valida el arreglo en su caso real**. Solo cuando lo ha validado y
comprobado, se fusiona todo en `develop`. Si después salen más fallos de esa área, se vuelve a abrir
una rama con el mismo nombre desde `develop`.

```sh
git switch develop
git merge --ff-only <tipo>/<área>     # si develop no avanzó; si avanzó, rebase de la rama antes
git branch -d <tipo>/<área>
```

En el rebase, `doc/index.html` y `graphify-out/` se regeneran en vez de resolverse a mano.

Publicar (`git push`) y llevar `develop` a `main` también son decisiones suyas: `main` es lo que se
publica en GitHub Pages. No borres ramas remotas ni hagas `push --force` sin que lo pida.
