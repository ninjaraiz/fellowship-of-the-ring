KEY = ('formats', 'CODA', 'reader')

INTRO = {
    'es': "El reader de CODA parte de `metadata/cases_metadata.json` (casos, variables de diseño, "
          "formato de carpeta, número de stages) y de `outputs/<caso>/`, donde CODA deja un juego de "
          "ficheros `output_<stage>_*` por stage. Con eso monta la tabla de casos y, cuando se le "
          "pide, lee los `.vtu` de superficie o de volumen y los guarda en `data_dict`, ordenados "
          "igual en todos los casos.",
    'en': "The CODA reader starts from `metadata/cases_metadata.json` (cases, design variables, "
          "folder format, number of stages) and from `outputs/<case>/`, where CODA leaves one set of "
          "`output_<stage>_*` files per stage. From that it builds the case table and, when asked, "
          "reads the surface or volume `.vtu` files and stores them in `data_dict`, sorted the same "
          "way in every case.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: perfil f22 en RANS, 280 casos en (`aoa`, `mach`) con "
              "M = 0,30–1,49 y α = 0,02°–4,98°, dos stages cada uno, todos terminados.",
        'en': "`data_TIFON/rans5`: f22 aerofoil in RANS, 280 cases in (`aoa`, `mach`) with "
              "M = 0.30–1.49 and α = 0.02°–4.98°, two stages each, all finished."}},
    {'id': 'rans3t', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`: el mismo perfil con otra malla (`v7`), 80 casos "
              "transónicos (M = 0,80–1,10), dos stages.",
        'en': "`data_TIFON/rans3_transonic_1`: the same aerofoil on another mesh (`v7`), 80 transonic "
              "cases (M = 0.80–1.10), two stages."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
R3 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    # ── parse_simulation_dirs ─────────────────────────────────────────────
    {'t': 'method', 'name': 'parse_simulation_dirs', 'x': {
        'es': "Recorre `outputs/` y monta `sim_metadata` y `df_state`. Se ejecuta solo al crear `FRODO`.",
        'en': "Walks `outputs/` and builds `sim_metadata` and `df_state`. Runs by itself when `FRODO` is built."}},
    {'t': 'md', 'x': {
        'es': "Antes de recorrer nada, el reader lee `cases_metadata.json`: de ahí salen las "
              "variables de diseño, el patrón del nombre de carpeta (`folder_fmt`), el número de "
              "stages y la tabla `df_cases`, ordenada por la primera variable de diseño. Después, "
              "por cada carpeta que encaja con el patrón, busca la fila de `df_cases` más cercana "
              "en el espacio de diseño y agrupa los ficheros `output_<stage>_*` por stage. La "
              "columna `stage` de `df_state` es **cuántos stages tienen ficheros**, no cuál es el último.",
        'en': "Before walking anything, the reader reads `cases_metadata.json`: it gives the design "
              "variables, the folder-name pattern (`folder_fmt`), the number of stages and the "
              "`df_cases` table, sorted by the first design variable. Then, for every folder that "
              "matches the pattern, it finds the closest `df_cases` row in design space and groups "
              "the `output_<stage>_*` files by stage. The `stage` column of `df_state` is **how many "
              "stages have files**, not which one is last."}},
    {'t': 'flow',
     'in': ['metadata/cases_metadata.json', 'outputs/<aoa_…_mach_…>/output_<stage>_*'],
     'op': 'parse_simulation_dirs()',
     'out': ["metadata['df_cases']", 'df_state  (una fila por caso)', "sim_metadata[carpeta]['stages']"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "from FotR import FRODO\n\n"
        f"r5 = FRODO(root_dir={R5}, format='CODA')\n"
        "print({k: r5.metadata[k] for k in ('eq_type', 'folder_fmt', 'design_vars', 'num_stages')})\n"
        "print(r5.df_state.shape)\n"
        "print(r5.df_state[['case_idx', 'aoa', 'mach', 're', 'stage', 'folder']].head(4)"
        ".to_string(index=False))"},
    {'t': 'md', 'x': {
        'es': "Cada entrada de `sim_metadata` guarda la ruta del caso y, por stage, la lista de "
              "ficheros y sus extensiones. Es lo que usan después `load_vtu_from_stage` y "
              "`plot_integrals_from_case` para encontrar los ficheros.",
        'en': "Every `sim_metadata` entry keeps the case path and, per stage, the list of files and "
              "their extensions. That is what `load_vtu_from_stage` and `plot_integrals_from_case` "
              "use later to find the files."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "sim = r5.sim_metadata['aoa_0.0222_mach_1.0715']\n"
        "print(sim['path'])\n"
        "for st, info in sorted(sim['stages'].items()):\n"
        "    print(st, sorted(info['types']), len(info['files']), 'ficheros')\n"
        "print(sorted(sim['stages'][1]['files']))"},
    {'t': 'code', 'ds': 'rans3t', 'x':
        f"r3 = FRODO(root_dir={R3}, format='CODA')\n"
        "print(r3.df_state.shape, '| stages por caso:', r3.df_state['stage'].value_counts().to_dict())\n"
        "print(r3.df_state[['aoa', 'mach']].agg(['min', 'max']).round(3).to_string())"},

    # ── print_available_cadgroup_ids ─────────────────────────────────────
    {'t': 'method', 'name': 'print_available_cadgroup_ids', 'x': {
        'es': "Qué grupos CAD y qué variables hay en los `.vtu` de un stage, agrupando los casos iguales.",
        'en': "Which CAD groups and which variables the `.vtu` files of one stage hold, grouping equal cases."}},
    {'t': 'md', 'x': {
        'es': "Abre el `.vtu` de **todos** los casos para ese stage y agrupa los que tienen los "
              "mismos `CADGroupID` y las mismas variables de celda. Si un caso tuviera otra malla u "
              "otras salidas, saldría en un bloque aparte. En `rans3_transonic_1` (80 casos) tarda "
              "unos 35 s; en `rans5` serían 280 lecturas. Imprime la lista completa de carpetas; "
              "aquí se recorta para que quepa.",
        'en': "It opens the `.vtu` of **every** case for that stage and groups those with the same "
              "`CADGroupID` and the same cell variables. A case with another mesh or other outputs "
              "would show as a separate block. On `rans3_transonic_1` (80 cases) it takes about "
              "35 s; on `rans5` it would be 280 reads. It prints the full folder list; here it is "
              "cut to fit."}},
    {'t': 'flow', 'in': ['output_<stage>_surface.vtu  (todos los casos)'],
     'op': 'print_available_cadgroup_ids(stage, vtu_type)',
     'out': ['CADGroupIDs · cell_data · carpetas  (por bloque)']},
    {'t': 'code', 'ds': 'rans3t', 'x':
        "import contextlib, io\n\n"
        "buf = io.StringIO()\n"
        "with contextlib.redirect_stdout(buf):\n"
        "    r3.reader.print_available_cadgroup_ids(stage=1, vtu_type='surface')\n"
        "for line in buf.getvalue().strip().splitlines():\n"
        "    print(line if len(line) < 120 else line[:117] + '…')\n"
        "print('bloques:', buf.getvalue().count('CADGroupIDs'))"},
    {'t': 'md', 'x': {
        'es': "Un solo bloque: los 80 casos comparten grupos y variables. En esta malla el grupo 3 "
              "es el perfil (x ∈ [−0,17, 0,18], |z| < 0,007), el 2 los dos planos de simetría "
              "y = 0 e y = 1 (triángulos) y el 1 el contorno exterior.",
        'en': "A single block: the 80 cases share groups and variables. In this mesh group 3 is the "
              "aerofoil (x ∈ [−0.17, 0.18], |z| < 0.007), group 2 the two symmetry planes y = 0 and "
              "y = 1 (triangles) and group 1 the outer boundary."}},

    # ── define_subset ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'define_subset', 'x': {
        'es': "Pone nombre a una lista de casos para usarla en `extract_*` y en residuals.",
        'en': "Names a list of cases to use it in `extract_*` and in residuals."}},
    {'t': 'md', 'x': {
        'es': "Un subset es una lista de posiciones de `df_cases` con nombre, guardada en "
              "`reader.subsets`. Un caso puede estar en varios. Para verlo de un vistazo, la columna "
              "`subsets` de `df_cases` refleja la pertenencia (solo se escribe, nunca se lee). "
              "Lo más cómodo es elegir los casos con una consulta sobre `df_cases`.",
        'en': "A subset is a named list of `df_cases` positions, stored in `reader.subsets`. A case "
              "can be in several. To see it at a glance, the `subsets` column of `df_cases` mirrors "
              "membership (it is only written, never read). The easiest way is to pick the cases "
              "with a query on `df_cases`."}},
    {'t': 'flow', 'in': ['nombre', 'cases_idx  (lista, range, int o "all")'],
     'op': 'define_subset(name, cases_idx)',
     'out': ['reader.subsets[nombre]', "df_cases['subsets']"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "dc = r5.metadata['df_cases']\n"
        "alto = dc.query('aoa > 4.2 and 0.7 < mach < 0.85').case_idx.tolist()\n"
        "r5.reader.define_subset('alto_aoa', cases_idx=alto)\n"
        "r5.reader.define_subset('demo', cases_idx=[2, 4, 7] + alto)\n"
        "print(r5.reader.subsets)\n"
        "print(dc.loc[[2, 229, 242], ['case_idx', 'aoa', 'mach', 'subsets']].to_string(index=False))"},
    {'t': 'md', 'x': {
        'es': "Redefinir un nombre que ya existe es un error, salvo con `overwrite=True`:",
        'en': "Redefining an existing name is an error, unless `overwrite=True`:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    r5.reader.define_subset('demo', cases_idx=[0])\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},

    # ── get_subset / list_subsets / remove_subset ─────────────────────────
    {'t': 'method', 'name': 'get_subset', 'x': {
        'es': "Devuelve una copia de la lista de casos de un subset.",
        'en': "Returns a copy of the case list of one subset."}},
    {'t': 'flow', 'in': ['nombre'], 'op': 'get_subset(name)', 'out': ['list[int]  (copia)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "lista = r5.reader.get_subset('alto_aoa')\n"
        "lista.append(999)                       # es una copia: no toca el subset\n"
        "print(r5.reader.get_subset('alto_aoa'))"},
    {'t': 'method', 'name': 'list_subsets', 'x': {
        'es': "Todos los subsets definidos, como diccionario (copia).",
        'en': "Every defined subset, as a dictionary (a copy)."}},
    {'t': 'flow', 'in': ['reader.subsets'], 'op': 'list_subsets()', 'out': ['dict[nombre, list[int]]']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "r5.reader.define_subset('supersonico', cases_idx=dc.query('mach > 1.2').case_idx.tolist())\n"
        "print({k: len(v) for k, v in r5.reader.list_subsets().items()}, '(casos por subset)')"},
    {'t': 'method', 'name': 'remove_subset', 'x': {
        'es': "Borra un subset y actualiza la columna `subsets` de `df_cases`.",
        'en': "Deletes a subset and refreshes the `subsets` column of `df_cases`."}},
    {'t': 'flow', 'in': ['nombre'], 'op': 'remove_subset(name)', 'out': ['reader.subsets  sin él']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "r5.reader.remove_subset('supersonico')\n"
        "print(list(r5.reader.list_subsets()))\n"
        "try:\n"
        "    r5.reader.get_subset('supersonico')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    # ── case_per_idx ──────────────────────────────────────────────────────
    {'t': 'method', 'name': 'case_per_idx', 'x': {
        'es': "Traduce un `case_idx` al nombre de su carpeta (la clave de `sim_metadata`).",
        'en': "Translates a `case_idx` into its folder name (the `sim_metadata` key)."}},
    {'t': 'md', 'x': {
        'es': "Mira primero la columna `folder` de `df_cases`; si no está, busca en `sim_metadata` "
              "el caso con las mismas variables de diseño. Los métodos que trabajan con un caso "
              "(`load_vtu_from_stage`, `plot_integrals_from_case`) necesitan la carpeta.",
        'en': "It first looks at the `folder` column of `df_cases`; if missing, it searches "
              "`sim_metadata` for the case with the same design variables. Methods that work on one "
              "case (`load_vtu_from_stage`, `plot_integrals_from_case`) need the folder."}},
    {'t': 'flow', 'in': ['case_idx'], 'op': 'case_per_idx(idx)', 'out': ['carpeta  (str)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "for i in r5.reader.get_subset('demo'):\n"
        "    print(i, r5.reader.case_per_idx(i))"},

    # ── extract_inputs ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_inputs', 'x': {
        'es': "Lee la geometría de uno o varios grupos CAD y abre su entrada en `data_dict`.",
        'en': "Reads the geometry of one or more CAD groups and opens their `data_dict` entry."}},
    {'t': 'md', 'x': {
        'es': "Para cada grupo de `id_groups` (siempre una **tupla**; `((1, 2), 3)` uniría 1+2 en "
              "una clave y haría otra para el 3) abre el `.vtu` de cada caso y de cada stage, se "
              "queda con las celdas del grupo y ordena sus centroides y sus nodos (por defecto "
              "`lexsort`, primero por x). Comprueba que la geometría ordenada es la misma en todos "
              "los casos y stages, y guarda el índice de ordenación de cada uno en `idx_sort`, que "
              "`extract_outputs` usará después.",
        'en': "For every group in `id_groups` (always a **tuple**; `((1, 2), 3)` would merge 1+2 "
              "into one key and make another for 3) it opens the `.vtu` of every case and every "
              "stage, keeps the cells of the group and sorts their centroids and nodes (`lexsort` by "
              "default, x first). It checks that the sorted geometry is the same in every case and "
              "stage, and stores each sort index in `idx_sort`, which `extract_outputs` uses later."}},
    {'t': 'flow',
     'in': ['output_<stage>_surface.vtu  (casos × stages)', "CADGroupID == 3", 'design_vars de cada caso'],
     'op': "extract_inputs(id_groups=(3,), subset=…)",
     'out': ["data_dict['CADGroup_3']", 'Coord (n_celdas, 3) · NodeCoord (n_nodos, 3)',
             'FlCc (n_casos, n_dv) · Conec · eltype',
             'idx_sort (n_stages, n_casos, n_celdas)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "r5.extract_inputs(id_groups=(3,), subset='demo', vtu_type='surface')\n"
        "grp = r5.data_dict['CADGroup_3']\n"
        "for k, v in grp.items():\n"
        "    print(f'{k:15s}', v.shape)\n"
        "print('casos usados:', r5.reader.active_cases_idx['CADGroup_3'])\n"
        "print('FlCc (aoa, mach):')\n"
        "print(grp['FlCc'].round(3))"},
    {'t': 'md', 'x': {
        'es': "El perfil es una extrusión de una celda en y: todos los centroides están en y = 0,5. "
              "`Coord` sale ordenado por x, del borde de ataque al de salida:",
        'en': "The aerofoil is a one-cell extrusion in y: every centroid sits at y = 0.5. `Coord` "
              "comes out sorted by x, from leading to trailing edge:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import numpy as np\n"
        "xyz = grp['Coord']\n"
        "print('y únicos:', np.unique(xyz[:, 1]))\n"
        "print('x crece:', bool(np.all(np.diff(xyz[:, 0]) >= 0)), '| x de', xyz[0, 0].round(4), 'a', xyz[-1, 0].round(4))"},
    {'t': 'md', 'x': {
        'es': "**`Conec` va alineado con `Coord`.** La fila `k` de `Conec` y `eltype[k]` describen "
              "la celda cuyo centroide es `Coord[k]`, y sus valores son índices de `NodeCoord` (los "
              "dos ordenados). Las celdas con menos nodos que la más grande se rellenan con `-1`. "
              "Se comprueba rehaciendo los centroides a partir de los nodos de cada fila:",
        'en': "**`Conec` is aligned with `Coord`.** Row `k` of `Conec` and `eltype[k]` describe the "
              "cell whose centroid is `Coord[k]`, and their values are indices into `NodeCoord` "
              "(both sorted). Cells with fewer nodes than the largest one are padded with `-1`. "
              "Rebuilding the centroids from the nodes of every row checks it:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "C, N = grp['Conec'], grp['NodeCoord']\n"
        "print('eltype:', np.unique(grp['eltype']), '| Conec', C.shape, '| índice máximo', C.max(), '<', len(N))\n"
        "w = (C >= 0)[:, :, None]\n"
        "centroides = (N[np.where(C >= 0, C, 0)] * w).sum(axis=1) / w.sum(axis=1)\n"
        "print('max |centroide(Conec) - Coord| =', np.abs(centroides - grp['Coord']).max())"},
    {'t': 'md', 'x': {
        'es': "`id_groups` admite un entero suelto (`2` es lo mismo que `(2,)`), varios grupos por "
              "separado (`(1, 2)`) o una tupla interna que los fusiona en una sola clave "
              "(`((1, 2),)` → `CADGroup_1_2`). Con un caso basta para verlo:",
        'en': "`id_groups` takes a bare integer (`2` is the same as `(2,)`), several groups "
              "separately (`(1, 2)`) or an inner tuple that merges them into one key "
              "(`((1, 2),)` → `CADGroup_1_2`). One case is enough to see it:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "r5.extract_inputs(id_groups=2, cases_idx=[2])\n"
        "r5.extract_inputs(id_groups=((1, 2),), cases_idx=[2])\n"
        "for k in ('CADGroup_2', 'CADGroup_1_2'):\n"
        "    print(k, r5.data_dict[k]['Coord'].shape, np.unique(r5.data_dict[k]['eltype']))"},
    {'t': 'md', 'x': {
        'es': "En el otro dataset, con `cases_idx` en lugar de un subset. La malla es otra "
              "(`mesh_f22_0_0_v7` frente a `mesh_f22_v8_f0.75`): el perfil tiene 7999 celdas en vez de 8181.",
        'en': "On the other dataset, with `cases_idx` instead of a subset. The mesh is a different one "
              "(`mesh_f22_0_0_v7` against `mesh_f22_v8_f0.75`): the aerofoil has 7999 cells instead of 8181."}},
    {'t': 'code', 'ds': 'rans3t', 'x':
        "r3.extract_inputs(id_groups=(3,), cases_idx=[0, 2, 40])\n"
        "g3 = r3.data_dict['CADGroup_3']\n"
        "print('Coord', g3['Coord'].shape, '| idx_sort', g3['idx_sort'].shape)\n"
        "print(g3['FlCc'].round(3))"},

    # ── extract_outputs ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_outputs', 'x': {
        'es': "Lee las variables de celda de un stage y las guarda ordenadas en `Vars[stage]`.",
        'en': "Reads the cell variables of one stage and stores them sorted in `Vars[stage]`."}},
    {'t': 'md', 'x': {
        'es': "Usa el `idx_sort` de `extract_inputs`, así que hay que llamarlo **con la misma "
              "selección de casos** (el mismo subset o el mismo `cases_idx`): el orden de casos se "
              "toma por posición. Cada variable escalar queda como una matriz (n_celdas, n_casos); "
              "una vectorial, como (n_dim, n_celdas, n_casos). `var_name_excluded` deja fuera las "
              "que no hacen falta.",
        'en': "It uses the `idx_sort` from `extract_inputs`, so it must be called **with the same "
              "case selection** (the same subset or `cases_idx`): the case order is taken by "
              "position. Each scalar variable becomes an (n_cells, n_cases) matrix; a vector one, "
              "(n_dim, n_cells, n_cases). `var_name_excluded` leaves out the ones not needed."}},
    {'t': 'flow',
     'in': ['output_<stage>_surface.vtu', "idx_sort[stage]"],
     'op': 'extract_outputs(stage, id_groups=(3,), subset=…)',
     'out': ["data_dict['CADGroup_3']['Vars'][str(stage)][var]", '(n_celdas, n_casos)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "fuera = ['BoundaryValues_CoefSkinFrictionX', 'BoundaryValues_CoefSkinFrictionY',\n"
        "         'BoundaryValues_CoefSkinFrictionZ']\n"
        "for st in (0, 1):\n"
        "    r5.extract_outputs(stage=st, id_groups=(3,), subset='demo', var_name_excluded=fuera)\n"
        "print(list(grp['Vars']))\n"
        "for name, arr in grp['Vars']['1'].items():\n"
        "    print(f'{name:42s}', arr.shape)"},
    {'t': 'md', 'x': {
        'es': "Con `Coord` y `Vars` ya se puede dibujar. El coeficiente de presión sobre el perfil "
              "en cuatro casos del subset (eje vertical invertido, como es costumbre). Cada x tiene "
              "dos puntos, extradós e intradós. Con α ≈ 0 las dos caras casi coinciden; con α > 4° "
              "se separan y el extradós muestra una succión fuerte en la parte delantera.",
        'en': "With `Coord` and `Vars` we can already plot. The pressure coefficient on the "
              "aerofoil for four cases of the subset (vertical axis inverted, as usual). Every x has "
              "two points, upper and lower side. With α ≈ 0 both sides almost coincide; with α > 4° "
              "they split and the upper side shows strong suction over the front part."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import matplotlib.pyplot as plt\n"
        "cp = grp['Vars']['1']['BoundaryValues_CoefPressure']\n"
        "casos = r5.reader.active_cases_idx['CADGroup_3']\n"
        "fig, ax = plt.subplots(figsize=(7.5, 3.6))\n"
        "for j in (0, 1, 4, 6):\n"
        "    aoa, mach = grp['FlCc'][j]\n"
        "    ax.scatter(xyz[:, 0], cp[:, j], s=1, label=f'case {casos[j]}: α={aoa:.2f}°, M={mach:.2f}')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x', ylabel='Cp', title='rans5, stage 1: Cp sobre el perfil (CADGroup 3)')\n"
        "ax.legend(markerscale=6, fontsize=8)\n"
        "ax.grid(alpha=0.3)"},
    {'t': 'md', 'x': {
        'es': "Sin `extract_inputs` previo para ese grupo no hay `idx_sort` y el método lo dice:",
        'en': "Without a previous `extract_inputs` for that group there is no `idx_sort` and the "
              "method says so:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    r5.extract_outputs(stage=1, id_groups=(1,), subset='demo')\n"
        "except RuntimeError as err:\n"
        "    print('RuntimeError:', err)"},

    # ── load_vtu_from_stage ───────────────────────────────────────────────
    {'t': 'method', 'name': 'load_vtu_from_stage', 'x': {
        'es': "Abre el `.vtu` de un caso y un stage como malla de PyVista, sin tocar `data_dict`.",
        'en': "Opens the `.vtu` of one case and one stage as a PyVista mesh, without touching `data_dict`."}},
    {'t': 'md', 'x': {
        'es': "Busca en `sim_metadata` el fichero del stage cuyo nombre contiene `vtu_type` "
              "(`surface` o `volume`). Es lo que usan por dentro los `extract_*`, y sirve para mirar "
              "un caso entero. El `.vtu` de volumen trae el estado completo (densidad, momento, "
              "gradientes…), con vectores de 3 componentes.",
        'en': "It looks in `sim_metadata` for the stage file whose name contains `vtu_type` "
              "(`surface` or `volume`). It is what the `extract_*` methods use inside, and it is "
              "handy to look at one whole case. The volume `.vtu` holds the full state (density, "
              "momentum, gradients…), with 3-component vectors."}},
    {'t': 'flow', 'in': ['carpeta del caso', 'stage', "vtu_type"],
     'op': 'load_vtu_from_stage(case_name, stage, vtu_type)',
     'out': ['pyvista.UnstructuredGrid']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "case = r5.reader.case_per_idx(229)\n"
        "surf = r5.reader.load_vtu_from_stage(case, 1, 'surface')\n"
        "ids, n = np.unique(surf.cell_data['CADGroupID'], return_counts=True)\n"
        "print('surface:', surf.n_cells, 'celdas |', dict(zip(ids.tolist(), n.tolist())), '(celdas por grupo)')\n"
        "vol = r5.reader.load_vtu_from_stage(case, 1, 'volume')\n"
        "print('volume :', vol.n_cells, 'celdas |', len(vol.cell_data), 'arrays de celda, p. ej.')\n"
        "for k in ('State_Density', 'State_Momentum', 'AugState_PressureEffective'):\n"
        "    print('   ', k, vol.cell_data[k].shape)"},
    {'t': 'md', 'x': {
        'es': "Con la malla a mano se puede mirar cualquier cosa. Aquí, el número de Mach local en el "
              "plano y = 0 del caso 229 (α = 4,34°, M = 0,72), calculado con |momento|/ρ y "
              "a = √(γRT). Las variables están adimensionalizadas: `SpecificHeatPressure` vale 3,5, "
              "así que R = cp(γ−1)/γ = 1 con γ = 1,4. La línea negra es M = 1: una bolsa supersónica "
              "pequeña junto al borde de ataque, en el extradós.",
        'en': "With the mesh in hand anything can be looked at. Here, the local Mach number on the "
              "y = 0 plane of case 229 (α = 4.34°, M = 0.72), computed from |momentum|/ρ and "
              "a = √(γRT). The variables are non-dimensional: `SpecificHeatPressure` is 3.5, so "
              "R = cp(γ−1)/γ = 1 with γ = 1.4. The black line is M = 1: a small supersonic pocket "
              "next to the leading edge, on the upper side."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import matplotlib.tri as mtri\n"
        "sl = vol.slice(normal='y', origin=(0, 1e-4, 0)).triangulate()\n"
        "cd, gam = sl.cell_data, 1.4\n"
        "R = cd['AugState_SpecificHeatPressure'] * (gam - 1) / gam\n"
        "u = np.linalg.norm(cd['State_Momentum'], axis=1) / cd['State_Density']\n"
        "sl.cell_data['Mach'] = u / np.sqrt(gam * R * cd['AugState_Temperature'])\n"
        "mach_pt = sl.cell_data_to_point_data().point_data['Mach']\n"
        "tri = mtri.Triangulation(sl.points[:, 0], sl.points[:, 2], sl.faces.reshape(-1, 4)[:, 1:])\n"
        "fig, ax = plt.subplots(figsize=(7.5, 3.2))\n"
        "tc = ax.tripcolor(tri, mach_pt, shading='gouraud', cmap='RdBu_r', vmin=0.2, vmax=1.4)\n"
        "ax.tricontour(tri, mach_pt, levels=[1.0], colors='k', linewidths=0.7)\n"
        "fig.colorbar(tc, label='Mach local')\n"
        "ax.set(xlim=(-0.3, 0.3), ylim=(-0.12, 0.12), aspect='equal', xlabel='x', ylabel='z',\n"
        "       title='caso 229, stage 1: Mach en y = 0 (línea: M = 1)')"},

    # ── plot_state ────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'plot_state', 'x': {
        'es': "Dibuja el espacio de diseño marcando cuántos stages ha completado cada caso.",
        'en': "Draws the design space marking how many stages every case has completed."}},
    {'t': 'md', 'x': {
        'es': "Usa las variables de diseño que varían (1, 2 o 3) como ejes y la columna `stage` de "
              "`df_state` como marca, con forma y color a la vez: círculo hueco gris sin empezar, "
              "triángulo ámbar a medias (más oscuro cuantos más stages lleva, una entrada de la "
              "leyenda por stage) y círculo azul lleno terminado. La leyenda cuenta los casos de "
              "cada estado; en 1-D y 2-D cada punto lleva su `case_idx`. En el título, el "
              "porcentaje de casos con los `num_stages` stages.",
        'en': "It uses the design variables that vary (1, 2 or 3) as axes and the `stage` column of "
              "`df_state` as the mark, shape and colour together: hollow grey circle not started, "
              "amber triangle halfway (darker the more stages it has, one legend entry per stage) "
              "and filled blue circle finished. The legend counts the cases in every state; in "
              "1-D and 2-D every point carries its `case_idx`. The title gives the share of cases "
              "with all `num_stages` stages."}},
    {'t': 'flow', 'in': ["df_state[design_vars + ['stage', 'case_idx']]"], 'op': 'plot_state(figsize)',
     'out': ['figura: espacio de diseño']},
    {'t': 'code', 'ds': 'rans5', 'x': "r5.plot_state(figsize=(8, 4.5))"},
    {'t': 'md', 'x': {
        'es': "Los 280 casos de `rans5` están terminados: todos círculos azules, sin huecos en el muestreo. "
              "`rans3_transonic_1` cubre solo la banda transónica:",
        'en': "The 280 cases of `rans5` are finished: all blue circles, no holes in the sampling. "
              "`rans3_transonic_1` only covers the transonic band:"}},
    {'t': 'code', 'ds': 'rans3t', 'x': "r3.plot_state(figsize=(8, 4))"},

    # ── plot_integrals_from_case ──────────────────────────────────────────
    {'t': 'method', 'name': 'plot_integrals_from_case', 'x': {
        'es': "Historia de los coeficientes integrales (Cd, Cl, Cm) de un caso, con sus stages.",
        'en': "History of the integral coefficients (Cd, Cl, Cm) of one case, with its stages."}},
    {'t': 'md', 'x': {
        'es': "Lee los `output_<stage>__monitors_wall_boundary_integrals.dat` del caso, los junta "
              "y marca con una línea discontinua dónde empieza cada stage. Acepta `case_idx` o "
              "`case_name`, `stage=` para elegir stages y `save_dir=` para guardar la figura en vez "
              "de mostrarla.",
        'en': "It reads the case `output_<stage>__monitors_wall_boundary_integrals.dat` files, joins "
              "them and marks with a dashed line where every stage starts. It accepts `case_idx` or "
              "`case_name`, `stage=` to pick stages and `save_dir=` to save the figure instead of "
              "showing it."}},
    {'t': 'flow', 'in': ['output_<stage>__monitors_wall_boundary_integrals.dat'],
     'op': 'plot_integrals_from_case(case_idx, stage, save_dir)',
     'out': ['figura: CoefDrag · CoefLift · CoefMomentY']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "r5.plot_integrals_from_case(case_idx=229, figsize=(7.5, 3.6))"},
    {'t': 'md', 'x': {
        'es': "El eje x es el contador de filas acumulado de los dos ficheros. Según el "
              "`run_sst_v5.py` del caso, el stage 0 para al bajar los residuos 10⁴ veces o a las "
              "5000 iteraciones, y el stage 1 sigue con otro CFL hasta 10⁵. En el caso 229 el "
              "stage 0 agota las 5000 iteraciones con Cl oscilando entre −0,1 y 0,78; el stage 1 lo "
              "asienta en Cl = 0,526 y Cd = 0,047 en 2841 iteraciones. Con `save_dir` la figura va "
              "a disco (aquí, una carpeta temporal):",
        'en': "The x axis is the running row counter of both files. According to the case "
              "`run_sst_v5.py`, stage 0 stops when the residuals drop 10⁴ times or at 5000 "
              "iterations, and stage 1 carries on with another CFL down to 10⁵. In case 229, "
              "stage 0 uses up its 5000 iterations with Cl oscillating between −0.1 and 0.78; "
              "stage 1 settles it at Cl = 0.526 and Cd = 0.047 in 2841 iterations. With `save_dir` "
              "the figure goes to disk (here, a temporary folder):"}},
    {'t': 'code', 'ds': 'rans3t', 'x':
        "import os, tempfile\n"
        "tmp = tempfile.mkdtemp()\n"
        "r3.plot_integrals_from_case(case_idx=40, stage=[1], save_dir=tmp, figsize=(7, 3.5))\n"
        "print(os.listdir(tmp))\n"
        "plt.close('all')"},
]
