KEY = ('formats', 'NUMPY', 'reader')

INTRO = {
    'es': "El formato NUMPY es un `.npy` con un diccionario que ya tiene la forma de un grupo "
          "CODA: `Coord`, `FlCc`, `Conec`, `Vars[etapa][variable]`… Lo escribe "
          "`CODASets.save_to_npy` y se vuelve a abrir con `format='NUMPY'`. El reader no recorre "
          "carpetas ni lee `.vtu`: carga el fichero entero al crear `FRODO` y copia sus arrays a "
          "`data_dict` con el mismo esquema que CODA. Por eso los sets y las estadísticas de NUMPY "
          "son las mismas clases que las de CODA (`CODASets`, `CODAStats`).",
    'en': "The NUMPY format is a `.npy` holding a dict already shaped like a CODA group: `Coord`, "
          "`FlCc`, `Conec`, `Vars[stage][variable]`… `CODASets.save_to_npy` writes it and "
          "`format='NUMPY'` opens it again. The reader walks no folders and reads no `.vtu`: it "
          "loads the whole file when `FRODO` is built and copies its arrays into `data_dict` with "
          "the same layout as CODA. That is why NUMPY sets and statistics are the same classes as "
          "CODA's (`CODASets`, `CODAStats`).",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`, grupo 3 (superficie del perfil), etapa 1, 12 de sus 280 casos "
              "(uno de cada 24). El `.npy` se escribe en una carpeta temporal **sin** "
              "`metadata/cases_metadata.json`.",
        'en': "`data_TIFON/rans5`, group 3 (airfoil surface), stage 1, 12 of its 280 cases (one "
              "every 24). The `.npy` is written to a temporary folder **without** "
              "`metadata/cases_metadata.json`."}},
    {'id': 'transonic', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`, grupo 3, etapa 1, 8 de sus 80 casos (uno de cada "
              "10). Su carpeta temporal **sí** lleva `metadata/cases_metadata.json` con los nombres "
              "de las variables de diseño.",
        'en': "`data_TIFON/rans3_transonic_1`, group 3, stage 1, 8 of its 80 cases (one every 10). "
              "Its temporary folder **does** carry `metadata/cases_metadata.json` with the names of "
              "the design variables."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
T1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    # ── round trip CODA → .npy ────────────────────────────────────────────
    {'t': 'md', 'x': {
        'es': "**Antes de empezar: de dónde sale el `.npy`.** Se abre una base CODA, se extraen la "
              "geometría y los campos de un grupo y una etapa, y `save_to_npy` los guarda en un solo "
              "fichero. Ese fichero es todo lo que necesita el formato NUMPY: se puede copiar a otra "
              "máquina sin las carpetas de la simulación.",
        'en': "**Before starting: where the `.npy` comes from.** A CODA base is opened, the geometry "
              "and fields of one group and one stage are extracted, and `save_to_npy` stores them in "
              "a single file. That file is all the NUMPY format needs: it can be copied to another "
              "machine without the simulation folders."}},
    {'t': 'flow',
     'in': ['base CODA (outputs/<caso>/output_<etapa>_surface.vtu)'],
     'op': "extract_inputs · extract_outputs · sets.save_to_npy(stage, id_group, filepath)",
     'out': ["<tmp>/rans5_g3.npy  {'CADGroup_3': {...}}", "FRODO(root_dir=<tmp>, format='NUMPY', file=…)"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, json, tempfile\n"
        "import numpy as np\n"
        "from FotR import FRODO\n\n"
        "tmp = tempfile.mkdtemp()                       # nada se escribe en la base original\n"
        f"coda = FRODO(root_dir={R5}, format='CODA')\n"
        "casos = list(range(0, 280, 24))                # 12 casos\n"
        "coda.extract_inputs(id_groups=(3,), cases_idx=casos, vtu_type='surface')\n"
        "coda.extract_outputs(stage=1, id_groups=(3,), cases_idx=casos, vtu_type='surface',\n"
        "                     var_name_excluded=['GlobalNumber', 'CADGroupID'])\n"
        "coda.sets.save_to_npy(stage=1, id_group='3', filepath=os.path.join(tmp, 'rans5_g3'))\n"
        "print(os.listdir(tmp), round(os.path.getsize(os.path.join(tmp, 'rans5_g3.npy')) / 1e6, 1), 'MB')\n\n"
        "raw = np.load(os.path.join(tmp, 'rans5_g3.npy'), allow_pickle=True).item()\n"
        "print('grupos:', list(raw))\n"
        "for k, v in raw['CADGroup_3'].items():\n"
        "    print(f'  {k:<10}', v.shape if hasattr(v, 'shape') else {s: len(d) for s, d in v.items()})"},
    {'t': 'md', 'x': {
        'es': "Un grupo, `CADGroup_3`, con una sola etapa (`Vars` tiene la clave `'1'` y 6 "
              "variables). Dos detalles del fichero: los campos escalares "
              "se guardan **traspuestos**, `(n_casos, n_puntos)` (el reader los da la vuelta), y "
              "la geometría viaja entera: celdas (`Coord`, `eltype`, `cellOrder`), nodos "
              "(`NodeCoord`, `pointOrder`) y `Conec`. `idx_sort` e `idx_sort_nodes` conservan un "
              "eje por etapa de la base original (aquí dos), aunque solo se guardara la 1.",
        'en': "One group, `CADGroup_3`, with a single stage (`Vars` has key `'1'` and 6 variables). "
              "Two details of the file: scalar fields are stored **transposed**, "
              "`(n_cases, n_points)` (the reader turns them back), and the whole geometry "
              "travels: cells (`Coord`, `eltype`, `cellOrder`), nodes (`NodeCoord`, `pointOrder`) "
              "and `Conec`. `idx_sort` and `idx_sort_nodes` keep one axis per stage of the original "
              "base (two here), although only stage 1 was saved."}},
    {'t': 'md', 'x': {
        'es': "El segundo ejemplo hace lo mismo con otra base y, además, deja junto al `.npy` un "
              "`metadata/cases_metadata.json` con `design_vars`. El reader lo busca en `root_dir` "
              "igual que CODA; enseguida se ve para qué sirve.",
        'en': "The second example does the same with another base and also leaves a "
              "`metadata/cases_metadata.json` with `design_vars` next to the `.npy`. The reader "
              "looks for it in `root_dir` just like CODA; what it is for shows right away."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "tmp2 = tempfile.mkdtemp()\n"
        f"coda2 = FRODO(root_dir={T1}, format='CODA')\n"
        "casos2 = list(range(0, 80, 10))                # 8 casos\n"
        "coda2.extract_inputs(id_groups=(3,), cases_idx=casos2, vtu_type='surface')\n"
        "coda2.extract_outputs(stage=1, id_groups=(3,), cases_idx=casos2, vtu_type='surface',\n"
        "                      var_name_excluded=['GlobalNumber', 'CADGroupID'])\n"
        "coda2.sets.save_to_npy(stage=1, id_group='3', filepath=os.path.join(tmp2, 'transonic_g3'))\n\n"
        "os.makedirs(os.path.join(tmp2, 'metadata'))\n"
        "with open(os.path.join(tmp2, 'metadata', 'cases_metadata.json'), 'w') as fh:\n"
        "    json.dump({'design_vars': coda2.metadata['design_vars'], 'num_stages': 1}, fh)\n"
        "for d, _, files in os.walk(tmp2):\n"
        "    print(os.path.relpath(d, tmp2), files)"},

    # ── parse_simulation_dirs ─────────────────────────────────────────────
    {'t': 'method', 'name': 'parse_simulation_dirs', 'x': {
        'es': "Inventaría los grupos del `.npy` y monta `df_state`. Se ejecuta solo al crear `FRODO`.",
        'en': "Lists the groups in the `.npy` and builds `df_state`. Runs by itself when `FRODO` is built."}},
    {'t': 'md', 'x': {
        'es': "Cada clave de primer nivel del fichero que tenga `FlCc` es un grupo. De `FlCc` saca "
              "el número de casos y de `Vars` las etapas disponibles. `df_state` tiene **una fila "
              "por caso** y grupo; la columna `stage` es el **número** de etapas del grupo, no su "
              "nombre. Si no hay `metadata/cases_metadata.json`, las variables de diseño se llaman "
              "`dv_0`, `dv_1`…",
        'en': "Every top-level key of the file that has `FlCc` is a group. From `FlCc` it takes the "
              "number of cases and from `Vars` the available stages. `df_state` has **one row per "
              "case** and group; the `stage` column is the **number** of stages of the group, not "
              "its name. Without `metadata/cases_metadata.json`, the design variables are called "
              "`dv_0`, `dv_1`…"}},
    {'t': 'flow', 'in': ['<root_dir>/<file>.npy', '<root_dir>/metadata/cases_metadata.json (opcional)'],
     'op': 'parse_simulation_dirs()',
     'out': ['group_index  {grupo: fichero}', 'sim_metadata[grupo]', 'df_state  (una fila por caso)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "npy = FRODO(root_dir=tmp, format='NUMPY', file='rans5_g3.npy')\n"
        "print(type(npy.reader).__name__, '|', type(npy.sets).__name__, '|',\n"
        "      type(npy.stats).__name__, '| residuals:', npy.residuals)\n"
        "print(npy.reader.group_index)\n"
        "print(npy.sim_metadata['CADGroup_3'])\n"
        "print(npy.df_state.round(4).to_string(index=False))"},
    {'t': 'md', 'x': {
        'es': "Los valores de `dv_0` y `dv_1` son los `aoa` y `mach` de la base CODA, pero el "
              "`.npy` no guarda sus nombres. Con el JSON al lado, el mismo reader los nombra bien:",
        'en': "The values of `dv_0` and `dv_1` are the CODA base's `aoa` and `mach`, but the `.npy` "
              "does not keep their names. With the JSON next to it, the same reader names them "
              "properly:"}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "npy2 = FRODO(root_dir=tmp2, format='NUMPY', file='transonic_g3.npy')\n"
        "print(npy2.metadata)\n"
        "print(npy2.df_state.round(4).to_string(index=False))"},

    # ── subsets ───────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'define_subset', 'x': {
        'es': "Pone nombre a un grupo de casos **de un CADGroup** para reutilizarlo.",
        'en': "Names a group of cases **of one CADGroup** to reuse it."}},
    {'t': 'md', 'x': {
        'es': "En NUMPY no hay una tabla global de casos como el `df_cases` de CODA: cada grupo "
              "tiene su propio `FlCc`. Por eso un subset siempre pertenece a un grupo, y sus "
              "índices son posiciones en el `FlCc` del fichero (0 … n_casos−1). Aquí, los casos "
              "supersónicos de `rans5`, elegidos con `df_state`:",
        'en': "NUMPY has no global case table like CODA's `df_cases`: every group has its own "
              "`FlCc`. So a subset always belongs to one group, and its indices are positions in "
              "the file's `FlCc` (0 … n_cases−1). Here, the supersonic cases of `rans5`, picked "
              "with `df_state`:"}},
    {'t': 'flow', 'in': ['id_group', 'nombre', 'cases_idx'], 'op': 'define_subset()',
     'out': ['reader.subsets[CADGroup_<id>][nombre]']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "sup = npy.df_state.query('dv_1 > 1').case_idx.tolist()\n"
        "print(npy.reader.define_subset(id_group='3', name='supersonicos', cases_idx=sup))\n"
        "print(npy.reader.define_subset(id_group=3, name='primeros', cases_idx=range(4)))\n"
        "try:\n"
        "    npy.reader.define_subset(id_group='3', name='primeros', cases_idx=[0])\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'md', 'x': {
        'es': "`id_group` acepta `'3'`, `3` o `'CADGroup_3'`. Repetir un nombre es un error salvo "
              "con `overwrite=True`.",
        'en': "`id_group` accepts `'3'`, `3` or `'CADGroup_3'`. Repeating a name is an error unless "
              "`overwrite=True`."}},

    {'t': 'method', 'name': 'get_subset', 'x': {
        'es': "Devuelve (una copia de) los índices de un subset.",
        'en': "Returns (a copy of) the indices of a subset."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(npy.reader.get_subset('3', 'supersonicos'))\n"
        "try:\n"
        "    npy.reader.get_subset('3', 'transonicos')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    {'t': 'method', 'name': 'list_subsets', 'x': {
        'es': "Lista los subsets de un grupo o de todos.",
        'en': "Lists the subsets of one group or of all of them."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(npy.reader.list_subsets('3'))     # dict nombre → índices\n"
        "print(npy.reader.list_subsets())        # dict grupo → nombre → índices"},

    {'t': 'method', 'name': 'remove_subset', 'x': {
        'es': "Borra un subset de un grupo.",
        'en': "Deletes one subset of a group."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "npy.reader.remove_subset('3', 'primeros')\n"
        "print(npy.reader.list_subsets('3'))"},

    # ── extract_inputs ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_inputs', 'x': {
        'es': "Copia la geometría y `FlCc` de uno o varios grupos a `data_dict`.",
        'en': "Copies the geometry and `FlCc` of one or more groups into `data_dict`."}},
    {'t': 'md', 'x': {
        'es': "No reordena ni filtra celdas: el `.npy` ya está listo. Lo único que hace es elegir "
              "casos (con `cases_idx` **o** con `subset`, nunca los dos) y recortar con esa "
              "elección `FlCc`, `idx_sort` e `idx_sort_nodes`. Las claves que el fichero no trae quedan a `None`.",
        'en': "It neither reorders nor filters cells: the `.npy` is already ready. The only thing it "
              "does is pick cases (with `cases_idx` **or** with `subset`, never both) and cut "
              "`FlCc`, `idx_sort` and `idx_sort_nodes` with that choice. Keys missing from the file are set to `None`."}},
    {'t': 'flow', 'in': ["npy_dict[fichero]['CADGroup_<id>']", 'cases_idx  o  subset'],
     'op': 'extract_inputs(id_groups, …)',
     'out': ["data_dict['CADGroup_<id>']  Coord · FlCc · Conec · idx_sort …",
             "active_cases_idx['CADGroup_<id>']"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "npy.extract_inputs(id_groups='3', subset='supersonicos')\n"
        "g = npy.data_dict['CADGroup_3']\n"
        "for k, v in g.items():\n"
        "    print(f'{k:<15}', None if v is None else v.shape)\n"
        "print(g['FlCc'].round(4).tolist())"},
    {'t': 'md', 'x': {
        'es': "`FlCc`, `idx_sort` e `idx_sort_nodes` tienen ya 4 casos; la geometría es la misma "
              "para todos y no cambia. Mezclar `subset` y `cases_idx` es un error explícito:",
        'en': "`FlCc`, `idx_sort` and `idx_sort_nodes` already have 4 cases; the geometry is the "
              "same for all of them and does not change. Mixing `subset` and `cases_idx` is an "
              "explicit error:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    npy.extract_inputs(id_groups='3', subset='supersonicos', cases_idx=[0, 1])\n"
        "except ValueError as err:\n"
        "    print('ValueError:', str(err)[:95], '…')"},
    {'t': 'md', 'x': {
        'es': "Las dos bases son el mismo perfil con mallas distintas. Está en el plano x–z "
              "(y = 0,5 en todos los puntos). A la izquierda, los centros de celda (`Coord`) de las "
              "dos mallas (eje z ampliado: el perfil es muy fino); a la derecha, cuántas celdas "
              "pone cada malla a lo largo de la cuerda: casi el mismo reparto, casi uniforme.",
        'en': "Both bases are the same airfoil with different meshes. It lies in the x–z plane "
              "(y = 0.5 at every point). Left, the cell centres (`Coord`) of both meshes (z axis "
              "stretched: the airfoil is very thin); right, how many cells each mesh puts along the "
              "chord: nearly the same spread, nearly uniform."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "import matplotlib.pyplot as plt\n"
        "npy2.extract_inputs(id_groups=3)                 # todos los casos del fichero\n"
        "g2 = npy2.data_dict['CADGroup_3']\n"
        "print('rans5', g['Coord'].shape, '| transonic', g2['Coord'].shape, '|', g2['FlCc'].shape)\n\n"
        "print('y únicas:', np.unique(g['Coord'][:, 1]), np.unique(g2['Coord'][:, 1]))\n\n"
        "fig, (a1, a2) = plt.subplots(1, 2, figsize=(8, 3))\n"
        "a1.plot(g['Coord'][:, 0], g['Coord'][:, 2], '.', ms=1, label='rans5')\n"
        "a1.plot(g2['Coord'][:, 0], g2['Coord'][:, 2] - 0.02, '.', ms=1, label='transonic (z − 0.02)')\n"
        "a1.set(xlabel='x', ylabel='z', title='Coord (x, z)')\n"
        "a1.legend(fontsize=7, markerscale=8)\n"
        "bins = np.linspace(-0.175, 0.18, 72)\n"
        "a2.hist(g['Coord'][:, 0], bins=bins, histtype='step', lw=1.5, label='rans5 (8181)')\n"
        "a2.hist(g2['Coord'][:, 0], bins=bins, histtype='step', lw=1.5, label='transonic (7999)')\n"
        "a2.set(xlabel='x', ylabel='celdas por intervalo', title='celdas a lo largo de la cuerda')\n"
        "a2.legend(fontsize=7, loc='lower center')\n"
        "fig.tight_layout()"},

    # ── active_cases_idx ──────────────────────────────────────────────────
    {'t': 'method', 'name': 'active_cases_idx', 'x': {
        'es': "Propiedad: qué casos del fichero eligió el último `extract_inputs` de cada grupo.",
        'en': "Property: which file cases the last `extract_inputs` picked for each group."}},
    {'t': 'md', 'x': {
        'es': "Es la memoria entre `extract_inputs` y `extract_outputs`: el segundo recorta los "
              "campos con estos mismos índices. Está vacía hasta el primer `extract_inputs`.",
        'en': "It is the memory between `extract_inputs` and `extract_outputs`: the latter cuts the "
              "fields with these same indices. It is empty until the first `extract_inputs`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print('rans5    ', npy.active_cases_idx)\n"
        "print('transonic', npy2.active_cases_idx)\n"
        "nuevo = FRODO(root_dir=tmp, format='NUMPY', file='rans5_g3.npy')\n"
        "print('recién abierto', nuevo.reader.active_cases_idx)"},

    # ── extract_outputs ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_outputs', 'x': {
        'es': "Copia las variables de una etapa a `Vars[etapa]`, con los casos de `extract_inputs`.",
        'en': "Copies the variables of one stage into `Vars[stage]`, with the cases of `extract_inputs`."}},
    {'t': 'md', 'x': {
        'es': "Reconoce las dos disposiciones de un escalar: `(n_puntos, n_casos)` y la traspuesta "
              "`(n_casos, n_puntos)` que escribe `save_to_npy`, y siempre deja `(n_puntos, n_casos)` "
              "en `float64`. Los vectores `(n_dim, n_puntos, n_casos)` pasan tal cual. Si el "
              "fichero trae un `Aux`, también lo copia, recortado por los mismos casos.",
        'en': "It recognises both layouts of a scalar: `(n_points, n_cases)` and the transposed "
              "`(n_cases, n_points)` written by `save_to_npy`, and always leaves "
              "`(n_points, n_cases)` as `float64`. Vectors `(n_dim, n_points, n_cases)` pass as "
              "they are. If the file carries an `Aux`, it is copied too, cut by the same cases."}},
    {'t': 'flow', 'in': ["Vars[str(stage)] del fichero", 'active_cases_idx[grupo]'],
     'op': 'extract_outputs(stage, id_groups, var_name_excluded)',
     'out': ["data_dict[grupo]['Vars'][str(stage)][var]  (n_puntos, n_casos)"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "npy.extract_outputs(stage=1, id_groups='3',\n"
        "                    var_name_excluded=['BoundaryValues_CoefSkinFrictionY'])\n"
        "for k, v in g['Vars']['1'].items():\n"
        "    print(f'{k:<44}', v.shape)\n\n"
        "# ida y vuelta: mismos números que la base CODA para los casos elegidos\n"
        "cp_coda = coda.data_dict['CADGroup_3']['Vars']['1']['BoundaryValues_CoefPressure']\n"
        "print('igual que CODA:', np.array_equal(g['Vars']['1']['BoundaryValues_CoefPressure'],\n"
        "                                        cp_coda[:, sup]))"},
    {'t': 'md', 'x': {
        'es': "Pedir una etapa que el fichero no tiene es un `KeyError` que dice cuáles hay "
              "(`save_to_npy` guarda una sola):",
        'en': "Asking for a stage the file does not have is a `KeyError` that lists the available "
              "ones (`save_to_npy` stores only one):"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    npy.extract_outputs(stage=0, id_groups='3')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},
    {'t': 'md', 'x': {
        'es': "Y el resultado: Cp sobre la cuerda (eje y invertido, como es costumbre) para los "
              "casos supersónicos de `rans5` y para tres casos de `rans3_transonic_1`.",
        'en': "And the result: Cp along the chord (inverted y axis, as usual) for the supersonic "
              "cases of `rans5` and for three cases of `rans3_transonic_1`."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "npy2.extract_outputs(stage=1, id_groups=3)\n"
        "cp2 = g2['Vars']['1']['BoundaryValues_CoefPressure']\n"
        "cp = g['Vars']['1']['BoundaryValues_CoefPressure']\n\n"
        "fig, axs = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)\n"
        "for c in range(cp.shape[1]):\n"
        "    aoa, mach = g['FlCc'][c]\n"
        "    axs[0].plot(g['Coord'][:, 0], cp[:, c], '.', ms=1, label=f'M {mach:.2f}, α {aoa:.2f}')\n"
        "for c in (0, 3, 6):\n"
        "    aoa, mach = g2['FlCc'][c]\n"
        "    axs[1].plot(g2['Coord'][:, 0], cp2[:, c], '.', ms=1, label=f'M {mach:.2f}, α {aoa:.2f}')\n"
        "axs[0].set(title='rans5 · subset supersonicos', xlabel='x', ylabel='Cp')\n"
        "axs[1].set(title='rans3_transonic_1', xlabel='x')\n"
        "axs[0].invert_yaxis()\n"
        "for ax in axs:\n"
        "    ax.legend(fontsize=7, markerscale=6)"},
]
