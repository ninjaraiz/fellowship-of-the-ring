KEY = ('sam', 'Backpack', None)

INTRO = {
    'es': "Backpack es la mochila: lo que los readers y los sets necesitan para sacar datos del "
          "disco y convertirlos en arrays. Lleva cuatro bolsillos: **patrones de nombre** "
          "(`pattern_pocket`), **logs de CODA** (`read_cfd_times`, `get_df_from_csv`), "
          "**mallas PyVista** (conectividad y datos de celda) y **formatos de HORSES3D** (malla "
          "`.h5` y cabecera del `.hsol`). Además, un evaluador de fórmulas sin `eval` y dos "
          "utilidades de arrays. Casi nunca se llama a mano, pero conviene saber qué hace cada "
          "pieza cuando un reader se queja.",
    'en': "Backpack is the pack: what readers and sets need to get data off disk and into "
          "arrays. It has four pockets: **filename patterns** (`pattern_pocket`), **CODA logs** "
          "(`read_cfd_times`, `get_df_from_csv`), **PyVista meshes** (connectivity and cell "
          "data) and **HORSES3D formats** (`.h5` mesh and `.hsol` header). Plus a formula "
          "evaluator without `eval` and two array utilities. It is rarely called by hand, but it "
          "helps to know what each piece does when a reader complains.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5/outputs`: 280 casos CODA de un perfil (carpetas "
              "`aoa_<α>_mach_<M>`), dos etapas cada uno. Se usa sobre todo "
              "`aoa_0.0222_mach_1.0715`: monitores `output_<s>__monitors_*.dat`, log "
              "`-out.txt` y superficies `output_<s>_surface.vtu`.",
        'en': "`data_TIFON/rans5/outputs`: 280 CODA cases of an aerofoil (folders "
              "`aoa_<α>_mach_<M>`), two stages each. Mostly `aoa_0.0222_mach_1.0715`: monitors "
              "`output_<s>__monitors_*.dat`, log `-out.txt` and surfaces "
              "`output_<s>_surface.vtu`."}},
    {'id': 'esfera', 'x': {
        'es': "`my_ESPHERE_1/outputs/M_0.3_re_200`: esfera en HORSES3D, malla "
              "`MESH/my_esphere_v2g2_mesh.h5` (g = 2) y solución p2 terminada con 51 "
              "autoguardados en `RESULTS/`.",
        'en': "`my_ESPHERE_1/outputs/M_0.3_re_200`: HORSES3D sphere, mesh "
              "`MESH/my_esphere_v2g2_mesh.h5` (g = 2) and a finished p2 solution with 51 "
              "autosaves in `RESULTS/`."}},
    {'id': 'turbina', 'x': {
        'es': "`wind_turbine_ansa/sources/Wind_turbine_disk_fluid_cgns_g2_mesh.h5`: malla "
              "PyHOPE (g = 2) del dominio fluido de una turbina con disco actuador.",
        'en': "`wind_turbine_ansa/sources/Wind_turbine_disk_fluid_cgns_g2_mesh.h5`: PyHOPE mesh "
              "(g = 2) of the fluid domain of a wind turbine with an actuator disk."}},
    {'id': 'sintetico', 'x': {
        'es': "Sintético: arrays, mallas y ficheros pequeños construidos dentro de la celda "
              "(los ficheros, en una carpeta de `tempfile.mkdtemp()`).",
        'en': "Synthetic: small arrays, meshes and files built inside the cell (files go to a "
              "`tempfile.mkdtemp()` folder)."}},
]

OUT = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/outputs'"
ESF = "'/home/m.jaraiz/Documentos/COMAC/my_ESPHERE_1/outputs/M_0.3_re_200'"
TUR = "'/home/m.jaraiz/Documentos/COMAC/wind_turbine_ansa/sources/Wind_turbine_disk_fluid_cgns_g2_mesh.h5'"

CELLS = [
    # ── pattern_pocket.find_files ─────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.find_files', 'x': {
        'es': "Lista los ficheros de una carpeta que cumplen unos filtros de nombre.",
        'en': "Lists the files of a folder whose names pass some filters."}},
    {'t': 'md', 'x': {
        'es': "Tres filtros: `endswith`, `contains` y `not_contains`. Entre filtros distintos "
              "manda el **Y**; dentro de un mismo filtro, una lista es un **O**. Con "
              "`literal=True` (por defecto) los textos se buscan tal cual; con `literal=False` "
              "son expresiones regulares. Solo mira ficheros (no carpetas) y no entra en "
              "subcarpetas. Devuelve rutas completas, ordenadas.",
        'en': "Three filters: `endswith`, `contains` and `not_contains`. Between different "
              "filters it is an **AND**; inside one filter, a list is an **OR**. With "
              "`literal=True` (default) texts are matched as they are; with `literal=False` they "
              "are regular expressions. It only looks at files (not folders) and does not "
              "recurse. It returns full paths, sorted."}},
    {'t': 'flow', 'in': ['carpeta', 'endswith · contains · not_contains', 'literal · ignore_case'],
     'op': 'pattern_pocket.find_files()', 'out': ['list[str]  (rutas completas)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os\n"
        "from FotR import SAM\n\n"
        "pp = SAM.Backpack.pattern_pocket\n"
        f"OUT = {OUT}\n"
        "CASE = os.path.join(OUT, 'aoa_0.0222_mach_1.0715')\n\n"
        "mon = pp.find_files(CASE, endswith='.dat', contains='monitors', not_contains='output_0')\n"
        "for f in mon:\n"
        "    print(os.path.basename(f))"},
    {'t': 'md', 'x': {
        'es': "Una expresión regular en `endswith` (los `.h5` de cada etapa), una lista como **O** "
              "(`.vtu` o `.h5` de la etapa 1) y una búsqueda sin resultados, que avisa por "
              "pantalla y devuelve una lista vacía:",
        'en': "A regular expression in `endswith` (the `.h5` of each stage), a list as an **OR** "
              "(`.vtu` or `.h5` of stage 1) and a search with no results, which prints a warning "
              "and returns an empty list:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "names = lambda fs: [os.path.basename(f) for f in fs]\n"
        "print(names(pp.find_files(CASE, endswith=r'_\\d\\.h5', literal=False)))\n"
        "print(names(pp.find_files(CASE, endswith=['.vtu', '.h5'], contains='output_1')))\n"
        "print(pp.find_files(CASE, endswith='.cgns'))"},

    # ── FilenamePattern.from_files ────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.from_files', 'x': {
        'es': "Deduce el patrón común de una lista de nombres.",
        'en': "Infers the common pattern of a list of names."}},
    {'t': 'md', 'x': {
        'es': "Parte cada nombre en trozos de letras, de números (un decimal como `0.0222` es un "
              "solo trozo) y de separadores. Los trozos que "
              "son iguales en todos los nombres se quedan fijos; los que cambian pasan a ser un "
              "hueco `<number>`, `<string>`, `<identifier>` o `<variable>`. Todos los nombres "
              "deben tener el mismo número de trozos.",
        'en': "It splits every name into chunks of letters, numbers (a decimal such as `0.0222` is "
              "one chunk) and separators. Chunks equal "
              "in every name stay fixed; chunks that change become a `<number>`, `<string>`, "
              "`<identifier>` or `<variable>` slot. Every name must have the same number of "
              "chunks."}},
    {'t': 'flow', 'in': ["['aoa_0.0222_mach_1.0715', …]"], 'op': 'FilenamePattern.from_files()',
     'out': ['template', 'regex', 'variables (valores de cada hueco)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "FP = pp.FilenamePattern\n"
        "cases = sorted(os.listdir(OUT))\n"
        "pat_f = FP.from_files(cases)\n"
        "print(len(cases), 'carpetas ->', pat_f.template)\n"
        "print('regex:', pat_f.regex)\n"
        "for v in pat_f.variables:\n"
        "    print(v['index'], v['type'], v['values'][:3], '…', len(set(v['values'])), 'distintos')"},
    {'t': 'md', 'x': {
        'es': "Salen dos huecos `<number>`, `aoa` y `mach`, con sus valores. El patrón deducido "
              "describe los nombres que vio; si un trozo hubiera salido igual en todos, quedaría "
              "fijo en la plantilla. Con los autoguardados de "
              "HORSES3D sale un único hueco, y mezclar nombres con distinta estructura es un "
              "error:",
        'en': "Two `<number>` slots come out, `aoa` and `mach`, with their values. The inferred "
              "pattern describes the names it saw; a chunk equal in all of them would stay fixed "
              "in the template. With the HORSES3D autosaves there is "
              "a single slot, and mixing names of different structure is an error:"}},
    {'t': 'code', 'ds': 'esfera', 'x':
        f"RES = os.path.join({ESF}, 'RESULTS')\n"
        "final = 'my_esphere_v2g2p2.hsol'\n"
        "snaps = [n for n in sorted(os.listdir(RES)) if n.endswith('.hsol') and n != final]\n"
        "print(FP.from_files(snaps).template, '<-', len(snaps), 'autoguardados')\n"
        "try:\n"
        "    FP.from_files(snaps + [final])   # + el .hsol final, sin número de iteración\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},

    # ── FilenamePattern.from_template ─────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.from_template', 'x': {
        'es': "Construye el patrón a partir de una plantilla escrita a mano.",
        'en': "Builds the pattern from a hand-written template."}},
    {'t': 'md', 'x': {
        'es': "Dos dialectos. Con huecos `<number>`, `<string>`… (los mismos de `from_files`). O "
              "huecos `{}` o `{nombre:formato}` que aceptan un número con signo y decimales "
              "(`[-\\d\\.]+`); este dialecto se elige solo si la plantilla tiene llaves "
              "(`numeric=None`), o a mano con `numeric=True`. El regex resultante va anclado con "
              "`^…$`.",
        'en': "Two dialects. With `<number>`, `<string>`… slots (the same as `from_files`). Or "
              "`{}` or `{name:format}` slots that accept a signed decimal number (`[-\\d\\.]+`); "
              "this dialect is picked by itself when the template has braces (`numeric=None`), "
              "or by hand with `numeric=True`. The resulting regex is anchored with `^…$`."}},
    {'t': 'flow', 'in': ["'aoa_{aoa:.4f}_mach_{mach:.4f}'", 'numeric=True'],
     'op': 'FilenamePattern.from_template()', 'out': ['regex anclado ^…$', 'variables con nombre y formato']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "pat = FP.from_template('aoa_{aoa:.4f}_mach_{mach:.4f}', numeric=True)\n"
        "print(pat.regex)\n"
        "print([(v['name'], v['spec']) for v in pat.variables])\n\n"
        "pat_h = FP.from_template('my_esphere_v2g2p2_<number>.hsol')\n"
        "print(pat_h.regex)"},

    # ── FilenamePattern.match ─────────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.match', 'x': {
        'es': "¿Encaja el nombre entero con el patrón?",
        'en': "Does the whole name fit the pattern?"}},
    {'t': 'md', 'x': {
        'es': "Compara el patrón con el **nombre base** (quita la carpeta) y exige que encaje "
              "entero. Por eso una ruta completa también vale.",
        'en': "It compares the pattern with the **base name** (drops the folder) and requires a "
              "full fit. That is why a full path works too."}},
    {'t': 'flow', 'in': ['nombre o ruta'], 'op': 'pattern.match()', 'out': ['True / False']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(pat.match('aoa_0.0222_mach_1.0715'), pat.match(CASE),\n"
        "      pat.match('aoa_0.0222_mach_1.0715_old'))\n"
        "print(sum(pat.match(c) for c in cases), 'de', len(cases), 'carpetas encajan')"},

    # ── FilenamePattern.search ────────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.search', 'x': {
        'es': "Busca el patrón dentro del texto y devuelve el `re.Match`.",
        'en': "Looks for the pattern inside the text and returns the `re.Match`."}},
    {'t': 'md', 'x': {
        'es': "Como `match`, mira el **nombre base** (quita la carpeta), pero no exige que encaje "
              "entero si el patrón no está anclado. Con una ruta completa funciona con los dos "
              "patrones, el de `from_template` (anclado `^…$`) y el de `from_files`.",
        'en': "Like `match`, it looks at the **base name** (drops the folder), but does not "
              "require a full fit if the pattern is not anchored. With a full path it works with "
              "both patterns, the `from_template` one (anchored `^…$`) and the `from_files` one."}},
    {'t': 'flow', 'in': ['texto'], 'op': 'pattern.search()', 'out': ['re.Match | None']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(pat.search('aoa_0.0222_mach_1.0715'))\n"
        "print(pat.search(CASE))\n"
        "print(pat_f.search(CASE))"},

    # ── FilenamePattern.findall ───────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.findall', 'x': {
        'es': "Lista los ficheros de una carpeta que encajan con el patrón.",
        'en': "Lists the files of a folder that fit the pattern."}},
    {'t': 'md', 'x': {
        'es': "Es `find_files(path, pattern=self, …)`: el regex del patrón entra como filtro "
              "`contains` y el resto de argumentos (`not_contains`, `endswith`…) pasan tal cual. "
              "Como `find_files`, solo ve ficheros: para carpetas de casos hay que usar `match`.",
        'en': "It is `find_files(path, pattern=self, …)`: the pattern's regex goes in as the "
              "`contains` filter and the other arguments (`not_contains`, `endswith`…) pass "
              "through. Like `find_files`, it only sees files: for case folders use `match`."}},
    {'t': 'flow', 'in': ['carpeta', 'filtros extra de find_files'], 'op': 'pattern.findall()',
     'out': ['list[str]']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "auto = pat_h.findall(RES)\n"
        "print(len(auto), 'autoguardados:', names(auto[:2]), '…', names(auto[-1:]))\n"
        "print(len(pat_h.findall(RES, not_contains='0000000000')), 'sin la condición inicial')\n"
        "print(len(pat.findall(OUT, verbose=False)), 'ficheros en outputs/ (los casos son carpetas)')"},

    # ── FilenamePattern.format ────────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.format', 'x': {
        'es': "Rellena la plantilla con valores y devuelve un nombre concreto.",
        'en': "Fills the template with values and returns a concrete name."}},
    {'t': 'md', 'x': {
        'es': "En el dialecto `{}` los huecos con nombre (`{aoa:.4f}`) se rellenan **por nombre** "
              "o, si no se da el nombre, **en orden**, respetando el formato. Con huecos "
              "`<number>`… se pasan **en orden**, y el número de valores tiene que coincidir.",
        'en': "In the `{}` dialect named slots (`{aoa:.4f}`) are filled **by name** or, if the "
              "name is not given, **in order**, keeping the format. With `<number>`… slots values "
              "go **in order**, and the number of values must match."}},
    {'t': 'flow', 'in': ['aoa=0.0222, mach=1.0715'], 'op': 'pattern.format()',
     'out': ["'aoa_0.0222_mach_1.0715'"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "name = pat.format(aoa=0.0222, mach=1.0715)\n"
        "print(name, os.path.isdir(os.path.join(OUT, name)))\n"
        "print(pat_h.format('0000200000'))\n"
        "try:\n"
        "    pat_h.format(2, '0000200000')\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'md', 'x': {
        'es': "Los huecos `{}` **sin nombre** se rellenan en orden; si faltan valores, el error "
              "dice qué hueco quedó vacío:",
        'en': "**Unnamed** `{}` slots are filled in order; if values are missing, the error says "
              "which slot was left empty:"}},
    {'t': 'code', 'ds': 'sintetico', 'x':
        "print(FP.from_template('aoa_{}_mach_{}').format(3.5, 0.78))\n"
        "print(pat.format(0.0222, 1.0715))                       # con nombre, en orden\n"
        "try:\n"
        "    FP.from_template('aoa_{}_mach_{}').format(3.5)\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},

    # ── FilenamePattern.compiled ──────────────────────────────────────────
    {'t': 'method', 'name': 'pattern_pocket.FilenamePattern.compiled', 'x': {
        'es': "El `re.Pattern` ya compilado (propiedad).",
        'en': "The already compiled `re.Pattern` (property)."}},
    {'t': 'md', 'x': {
        'es': "Se compila una vez al crear el patrón y se guarda. Sirve para usar cualquier "
              "función de `re` directamente.",
        'en': "It is compiled once when the pattern is created and cached. Use it to call any "
              "`re` function directly."}},
    {'t': 'flow', 'in': ['pattern'], 'op': 'pattern.compiled', 'out': ['re.Pattern']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "rx = pat.compiled\n"
        "print(type(rx).__name__, rx.pattern)\n"
        "print([c for c in cases if rx.fullmatch(c) and c.startswith('aoa_0.0')][:3])"},
    {'t': 'note', 'x': {
        'es': "`SAM.Backpack.pattern_pocket_ant` es la versión anterior de `pattern_pocket`. No "
              "tiene llamadas en el paquete: es código muerto, y no se documenta aquí. Usa siempre "
              "`pattern_pocket`.",
        'en': "`SAM.Backpack.pattern_pocket_ant` is the previous version of `pattern_pocket`. "
              "Nothing in the package calls it: it is dead code and is not documented here. "
              "Always use `pattern_pocket`."}},

    # ── read_cfd_times ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'read_cfd_times', 'x': {
        'es': "Saca los tiempos de reloj de un log `-out.txt` de CODA.",
        'en': "Gets the wall-clock times from a CODA `-out.txt` log."}},
    {'t': 'md', 'x': {
        'es': "Busca **un único** `*-out.txt` en la carpeta del caso. El inicio y el fin son la "
              "primera y la última fecha del log; el tiempo de cada etapa sale de las líneas "
              "`TimeIntegration::Iterate() … (wall clock time)`, pasado a horas. Sin fichero, o "
              "con varios, avisa y devuelve `None`.",
        'en': "It looks for **a single** `*-out.txt` in the case folder. Start and end are the "
              "first and last dates in the log; the time of each stage comes from the "
              "`TimeIntegration::Iterate() … (wall clock time)` lines, converted to hours. With "
              "no file, or several, it warns and returns `None`."}},
    {'t': 'flow', 'in': ['<caso>/*-out.txt'], 'op': 'read_cfd_times()',
     'out': ['start_time · end_time · total_duration', 'stage_times_hours · stage_total_hours']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "info = SAM.Backpack.read_cfd_times(CASE)\n"
        "for k, v in info.items():\n"
        "    print(f'{k:18s}', v)"},
    {'t': 'md', 'x': {
        'es': "Las fechas pueden llevar cualquier zona horaria. Con las conocidas (`CET`, `CEST`, "
              "`UTC`…) se tiene en cuenta su desfase, así que un cálculo que cruza el cambio de "
              "hora da la duración correcta. Aquí, tres logs sintéticos de dos líneas: verano, "
              "invierno y uno que empieza en `CEST` y acaba en `CET` (el 25 de octubre a las 3 "
              "vuelve a ser las 2):",
        'en': "Dates may carry any time zone. For the known ones (`CET`, `CEST`, `UTC`…) their "
              "offset is used, so a run crossing the clock change gets the right length. Here, "
              "three synthetic two-line logs: summer, winter and one that starts in `CEST` and "
              "ends in `CET` (on 25 October, 3 o'clock becomes 2 again):"}},
    {'t': 'code', 'ds': 'sintetico', 'x':
        "import tempfile\n"
        "tmp = tempfile.mkdtemp()\n"
        "logs = {'verano': ('Tue Oct 13 10:00:00 CEST 2026', 'Tue Oct 13 10:31:00 CEST 2026'),\n"
        "        'invierno': ('Fri Nov 13 10:00:00 CET 2026', 'Fri Nov 13 10:31:00 CET 2026'),\n"
        "        'cambio': ('Sun Oct 25 01:30:00 CEST 2026', 'Sun Oct 25 02:01:00 CET 2026')}\n"
        "for name, (t0, t1) in logs.items():\n"
        "    d = os.path.join(tmp, name); os.makedirs(d)\n"
        "    with open(os.path.join(d, 'job-1-out.txt'), 'w') as fh:\n"
        "        fh.write(f'{t0}\\n[0]\\t TimeIntegration::Iterate() 30 [min] (wall clock time)\\n{t1}\\n')\n"
        "    r = SAM.Backpack.read_cfd_times(d)\n"
        "    print(f'{name:9s}', r['total_duration'], r['stage_times_hours'])\n"
        "print(SAM.Backpack.read_cfd_times(tmp))"},

    # ── get_df_from_csv ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'get_df_from_csv', 'x': {
        'es': "Lee uno o varios monitores de CODA en un único DataFrame.",
        'en': "Reads one or more CODA monitors into a single DataFrame."}},
    {'t': 'md', 'x': {
        'es': "Los monitores tienen dos líneas de cabecera: un `TITLE` y los nombres de columna "
              "entre comillas. Si se pasan varios ficheros (las etapas, en orden) los pega uno "
              "detrás de otro y añade delante `total_iter`, un contador que no se reinicia "
              "entre etapas.",
        'en': "Monitors have two header lines: a `TITLE` and the column names in quotes. If "
              "several files are given (the stages, in order) it stacks them and prepends "
              "`total_iter`, a counter that does not restart between stages."}},
    {'t': 'flow', 'in': ['output_0__monitors_X.dat', 'output_1__monitors_X.dat'],
     'op': 'get_df_from_csv([...])', 'out': ['DataFrame  [total_iter | columnas del monitor]']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "wbi = [os.path.join(CASE, f'output_{s}__monitors_wall_boundary_integrals.dat') for s in (0, 1)]\n"
        "df = SAM.Backpack.get_df_from_csv(wbi)\n"
        "print(df.shape)\n"
        "print(df.iloc[[0, 1, -1]].to_string())"},
    {'t': 'md', 'x': {
        'es': "La columna `Iteration` del propio CODA vuelve a 0 en la etapa 1; `total_iter` no. "
              "Con ella se dibujan las dos etapas seguidas:",
        'en': "CODA's own `Iteration` column goes back to 0 in stage 1; `total_iter` does not. "
              "With it both stages are drawn one after the other:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "ti = [os.path.join(CASE, f'output_{s}__monitors_TimeIntegration.dat') for s in (0, 1)]\n"
        "res = SAM.Backpack.get_df_from_csv(ti)\n"
        "cut = np.flatnonzero(np.diff(df['Iteration']) < 0)[0] + 1\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3))\n"
        "ax[0].plot(df['total_iter'], df['CoefLift'], label='CoefLift')\n"
        "ax[0].plot(df['total_iter'], df['CoefDrag'], label='CoefDrag')\n"
        "ax[0].set(ylim=(-0.01, 0.1), xlabel='total_iter'); ax[0].legend()\n"
        "ax[1].semilogy(res['total_iter'], res['DensityResidual'], lw=0.8)\n"
        "for a in ax: a.axvline(cut, c='gray', ls='--')\n"
        "ax[1].set(xlabel='total_iter', title='DensityResidual')\n"
        "fig.suptitle('aoa_0.0222_mach_1.0715: etapas 0 y 1 (línea a trazos = cambio de etapa)', fontsize=9)\n"
        "fig.tight_layout()\n"
        "print(len(res), 'filas de TimeIntegration')"},

    # ── eval_formula ──────────────────────────────────────────────────────
    {'t': 'method', 'name': 'eval_formula', 'x': {
        'es': "Evalúa una fórmula aritmética sin usar `eval`.",
        'en': "Evaluates an arithmetic formula without using `eval`."}},
    {'t': 'md', 'x': {
        'es': "Recorre el árbol sintáctico (`ast`) de la fórmula y solo acepta: nombres que "
              "estén en `env` (más `pi`), números, `np.pi`, `+ - * / ** %`, signo menos, funciones de "
              "`allowed_funcs` y una lista corta de `np.<función>` (`sin`, `cos`, `sqrt`, "
              "`log`…). Todo lo demás es `ValueError`. Es lo que usan los rings y "
              "`CODA_SINGLE` para las variables derivadas.",
        'en': "It walks the formula's syntax tree (`ast`) and only accepts: names in `env` (plus "
              "`pi`), numbers, `np.pi`, `+ - * / ** %`, unary minus, functions in `allowed_funcs` and a short "
              "list of `np.<function>` (`sin`, `cos`, `sqrt`, `log`…). Anything else is a "
              "`ValueError`. Rings and `CODA_SINGLE` use it for derived variables."}},
    {'t': 'flow', 'in': ["'mach*np.cos(aoa*0.01745)'", "env = {'aoa': …, 'mach': …}", 'allowed_funcs'],
     'op': 'eval_formula()', 'out': ['valor o array']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "aoa = np.array([float(c.split('_')[1]) for c in cases])\n"
        "mach = np.array([float(c.split('_')[3]) for c in cases])\n"
        "env = {'aoa': aoa, 'mach': mach}\n"
        "mn = SAM.Backpack.eval_formula('mach*np.cos(aoa*0.0174533)', env, {})\n"
        "print(mn.shape, mn[:3].round(4), mach[:3])\n"
        "print(SAM.Backpack.eval_formula('sq(mach) - 1', env, {'sq': np.square})[:3].round(4))"},
    {'t': 'md', 'x': {
        'es': "Lo prohibido se rechaza con un mensaje claro; `pi` y `np.pi` están siempre:",
        'en': "Forbidden things are rejected with a clear message; `pi` and `np.pi` are always "
              "there:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "for f in (\"__import__('os')\", 'np.loadtxt(1)', 'mach > 1'):\n"
        "    try:\n"
        "        SAM.Backpack.eval_formula(f, env, {})\n"
        "    except ValueError as err:\n"
        "        print(f'{f!s:18s} ->', str(err)[:75])\n"
        "print(SAM.Backpack.eval_formula('aoa*pi/180', env, {})[:3].round(5))\n"
        "print(SAM.Backpack.eval_formula('aoa*np.pi/180', env, {})[:3].round(5))"},

    # ── same_columns ──────────────────────────────────────────────────────
    {'t': 'method', 'name': 'same_columns', 'x': {
        'es': "Comprueba que todas las capas de un array apilado son iguales.",
        'en': "Checks that every slice of a stacked array is the same."}},
    {'t': 'md', 'x': {
        'es': "Recibe un array `(n_casos, n_puntos, n_dim)` y compara cada capa con la primera "
              "usando `atol` y `rtol`. Si una difiere, dice en cuántos puntos. Los readers lo "
              "usan para confirmar que todos los casos comparten malla.",
        'en': "It takes an `(n_cases, n_points, n_dim)` array and compares every slice with the "
              "first one using `atol` and `rtol`. If one differs, it says in how many points. "
              "Readers use it to confirm that every case shares the mesh."}},
    {'t': 'flow', 'in': ['array (n_casos, n_puntos, n_dim)'], 'op': 'same_columns()',
     'out': ['True / False', 'aviso por capa distinta']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import pyvista as pv\n"
        "def foil_centres(case, stage):\n"
        "    m = pv.read(os.path.join(OUT, case, f'output_{stage}_surface.vtu'))\n"
        "    return np.asarray(m.extract_cells(m.cell_data['CADGroupID'] == 3).cell_centers().points)\n\n"
        "stack = np.stack([foil_centres('aoa_0.0222_mach_1.0715', 0),\n"
        "                  foil_centres('aoa_0.0222_mach_1.0715', 1),\n"
        "                  foil_centres('aoa_0.0222_mach_1.3858', 1)])\n"
        "print(stack.shape, SAM.Backpack.same_columns(stack))"},
    {'t': 'md', 'x': {
        'es': "Los centros del perfil (CADGroupID 3) de dos etapas y de otro caso **no** coinciden "
              "fila a fila: CODA escribe las celdas en otro orden en cada salida. Son la misma "
              "malla; basta ordenar los puntos igual en cada capa (aquí con `np.lexsort` por x, "
              "y, z) para que coincidan. Por eso los readers ordenan antes de comparar:",
        'en': "The aerofoil centres (CADGroupID 3) of two stages and of another case do **not** "
              "match row by row: CODA writes the cells in a different order in every output. They "
              "are the same mesh; ordering the points the same way in every slice (here with "
              "`np.lexsort` on x, y, z) makes them match. That is why readers sort before "
              "comparing:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "srt = np.stack([p[np.lexsort((p[:, 2], p[:, 1], p[:, 0]))] for p in stack])\n"
        "print(SAM.Backpack.same_columns(srt))"},
    {'t': 'md', 'x': {
        'es': "Y con 5 puntos de la tercera capa movidos 1e-3 (perturbación sintética):",
        'en': "And with 5 points of the third slice moved by 1e-3 (synthetic perturbation):"}},
    {'t': 'code', 'ds': 'sintetico', 'x':
        "moved = srt.copy()\n"
        "moved[2, :5, 0] += 1e-3\n"
        "print(SAM.Backpack.same_columns(moved))"},

    # ── get_unified_connectivity / cell_connectivity_in_order ─────────────
    {'t': 'method', 'name': 'get_unified_connectivity', 'x': {
        'es': "Conectividad rellenada con `-1`, agrupada por tipo de elemento.",
        'en': "Connectivity padded with `-1`, grouped by element type."}},
    {'t': 'md', 'x': {
        'es': "Junta en una tabla los nodos de cada celda; las celdas con menos nodos se rellenan "
              "con `-1`. Recorre `mesh.cells_dict`, que agrupa por tipo: primero todos los "
              "triángulos, luego todos los cuadriláteros. **La fila i no es la celda i** si la "
              "malla mezcla tipos.",
        'en': "It puts the nodes of each cell in one table; cells with fewer nodes are padded "
              "with `-1`. It walks `mesh.cells_dict`, which groups by type: all triangles first, "
              "then all quads. **Row i is not cell i** if the mesh mixes types."}},
    {'t': 'flow', 'in': ['pv.UnstructuredGrid'], 'op': 'get_unified_connectivity()',
     'out': ['(n_celdas, max_nodos)  orden por tipo']},
    {'t': 'method', 'name': 'cell_connectivity_in_order', 'x': {
        'es': "La misma tabla, pero en el orden propio de las celdas de la malla.",
        'en': "The same table, but in the mesh's own cell order."}},
    {'t': 'md', 'x': {
        'es': "Lee directamente los arrays `offset` y `cell_connectivity` de VTK, así que la fila "
              "i **sí** es la celda i. Es la que hay que usar con una máscara sacada de "
              "`cell_data`. Una malla sintética de cuatro celdas, cuadrilátero y triángulo "
              "alternados, muestra la diferencia:",
        'en': "It reads VTK's `offset` and `cell_connectivity` arrays directly, so row i **is** "
              "cell i. It is the one to use with a mask taken from `cell_data`. A synthetic "
              "four-cell mesh, quad and triangle alternating, shows the difference:"}},
    {'t': 'flow', 'in': ['pv.UnstructuredGrid'], 'op': 'cell_connectivity_in_order()',
     'out': ['(n_celdas, max_nodos)  orden de la malla']},
    {'t': 'code', 'ds': 'sintetico', 'x':
        "pts = np.array([[0, 0, 0], [1, 0, 0], [2, 0, 0], [3, 0, 0], [4, 0, 0],\n"
        "                [0, 1, 0], [1, 1, 0], [2, 1, 0], [3, 1, 0], [4, 1, 0]], float)\n"
        "cells = [4, 0, 1, 6, 5,  3, 1, 2, 7,  4, 2, 3, 8, 7,  3, 3, 4, 9]\n"
        "types = [pv.CellType.QUAD, pv.CellType.TRIANGLE, pv.CellType.QUAD, pv.CellType.TRIANGLE]\n"
        "toy = pv.UnstructuredGrid(cells, types, pts)\n"
        "print('unified   ', SAM.Backpack.get_unified_connectivity(toy).tolist())\n"
        "print('in order  ', SAM.Backpack.cell_connectivity_in_order(toy).tolist())\n\n"
        "fig, ax = plt.subplots(figsize=(7, 2.2))\n"
        "for i, c in enumerate(SAM.Backpack.cell_connectivity_in_order(toy)):\n"
        "    c = c[c >= 0]; xy = pts[np.r_[c, c[0]], :2]\n"
        "    ax.fill(xy[:, 0], xy[:, 1], alpha=0.25); ax.plot(xy[:, 0], xy[:, 1], 'k-', lw=0.8)\n"
        "    ax.text(*xy[:-1].mean(0), f'celda {i}', ha='center', va='center')\n"
        "for j, p in enumerate(pts):\n"
        "    ax.text(p[0], p[1], str(j), color='C3', fontsize=8, ha='center', va='center',\n"
        "            bbox=dict(boxstyle='circle', fc='w', ec='C3', lw=0.5))\n"
        "ax.set(aspect='equal', xlim=(-0.3, 4.3), ylim=(-0.3, 1.3)); ax.axis('off')"},
    {'t': 'md', 'x': {
        'es': "Con datos reales: la superficie de rans5 tiene 1 014 670 triángulos y 90 283 "
              "cuadriláteros, y el perfil (CADGroupID 3) son 8181 cuadriláteros. Se aplica la "
              "máscara del perfil a las dos tablas y se dibuja el centro de las celdas que cada "
              "una selecciona:",
        'en': "With real data: the rans5 surface has 1,014,670 triangles and 90,283 quads, and "
              "the aerofoil (CADGroupID 3) is 8181 quads. The aerofoil mask is applied to both "
              "tables and the centre of the cells each one selects is drawn:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "surf = pv.read(os.path.join(CASE, 'output_1_surface.vtu'))\n"
        "mask = surf.cell_data['CADGroupID'] == 3\n"
        "A = SAM.Backpack.get_unified_connectivity(surf)[mask]\n"
        "B = SAM.Backpack.cell_connectivity_in_order(surf)[mask]\n"
        "print(A.shape, B.shape, '| filas iguales:', int(np.all(A == B, axis=1).sum()))\n"
        "foil = surf.extract_cells(mask)\n"
        "C = SAM.Backpack.cell_connectivity_in_order(foil)\n"
        "print('sobre extract_cells:', C.shape, 'índices hasta', C.max(), '<', foil.n_points)\n\n"
        "P = np.asarray(surf.points)\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))\n"
        "for a, T, t in ((ax[0], A, 'get_unified_connectivity[mask]'),\n"
        "                (ax[1], B, 'cell_connectivity_in_order[mask]')):\n"
        "    cen = P[T[:, :4]].mean(1)\n"
        "    a.scatter(cen[:, 0], cen[:, 2], s=1)\n"
        "    a.set(title=t, xlabel='x', ylabel='z'); a.title.set_fontsize(9)\n"
        "fig.tight_layout()"},
    {'t': 'note', 'x': {
        'es': "La tabla agrupada por tipo, filtrada con la máscara del perfil, coge celdas de "
              "otras zonas de la malla. Por eso los readers de CODA y CODA_SINGLE usan "
              "`cell_connectivity_in_order` sobre `extract_cells` y después renumeran las filas y "
              "los nodos al orden de `Coord` y `NodeCoord`.",
        'en': "The type-grouped table, filtered with the aerofoil mask, picks cells from other "
              "parts of the mesh. That is why the CODA and CODA_SINGLE readers use "
              "`cell_connectivity_in_order` on `extract_cells` and then renumber rows and nodes "
              "to the order of `Coord` and `NodeCoord`."}},

    # ── ensure_cell_data ──────────────────────────────────────────────────
    {'t': 'method', 'name': 'ensure_cell_data', 'x': {
        'es': "Pasa a `cell_data` los campos que solo están en `point_data`.",
        'en': "Copies to `cell_data` the fields that only live in `point_data`."}},
    {'t': 'md', 'x': {
        'es': "Promedia cada campo de nodos a las celdas (`point_data_to_cell_data`) y añade los "
              "que no existían ya en `cell_data`; los existentes no se tocan. Modifica la malla "
              "que recibe y la devuelve (es el mismo objeto).",
        'en': "It averages every node field to the cells (`point_data_to_cell_data`) and adds "
              "those not already in `cell_data`; existing ones are left alone. It modifies the "
              "mesh it gets and returns it (the same object)."}},
    {'t': 'flow', 'in': ["mesh.point_data['p']"], 'op': 'ensure_cell_data()',
     'out': ["mesh.cell_data['p']  (media de los nodos)"]},
    {'t': 'code', 'ds': 'sintetico', 'x':
        "toy.point_data['x_node'] = pts[:, 0]\n"
        "out = SAM.Backpack.ensure_cell_data(toy)\n"
        "print(out is toy, list(toy.cell_data), toy.cell_data['x_node'])"},
    {'t': 'code', 'ds': 'rans5', 'x':
        "surf0 = pv.read(os.path.join(CASE, 'output_0_surface.vtu'))\n"
        "before = list(surf0.cell_data)\n"
        "SAM.Backpack.ensure_cell_data(surf0)\n"
        "print('point_data:', list(surf0.point_data))\n"
        "print('cell_data nuevos:', [k for k in surf0.cell_data if k not in before])"},
    {'t': 'md', 'x': {
        'es': "En la superficie de CODA el único campo de nodos, `GlobalNumber`, ya existe como "
              "campo de celda: no se añade nada.",
        'en': "On the CODA surface the only node field, `GlobalNumber`, already exists as a cell "
              "field: nothing is added."}},

    # ── create_tensors_from_h5 ────────────────────────────────────────────
    {'t': 'method', 'name': 'create_tensors_from_h5', 'x': {
        'es': "Lee un `.h5` escrito por `CODASets.save_to_h5` y lo devuelve con la forma de `data_dict`.",
        'en': "Reads an `.h5` written by `CODASets.save_to_h5` and returns it shaped like `data_dict`."}},
    {'t': 'md', 'x': {
        'es': "Por cada grupo devuelve la geometría que haya (`Coord`, `NodeCoord`, `FlCc`, "
              "`Conec`…), el `Aux` y las variables de la etapa pedida, ya dadas la vuelta a "
              "`(n_puntos, n_casos)` (el fichero las guarda `(casos, puntos)`). También lee el "
              "formato antiguo `Mesh/{Coord, idx_sort}`. Ida y vuelta con dos casos de rans5:",
        'en': "For every group it returns whatever geometry there is (`Coord`, `NodeCoord`, "
              "`FlCc`, `Conec`…), the `Aux` and the variables of the requested stage, turned back "
              "to `(n_points, n_cases)` (the file stores them `(cases, points)`). It also reads "
              "the old `Mesh/{Coord, idx_sort}` layout. Round trip with two rans5 cases:"}},
    {'t': 'flow', 'in': ['save_to_h5 → <grupo>/{Coord, FlCc, …, Aux, Vars/<etapa>/Scalars|Vectors}'],
     'op': 'create_tensors_from_h5(stage=…)', 'out': ["{grupo: {'Coord', 'FlCc', …, 'Vars'}}"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import tempfile\n"
        "from FotR import FRODO\n"
        "db = FRODO(root_dir=os.path.dirname(OUT), format='CODA')\n"
        "db.extract_inputs(id_groups=3, cases_idx=[0, 1])\n"
        "db.extract_outputs(stage=1, id_groups=3)\n"
        "path = os.path.join(tempfile.mkdtemp(), 'dos_casos.h5')\n"
        "db.sets.save_to_h5(path, verbose=False)\n"
        "t = SAM.Backpack.create_tensors_from_h5(path, stage=1)['CADGroup_3']\n"
        "print({k: v.shape for k, v in t.items() if hasattr(v, 'shape')})\n"
        "cp = 'BoundaryValues_CoefPressure'\n"
        "print(cp, t['Vars'][cp].shape, '| igual que en memoria:',\n"
        "      np.array_equal(t['Vars'][cp], db.data_dict['CADGroup_3']['Vars']['1'][cp]))"},

    # ── read_horses_mesh_h5 ───────────────────────────────────────────────
    {'t': 'method', 'name': 'read_horses_mesh_h5', 'x': {
        'es': "Lee una malla de alto orden de HORSES3D (`.h5` de HOPR/PyHOPE).",
        'en': "Reads a HORSES3D high-order mesh (HOPR/PyHOPE `.h5`)."}},
    {'t': 'md', 'x': {
        'es': "Copia los datasets `NodeCoords`, `GlobalNodeIDs`, `ElemInfo`, `ElemCounter`, "
              "`SideInfo`, `BCNames` y `BCType`, y los atributos de la raíz. `Coord` son los "
              "`NodeCoords` tal cual: los nodos geométricos de cada elemento, repetidos entre "
              "vecinos, sin fundir ni promediar.",
        'en': "It copies the `NodeCoords`, `GlobalNodeIDs`, `ElemInfo`, `ElemCounter`, "
              "`SideInfo`, `BCNames` and `BCType` datasets, and the root attributes. `Coord` are "
              "the `NodeCoords` as stored: the geometric nodes of every element, repeated "
              "between neighbours, not merged or averaged."}},
    {'t': 'flow', 'in': ['MESH/<malla>_g<g>_mesh.h5'], 'op': 'read_horses_mesh_h5()',
     'out': ['Coord (n_nodos, 3)', 'ElemInfo · SideInfo · BCNames · BCType', 'attrs (Ngeo, nElems…)']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "def show_mesh(m):\n"
        "    a = m['attrs']\n"
        "    print('Coord', m['Coord'].shape, '| ElemInfo', m['ElemInfo'].shape,\n"
        "          '| SideInfo', m['SideInfo'].shape)\n"
        "    print({k: int(np.ravel(a[k])[0]) for k in ('Ngeo', 'nElems', 'nNodes', 'nUniqueNodes') if k in a})\n"
        "    print('BC:', [b.decode().strip() for b in m['BCNames']])\n\n"
        f"esf = SAM.Backpack.read_horses_mesh_h5(os.path.join({ESF}, 'MESH', 'my_esphere_v2g2_mesh.h5'))\n"
        "show_mesh(esf)"},
    {'t': 'code', 'ds': 'turbina', 'x':
        f"tur = SAM.Backpack.read_horses_mesh_h5({TUR})\n"
        "show_mesh(tur)"},
    {'t': 'md', 'x': {
        'es': "En ambas `nNodes = nElems · (Ngeo+1)³` y `nUniqueNodes` es mucho menor: cada nodo "
              "compartido aparece una vez por elemento.",
        'en': "In both, `nNodes = nElems · (Ngeo+1)³` and `nUniqueNodes` is much smaller: every "
              "shared node appears once per element."}},

    # ── horses_expected_vars ──────────────────────────────────────────────
    {'t': 'method', 'name': 'horses_expected_vars', 'x': {
        'es': "Nombres de las variables conservativas que se esperan en un `.hsol`.",
        'en': "Names of the conservative variables expected in an `.hsol`."}},
    {'t': 'md', 'x': {
        'es': "El `.hsol` no guarda nombres de variables, así que se deducen de la clave "
              "`Flow equations` del `.control`. Solo reconoce Navier–Stokes y Euler (sin "
              "distinguir mayúsculas); cualquier otra cosa da una lista vacía.",
        'en': "The `.hsol` stores no variable names, so they are inferred from the `Flow "
              "equations` key of the `.control`. It only recognises Navier–Stokes and Euler "
              "(case-insensitive); anything else gives an empty list."}},
    {'t': 'flow', 'in': ["flow_equations = 'NS'"], 'op': 'horses_expected_vars()',
     'out': ["['rho', 'rhou', 'rhov', 'rhow', 'rhoE']"]},
    {'t': 'code', 'ds': 'esfera', 'x':
        "for fe in ('NS', ' euler ', 'Navier-Stokes', 'iNS', None):\n"
        "    print(repr(fe), '->', SAM.Backpack.horses_expected_vars(fe))"},

    # ── read_horses_hsol_header ───────────────────────────────────────────
    {'t': 'method', 'name': 'read_horses_hsol_header', 'x': {
        'es': "Datos del fichero `.hsol` sin leer el campo.",
        'en': "File data of an `.hsol` without reading the field."}},
    {'t': 'md', 'x': {
        'es': "Lee solo la cabecera de 204 bytes y el marcador final: tipo de fichero y de "
              "nodos, número de elementos, iteración, tiempo, valores de referencia y si el "
              "fichero está completo (termina en 99). Más tamaño y fecha. Así `extract_outputs` "
              "sigue siendo barato aunque haya muchos autoguardados de ~58 MB.",
        'en': "It reads only the 204-byte header and the end marker: file and node type, number "
              "of elements, iteration, time, reference values and whether the file is complete "
              "(ends with 99). Plus size and date. That keeps `extract_outputs` cheap even with "
              "many ~58 MB autosaves."}},
    {'t': 'flow', 'in': ['RESULTS/<tag>.hsol'], 'op': 'read_horses_hsol_header()',
     'out': ['n_elements · iteration · time · refs · complete', 'size_bytes · mtime']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "from datetime import datetime\n"
        "hsol = os.path.join(RES, 'my_esphere_v2g2p2.hsol')\n"
        "hdr = SAM.Backpack.read_horses_hsol_header(hsol)\n"
        "print(sorted(hdr))\n"
        "print(hdr['size_bytes'], 'bytes |', datetime.fromtimestamp(hdr['mtime']))\n"
        "print('elementos', hdr['n_elements'], '| iteración', hdr['iteration'], '| t =', round(hdr['time'], 3),\n"
        "      '| completo', hdr['complete'], '| Mach', hdr['refs']['Mach'])"},

    # ── HorsesLazyField ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'HorsesLazyField.shape', 'x': {
        'es': "Forma declarada `(n_points,)` de un campo perezoso de HORSES3D.",
        'en': "Declared shape `(n_points,)` of a lazy HORSES3D field."}},
    {'t': 'md', 'x': {
        'es': "`HorsesLazyField` es lo que el reader de HORSES3D guarda en "
              "`Vars[str(p)][var]` en lugar de un array: nombre, fichero, `p`, caso y número de "
              "puntos. No lee nada al crearse. El reader le pasa como `n_points` los nodos de la "
              "solución, elementos × (p+1)³; aquí se construye igual a mano:",
        'en': "`HorsesLazyField` is what the HORSES3D reader stores in `Vars[str(p)][var]` "
              "instead of an array: name, file, `p`, case and number of points. It reads nothing "
              "when created. The reader passes the solution nodes, elements × (p+1)³, as "
              "`n_points`; here it is built the same way by hand:"}},
    {'t': 'flow', 'in': ['name · path · p · case · n_points'], 'op': 'HorsesLazyField(...)',
     'out': ['.shape', '.load()']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "rho = SAM.Backpack.HorsesLazyField(name='rho', path=hsol, p=2, case='M_0.3_re_200',\n"
        "                                   n_points=int(esf['attrs']['nElems']) * 3**3, flow_equations='NS')\n"
        "print(rho)\n"
        "print(rho.shape, '| nodos de la malla (g = 2):', esf['Coord'].shape[0])"},
    {'t': 'md', 'x': {
        'es': "Aquí coinciden con los nodos de la malla porque g = p = 2. Con otro `p` no: en "
              "Mariño (g = 2), la solución p = 3 tiene 38 718 × 4³ = 2 477 952 nodos y la malla "
              "1 045 386.",
        'en': "Here they match the mesh nodes because g = p = 2. With another `p` they do not: "
              "in Mariño (g = 2), the p = 3 solution has 38,718 × 4³ = 2,477,952 nodes and the "
              "mesh 1,045,386."}},
    {'t': 'method', 'name': 'HorsesLazyField.load', 'x': {
        'es': "Debería leer el campo; hoy siempre lanza `NotImplementedError`.",
        'en': "Should read the field; today it always raises `NotImplementedError`."}},
    {'t': 'md', 'x': {
        'es': "SAM todavía no tiene un lector validado del binario Fortran `.hsol`. `load()` está "
              "declarado para cuando llegue; mientras, el error dice qué campo se pidió:",
        'en': "SAM has no validated reader of the Fortran binary `.hsol` yet. `load()` is "
              "declared for when it arrives; meanwhile, the error says which field was asked for:"}},
    {'t': 'flow', 'in': ['HorsesLazyField'], 'op': 'load()', 'out': ['NotImplementedError']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "try:\n"
        "    rho.load()\n"
        "except NotImplementedError as err:\n"
        "    print('NotImplementedError:', str(err)[:160], '…')"},
]
