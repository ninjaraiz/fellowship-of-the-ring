KEY = ('formats', 'CODA_SINGLE', 'reader')

INTRO = {
    'es': "CODA_SINGLE es CODA con **una malla por caso**: mismos ficheros en disco "
          "(`output_<stage>_surface.vtu`, monitores `.dat`, `metadata/cases_metadata.json`), "
          "pero cada carpeta de `outputs/` trae su propia malla. Por eso el reader no guarda un "
          "`Coord` común: guarda **una geometría por caso**, en listas alineadas con "
          "`case_order`. Es el formato de los estudios de convergencia de malla (GCI). "
          "`CODASingleReader` hereda de `CODAReader` los subsets (`define_subset`…), "
          "`load_vtu_from_stage`, `case_per_idx`, `print_available_cadgroup_ids` y "
          "`plot_state`; están documentados en la pestaña CODA y aquí solo se usa el que "
          "ayuda a elegir el grupo CAD.",
    'en': "CODA_SINGLE is CODA with **one mesh per case**: same files on disk "
          "(`output_<stage>_surface.vtu`, `.dat` monitors, `metadata/cases_metadata.json`), "
          "but every folder in `outputs/` brings its own mesh. So the reader keeps no common "
          "`Coord`: it keeps **one geometry per case**, in lists aligned with `case_order`. "
          "It is the format of mesh-convergence (GCI) studies. `CODASingleReader` inherits "
          "from `CODAReader` the subsets (`define_subset`…), `load_vtu_from_stage`, "
          "`case_per_idx`, `print_available_cadgroup_ids` and `plot_state`; they are "
          "documented in the CODA tab and only the one that helps choose the CAD group is "
          "used here.",
}

DATASETS = [
    {'id': 'sup', 'x': {
        'es': "`GCI/aoa_0.022_m_1.386`: perfil TIFON, supersónico (M = 1,39, α ≈ 0°), 11 mallas "
              "`f0.75` … `f10` (de más fina a más gruesa), las dos etapas terminadas.",
        'en': "`GCI/aoa_0.022_m_1.386`: TIFON aerofoil, supersonic (M = 1.39, α ≈ 0°), 11 meshes "
              "`f0.75` … `f10` (finest to coarsest), both stages finished."}},
    {'id': 'sub', 'x': {
        'es': "`GCI/aoa_3.303_m_0.541`: mismo perfil y mismas 11 mallas, subsónico "
              "(M = 0,54, α = 3,3°).",
        'en': "`GCI/aoa_3.303_m_0.541`: same aerofoil and same 11 meshes, subsonic "
              "(M = 0.54, α = 3.3°)."}},
    {'id': 'gci1', 'x': {
        'es': "`GCI1/aoa_3.303_m_0.541`: un segundo estudio, con 4 mallas preparadas y "
              "todavía sin resultados.",
        'en': "`GCI1/aoa_3.303_m_0.541`: a second study, with 4 meshes set up and no "
              "results yet."}},
]

GCI = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/GCI'"
GCI1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/GCI1'"

CELLS = [
    # ── parse_simulation_dirs ─────────────────────────────────────────────
    {'t': 'method', 'name': 'parse_simulation_dirs', 'x': {
        'es': "Descubre los casos y su malla. Se ejecuta solo al crear `FRODO`.",
        'en': "Discovers the cases and their mesh. Runs by itself when `FRODO` is built."}},
    {'t': 'md', 'x': {
        'es': "Cada subcarpeta de `outputs/` es **un caso** (aquí, una malla). Se une a su fila de "
              "`df_cases` **por el nombre de la carpeta**, nunca por cercanía numérica. Si la "
              "columna `folder` está desfasada, rehace el nombre con `folder_fmt` y avisa. "
              "Por caso anota las etapas escritas y la malla: primero la ruta de `mesh_map`, "
              "luego la copia dentro de la carpeta, luego cualquier `.msh` que encuentre. "
              "`df_state` sale **ordenado por `case_idx`**, no por nombre (`f10` va al final, "
              "no entre `f1` y `f1.5`).",
        'en': "Every subfolder of `outputs/` is **one case** (here, one mesh). It is joined to "
              "its `df_cases` row **by folder name**, never by numerical closeness. If the "
              "`folder` column is stale, it rebuilds the name with `folder_fmt` and warns. "
              "Per case it records the stages written and the mesh: first the `mesh_map` path, "
              "then the copy inside the folder, then any `.msh` it finds. `df_state` comes out "
              "**ordered by `case_idx`**, not by name (`f10` goes last, not between `f1` and "
              "`f1.5`)."}},
    {'t': 'flow',
     'in': ['outputs/<carpeta>/output_<s>_*.vtu', 'metadata/cases_metadata.json (df_cases, mesh_map)'],
     'op': 'parse_simulation_dirs()',
     'out': ['df_state  (una fila por malla)', "sim_metadata[carpeta]['mesh_info']"]},
    {'t': 'code', 'ds': 'sup', 'x':
        "import warnings\n"
        "from FotR import FRODO\n\n"
        f"GCI = {GCI}\n"
        "with warnings.catch_warnings(record=True) as avisos:\n"
        "    warnings.simplefilter('always')\n"
        "    sup = FRODO(root_dir=f'{GCI}/aoa_0.022_m_1.386', format='CODA_SINGLE')\n"
        "print(sup.df_state[['case_idx', 'folder', 'mesh', 'mesh_file', 'stage']].to_string(index=False))\n"
        "for a in avisos:\n"
        "    print('\\nWARNING:', str(a.message)[:150], '…')"},
    {'t': 'md', 'x': {
        'es': "`stage = 2`: las dos etapas escritas en las 11 mallas. El aviso es real: el "
              "`cases_metadata.json` dice `f1.0`, `f2.0`… y en disco las carpetas se llaman `f1`, "
              "`f2`… El reader las une igual (con `folder_fmt = 'f{mesh:g}'`) y corrige la "
              "columna en memoria, sin tocar el fichero. De dónde salió la malla de cada caso:",
        'en': "`stage = 2`: both stages written on all 11 meshes. The warning is real: "
              "`cases_metadata.json` says `f1.0`, `f2.0`… and on disk the folders are `f1`, "
              "`f2`… The reader joins them anyway (with `folder_fmt = 'f{mesh:g}'`) and fixes "
              "the column in memory, without touching the file. Where each case's mesh came "
              "from:"}},
    {'t': 'code', 'ds': 'sup', 'x':
        "for case in ('f0.75', 'f1', 'f10'):\n"
        "    info = sup.sim_metadata[case]['mesh_info']\n"
        "    print(f\"{case:6s} {info['source']:9s} {info['file']}\")\n"
        "print(sorted(sup.metadata['mesh_map'])[-4:])"},
    {'t': 'md', 'x': {
        'es': "Las claves de `mesh_map` también tienen el nombre antiguo (`f1.0`, `f10.0`…), así "
              "que para esas carpetas la ruta declarada no se encuentra y el reader cae al `.msh` "
              "copiado dentro de la carpeta (`scan`). El resultado es el mismo fichero. El "
              "segundo estudio, `GCI1`, está preparado pero sin correr: el reader lo dice con "
              "`stage = 0`, sin fallar.",
        'en': "The `mesh_map` keys also carry the old name (`f1.0`, `f10.0`…), so for those "
              "folders the declared path is not found and the reader falls back to the `.msh` "
              "copied inside the folder (`scan`). The result is the same file. The second "
              "study, `GCI1`, is set up but not run: the reader says so with `stage = 0`, "
              "without failing."}},
    {'t': 'code', 'ds': 'gci1', 'x':
        f"GCI1 = {GCI1}\n"
        "pend = FRODO(root_dir=f'{GCI1}/aoa_3.303_m_0.541', format='CODA_SINGLE')\n"
        "print(pend.df_state[['case_idx', 'folder', 'mesh', 'stage']].to_string(index=False))"},

    # ── print_available_cadgroup_ids (inherited) ─────────────────────────
    {'t': 'method', 'name': 'print_available_cadgroup_ids', 'x': {
        'es': "(Heredado de CODA.) Qué grupos CAD y qué variables trae cada `.vtu`.",
        'en': "(Inherited from CODA.) Which CAD groups and variables each `.vtu` holds."}},
    {'t': 'md', 'x': {
        'es': "Antes de extraer hay que elegir el grupo (`CADGroupID`). Este método abre el "
              "`.vtu` de una etapa en todos los casos y agrupa los que coinciden.",
        'en': "Before extracting, a group (`CADGroupID`) must be chosen. This method opens the "
              "`.vtu` of one stage in every case and groups those that match."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "sub = FRODO(root_dir=f'{GCI}/aoa_3.303_m_0.541', format='CODA_SINGLE')\n"
        "sub.reader.print_available_cadgroup_ids(1)"},
    {'t': 'md', 'x': {
        'es': "Para saber cuál es la pared del perfil, basta mirar el tamaño de cada grupo en la "
              "malla más gruesa: el 3 es el único que cabe en la cuerda (|x| < 0,18 m).",
        'en': "To find the aerofoil wall, look at the size of each group on the coarsest mesh: "
              "group 3 is the only one that fits within the chord (|x| < 0.18 m)."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "import numpy as np\n"
        "vtu = sub.reader.load_vtu_from_stage('f10', 1, 'surface')\n"
        "ids = np.asarray(vtu.cell_data['CADGroupID'])\n"
        "for gid in (1, 2, 3):\n"
        "    pts = np.asarray(vtu.extract_cells(ids == gid).points)\n"
        "    print(gid, (ids == gid).sum(), 'celdas | x en', pts[:, 0].min().round(3), pts[:, 0].max().round(3))"},

    # ── resolve_sort_fn ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'resolve_sort_fn', 'x': {
        'es': "Traduce el nombre de un método de ordenación a su función.",
        'en': "Turns the name of a sorting method into its function."}},
    {'t': 'md', 'x': {
        'es': "Cada caso se guarda con sus celdas **ordenadas**, para que el orden no dependa de "
              "cómo las escribió el solver. `method_to_sort` admite cuatro métodos de "
              "`SAM.Weapons`; un nombre desconocido es un error claro.",
        'en': "Every case is stored with its cells **sorted**, so the order does not depend on "
              "how the solver wrote them. `method_to_sort` accepts four `SAM.Weapons` methods; "
              "an unknown name is a clear error."}},
    {'t': 'flow', 'in': ["'lexsort' | 'centroid' | 'kdtree' | 'convex_hull'"],
     'op': 'resolve_sort_fn(method_to_sort)', 'out': ['función sort_fn(points) → (ordenados, idx)']},
    {'t': 'code', 'ds': 'sup', 'x':
        "from FotR.characters.readers.coda_single import CODASingleReader\n"
        "for name in CODASingleReader.SORT_FUNCTIONS:\n"
        "    print(f'{name:12s} ->', CODASingleReader.resolve_sort_fn(name).__name__)\n"
        "try:\n"
        "    CODASingleReader.resolve_sort_fn('random')\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},

    # ── read_case_geometry ────────────────────────────────────────────────
    {'t': 'method', 'name': 'read_case_geometry', 'x': {
        'es': "La geometría de un caso y una etapa, ya ordenada.",
        'en': "The geometry of one case and one stage, already sorted."}},
    {'t': 'md', 'x': {
        'es': "Abre el `.vtu`, se queda con las celdas de los `CADGroupID` pedidos y devuelve "
              "centroides (`Coord`), nodos (`NodeCoord`), conectividad (`Conec`, renumerada al "
              "orden nuevo) y las permutaciones `idx` / `idx_nodes`. Es la única función que "
              "saca geometría de un `.vtu`: la usan `extract_inputs` y los sets cuando tienen "
              "que releer un caso.",
        'en': "Opens the `.vtu`, keeps the cells of the requested `CADGroupID` values and "
              "returns centroids (`Coord`), nodes (`NodeCoord`), connectivity (`Conec`, "
              "renumbered to the new order) and the permutations `idx` / `idx_nodes`. It is the "
              "only function that takes geometry out of a `.vtu`: `extract_inputs` and the "
              "sets use it when they need to re-read a case."}},
    {'t': 'flow', 'in': ['outputs/<caso>/output_<s>_surface.vtu', 'ids_to_combine = (3,)'],
     'op': 'read_case_geometry(caso, stage, ids)',
     'out': ['Coord · NodeCoord · Conec · eltype', 'idx · idx_nodes (permutaciones)']},
    {'t': 'code', 'ds': 'sup', 'x':
        "geo = sup.reader.read_case_geometry('f10', 1, (3,))\n"
        "for k, v in geo.items():\n"
        "    print(f'{k:10s}', v.shape)\n"
        "print('y de los centroides:', np.unique(geo['Coord'][:, 1]),\n"
        "      '| y de los nodos:', np.unique(geo['NodeCoord'][:, 1]))"},
    {'t': 'md', 'x': {
        'es': "La pared es una tira de **una celda de ancho**: cuadriláteros con nodos en y = 0 "
              "e y = 1 y centroide en y = 0,5 (malla 2D extruida). Con `lexsort` las celdas "
              "quedan ordenadas por x, de borde de ataque a borde de salida, mezclando extradós "
              "e intradós (eje z muy exagerado en la figura):",
        'en': "The wall is a strip **one cell wide**: quadrilaterals with nodes at y = 0 and "
              "y = 1 and centroid at y = 0.5 (extruded 2D mesh). With `lexsort` the cells are "
              "ordered by x, leading edge to trailing edge, mixing upper and lower sides (z "
              "axis heavily exaggerated in the figure):"}},
    {'t': 'code', 'ds': 'sup', 'x':
        "import matplotlib.pyplot as plt\n"
        "xyz = geo['Coord']\n"
        "fig, ax = plt.subplots(figsize=(7.5, 2.6))\n"
        "sc = ax.scatter(xyz[:, 0], xyz[:, 2], c=np.arange(len(xyz)), s=4, cmap='viridis')\n"
        "fig.colorbar(sc, label='fila en Coord')\n"
        "ax.set(xlabel='x [m]', ylabel='z [m]', title='f10, grupo 3: centroides en orden lexsort')"},

    # ── read_case_vars ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'read_case_vars', 'x': {
        'es': "Las variables de celda de un caso y una etapa, en el mismo orden que su geometría.",
        'en': "The cell variables of one case and one stage, in the same order as its geometry."}},
    {'t': 'md', 'x': {
        'es': "Recibe la permutación `idx` de `read_case_geometry` y la aplica a cada variable. "
              "Una variable pedida que no existe **no aparece** en el resultado (no se rellena "
              "con `None`): decide quien llama.",
        'en': "Takes the permutation `idx` from `read_case_geometry` and applies it to every "
              "variable. A requested variable that does not exist **is absent** from the "
              "result (it is not filled with `None`): the caller decides."}},
    {'t': 'flow', 'in': ['output_<s>_surface.vtu', "sorter = geo['idx']"],
     'op': 'read_case_vars(caso, stage, ids, sorter, var_names)',
     'out': ['{variable: array (n_celdas,)}']},
    {'t': 'code', 'ds': 'sup', 'x':
        "v = sup.reader.read_case_vars('f10', 1, (3,), geo['idx'],\n"
        "                              var_names=['BoundaryValues_CoefPressure', 'no_existe'])\n"
        "print({k: a.shape for k, a in v.items()})"},
    {'t': 'md', 'x': {
        'es': "Con geometría y variables del mismo caso se dibuja directamente el Cp sobre la "
              "cuerda. Aquí la malla más fina y la más gruesa del caso supersónico, cada una con "
              "su número de celdas y sin malla común: la gruesa da la misma tendencia, con más "
              "ruido.",
        'en': "With geometry and variables of the same case, Cp along the chord can be drawn "
              "directly. Here the finest and the coarsest mesh of the supersonic case, each with "
              "its own cell count and no common mesh: the coarse one gives the same trend, "
              "noisier."}},
    {'t': 'code', 'ds': 'sup', 'x':
        "CP = 'BoundaryValues_CoefPressure'\n"
        "fig, ax = plt.subplots(figsize=(7.5, 3.2))\n"
        "for case, style in (('f0.75', '-'), ('f10', 'o')):\n"
        "    g = sup.reader.read_case_geometry(case, 1, (3,))\n"
        "    cp = sup.reader.read_case_vars(case, 1, (3,), g['idx'], var_names=[CP])[CP]\n"
        "    upper = g['Coord'][:, 2] > 0\n"
        "    ax.plot(g['Coord'][upper, 0], cp[upper], style, ms=2, lw=1,\n"
        "            label=f'{case} ({len(cp)} celdas, extradós)')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x [m]', ylabel='Cp', title='M = 1.39: Cp en el extradós')\n"
        "ax.legend(fontsize=8)"},

    # ── extract_inputs ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_inputs', 'x': {
        'es': "Monta el grupo de `data_dict` con la geometría de cada caso.",
        'en': "Builds the `data_dict` group with the geometry of each case."}},
    {'t': 'md', 'x': {
        'es': "Misma firma que en CODA, pero `Coord`, `NodeCoord`, `Conec`, `eltype`, "
              "`idx_sort`… son **listas**, una entrada por caso en el orden de `case_order`. "
              "`FlCc` sí es una matriz `(n_casos, n_design_vars)`. Lee las etapas que el caso "
              "**tiene en disco**: un caso sin ninguna se salta y queda en "
              "`reader.skipped_cases`. Un caso solo entra si se lee entero, así que `Coord[i]` "
              "siempre es de `case_order[i]`.",
        'en': "Same signature as CODA, but `Coord`, `NodeCoord`, `Conec`, `eltype`, "
              "`idx_sort`… are **lists**, one entry per case in `case_order` order. `FlCc` is a "
              "matrix `(n_cases, n_design_vars)`. It reads the stages the case **has on disk**: "
              "a case with none is skipped and listed in `reader.skipped_cases`. A case only "
              "goes in if it is read whole, so `Coord[i]` always belongs to `case_order[i]`."}},
    {'t': 'flow', 'in': ['un .vtu por caso y etapa', 'id_groups = (3,)'],
     'op': 'extract_inputs(id_groups, vtu_type, method_to_sort, cases_idx)',
     'out': ["data_dict['CADGroup_3']", 'listas por caso: Coord · NodeCoord · Conec · idx_sort',
             'FlCc (n_casos, 3) · case_order · mesh_files']},
    {'t': 'code', 'ds': 'sub', 'x':
        "sub.extract_inputs(id_groups=(3,))\n"
        "g = sub.data_dict['CADGroup_3']\n"
        "print(type(g['Coord']).__name__, len(g['Coord']), '| FlCc', g['FlCc'].shape)\n"
        "for i, case in enumerate(g['case_order']):\n"
        "    print(f\"{case:6s} f={g['FlCc'][i, 2]:<5g} {g['Coord'][i].shape[0]:5d} celdas  \"\n"
        "          f\"{g['NodeCoord'][i].shape[0]:5d} nodos  etapas {g['stages_available'][i]}\")\n"
        "print('saltados:', sub.reader.skipped_cases['CADGroup_3'])"},
    {'t': 'md', 'x': {
        'es': "De `f10` a `f0.75` la pared pasa de 1029 a 8181 celdas, pero no en proporción a "
              "`f`: `f0.95` y `f1` tienen las mismas 6499. Eso pesará en el GCI (pestaña stats), "
              "que por eso usa el número de celdas y no `f` como tamaño de malla.",
        'en': "From `f10` to `f0.75` the wall goes from 1029 to 8181 cells, but not in "
              "proportion to `f`: `f0.95` and `f1` have the same 6499. That will matter in the "
              "GCI (stats tab), which is why it uses the cell count, not `f`, as mesh size."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "n_cells = [c.shape[0] for c in g['Coord']]\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "ax.loglog(g['FlCc'][:, 2], n_cells, 'o-')\n"
        "for f, n, case in zip(g['FlCc'][:, 2], n_cells, g['case_order']):\n"
        "    if case not in ('f0.8', 'f0.85', 'f0.9'):\n"
        "        off = (-14, -13) if case == 'f0.95' else (4, 4)\n"
        "        ax.annotate(case, (f, n), textcoords='offset points', xytext=off, fontsize=8)\n"
        "ax.set(xlabel='factor de malla f', ylabel='celdas en la pared',\n"
        "       title='Una malla por caso: celdas del grupo 3')"},
    {'t': 'md', 'x': {
        'es': "En el estudio sin correr no hay ningún `.vtu`, así que todos los casos se saltan "
              "con su motivo. Y un detalle de la firma: `id_groups` tiene que ser una tupla; con "
              "un entero suelto falla, aunque la anotación diga `int`.",
        'en': "In the study that has not run there is no `.vtu`, so every case is skipped with "
              "its reason. And a signature detail: `id_groups` must be a tuple; a bare integer "
              "fails, although the annotation says `int`."}},
    {'t': 'code', 'ds': 'gci1', 'x':
        "pend.extract_inputs(id_groups=(3,))\n"
        "print(pend.data_dict['CADGroup_3']['case_order'])\n"
        "print(pend.reader.skipped_cases['CADGroup_3'][:2], '…')\n"
        "try:\n"
        "    pend.extract_inputs(id_groups=3)\n"
        "except TypeError as err:\n"
        "    print('TypeError:', err)"},

    # ── extract_outputs ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_outputs', 'x': {
        'es': "Lee las variables de una etapa, una lista por variable con un array por caso.",
        'en': "Reads the variables of one stage, one list per variable with one array per case."}},
    {'t': 'md', 'x': {
        'es': "Necesita `extract_inputs` antes (usa sus `idx_sort`). Guarda "
              "`Vars[str(stage)][variable]` como lista alineada con `case_order`: "
              "`(n_celdas_i,)` para escalares. Un caso sin esa etapa guarda `None` y avisa; si "
              "**ningún** caso la tiene, es un `ValueError`. `var_name_excluded` quita las "
              "columnas de contabilidad (`GlobalNumber`, `CADGroupID`).",
        'en': "Needs `extract_inputs` first (it uses its `idx_sort`). It stores "
              "`Vars[str(stage)][variable]` as a list aligned with `case_order`: "
              "`(n_cells_i,)` for scalars. A case without that stage stores `None` and warns; "
              "if **no** case has it, it is a `ValueError`. `var_name_excluded` drops the "
              "bookkeeping columns (`GlobalNumber`, `CADGroupID`)."}},
    {'t': 'flow', 'in': ['output_<stage>_surface.vtu de cada caso', "idx_sort[i][stage]"],
     'op': 'extract_outputs(stage, id_groups, var_name_excluded)',
     'out': ["data_dict['CADGroup_3']['Vars'][str(stage)][var]  (lista por caso)"]},
    {'t': 'code', 'ds': 'sub', 'x':
        "EXCL = ['GlobalNumber', 'CADGroupID']\n"
        "sub.extract_outputs(stage=1, id_groups=(3,), var_name_excluded=EXCL)\n"
        "vars1 = g['Vars']['1']\n"
        "print(list(vars1))\n"
        "print([a.shape[0] for a in vars1[CP]])\n"
        "try:\n"
        "    sub.extract_outputs(stage=2, id_groups=(3,))\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'md', 'x': {
        'es': "Con el caso supersónico extraído igual (solo la malla más fina), se comparan las "
              "dos condiciones: en subsónico, el pico de succión del extradós en el borde de "
              "ataque; en supersónico, compresión en el borde de ataque afilado y expansión "
              "continua hasta el borde de salida, casi igual en las dos caras (α ≈ 0°).",
        'en': "With the supersonic case extracted the same way (finest mesh only), the two "
              "conditions are compared: in subsonic flow, the upper-side suction peak at the "
              "leading edge; in supersonic flow, compression at the sharp leading edge and a "
              "continuous expansion to the trailing edge, almost the same on both sides "
              "(α ≈ 0°)."}},
    {'t': 'code', 'ds': 'sup', 'x':
        "sup.extract_inputs(id_groups=(3,), cases_idx=[0])\n"
        "sup.extract_outputs(stage=1, id_groups=(3,), cases_idx=[0], var_name_excluded=EXCL)\n"
        "fig, axes = plt.subplots(1, 2, figsize=(8, 3), sharey=True)\n"
        "for ax, (name, db) in zip(axes, (('M = 0.54, α = 3.3°', sub), ('M = 1.39, α = 0°', sup))):\n"
        "    grp = db.data_dict['CADGroup_3']\n"
        "    xyz, cp = grp['Coord'][0], grp['Vars']['1'][CP][0]\n"
        "    for side, mask in (('extradós', xyz[:, 2] > 0), ('intradós', xyz[:, 2] <= 0)):\n"
        "        ax.plot(xyz[mask, 0], cp[mask], '.', ms=1.5, label=side)\n"
        "    ax.set(title=f\"{name} ({grp['case_order'][0]})\", xlabel='x [m]')\n"
        "axes[0].set_ylabel('Cp')\n"
        "axes[0].invert_yaxis()\n"
        "axes[0].legend(fontsize=8, markerscale=4)"},
]
