KEY = ('formats', 'NUMPY', 'sets')

INTRO = {
    'es': "Una base NUMPY usa **la misma clase de sets que CODA**, `CODASets`: el reader deja "
          "`data_dict` con el esquema de CODA y los métodos no distinguen de dónde vino. Aquí solo "
          "se ve qué hace cada método **sobre un `.npy` escrito por `save_to_npy`**; la explicación "
          "completa de cada uno está en la pestaña CODA. Ese `.npy` no lleva los nodos de la malla "
          "(`NodeCoord`, `pointOrder`) y guarda una sola etapa, así que varios métodos fallan sobre "
          "él: se muestra el error real y por qué.",
    'en': "A NUMPY base uses **the same sets class as CODA**, `CODASets`: the reader leaves "
          "`data_dict` with CODA's layout and the methods do not tell where it came from. Here we "
          "only see what each method does **on a `.npy` written by `save_to_npy`**; the full "
          "explanation of each one is in the CODA tab. That `.npy` does not carry the mesh nodes "
          "(`NodeCoord`, `pointOrder`) and stores a single stage, so several methods fail on it: "
          "the real error and its reason are shown.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`, grupo 3, etapa 1, 12 casos (uno de cada 24), pasado a `.npy` en "
              "una carpeta temporal sin `metadata/cases_metadata.json`.",
        'en': "`data_TIFON/rans5`, group 3, stage 1, 12 cases (one every 24), turned into a `.npy` "
              "in a temporary folder without `metadata/cases_metadata.json`."}},
    {'id': 'transonic', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`, grupo 3, etapa 1, 8 casos (uno de cada 10), con "
              "`metadata/cases_metadata.json` junto al `.npy`.",
        'en': "`data_TIFON/rans3_transonic_1`, group 3, stage 1, 8 cases (one every 10), with "
              "`metadata/cases_metadata.json` next to the `.npy`."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
T1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "**Preparación.** Las dos bases NUMPY se fabrican como en la pestaña `reader`: CODA → "
              "`save_to_npy` → carpeta temporal → `FRODO(format='NUMPY')`, y se cargan entradas y "
              "salidas de la etapa 1.",
        'en': "**Setup.** Both NUMPY bases are made as in the `reader` tab: CODA → `save_to_npy` → "
              "temporary folder → `FRODO(format='NUMPY')`, and the inputs and stage-1 outputs are "
              "loaded."}},
    {'t': 'flow', 'in': ['base CODA', 'save_to_npy → <tmp>/<nombre>.npy'],
     'op': "FRODO(root_dir=<tmp>, format='NUMPY', file=…)",
     'out': ["npy.sets  → CODASets", "data_dict['CADGroup_3']"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, json, tempfile\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "from FotR import FRODO\n\n"
        "def a_numpy(base, casos, nombre, con_json):\n"
        "    tmp = tempfile.mkdtemp()\n"
        "    coda = FRODO(root_dir=base, format='CODA')\n"
        "    coda.extract_inputs(id_groups=(3,), cases_idx=casos, vtu_type='surface')\n"
        "    coda.extract_outputs(stage=1, id_groups=(3,), cases_idx=casos, vtu_type='surface',\n"
        "                         var_name_excluded=['GlobalNumber', 'CADGroupID'])\n"
        "    coda.sets.save_to_npy(stage=1, id_group='3', filepath=os.path.join(tmp, nombre))\n"
        "    if con_json:\n"
        "        os.makedirs(os.path.join(tmp, 'metadata'))\n"
        "        with open(os.path.join(tmp, 'metadata', 'cases_metadata.json'), 'w') as fh:\n"
        "            json.dump({'design_vars': coda.metadata['design_vars']}, fh)\n"
        "    db = FRODO(root_dir=tmp, format='NUMPY', file=nombre + '.npy')\n"
        "    db.extract_inputs(id_groups='3')\n"
        "    db.extract_outputs(stage=1, id_groups='3')\n"
        "    return db, tmp\n\n"
        f"npy, tmp = a_numpy({R5}, list(range(0, 280, 24)), 'rans5_g3', con_json=False)\n"
        f"npy2, tmp2 = a_numpy({T1}, list(range(0, 80, 10)), 'transonic_g3', con_json=True)\n"
        "print(type(npy.sets).__name__, npy.sets.db is npy)\n"
        "print('rans5    ', npy.metadata['design_vars'], npy.data_dict['CADGroup_3']['FlCc'].shape)\n"
        "print('transonic', npy2.metadata['design_vars'], npy2.data_dict['CADGroup_3']['FlCc'].shape)"},

    # ── create_jset ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'create_jset', 'x': {
        'es': "Junta coordenadas, `FlCc`, `Aux` y campos en un tensor plano, una fila por (punto, caso).",
        'en': "Joins coordinates, `FlCc`, `Aux` and fields into one flat tensor, one row per (point, case)."}},
    {'t': 'md', 'x': {
        'es': "Cada fila es `[x y z | aoa mach | aux… | variables…]`, así que hay "
              "n_puntos × n_casos filas. El tensor queda en `db.jset` y una tabla con nombres de "
              "columna en `db.df_data`; esos nombres salen de `metadata['design_vars']`. La figura "
              "dibuja solo columnas de esa tabla: cada caso es una nube de puntos con su propio mach.",
        'en': "Every row is `[x y z | aoa mach | aux… | variables…]`, so there are "
              "n_points × n_cases rows. The tensor is kept in `db.jset` and a table with column "
              "names in `db.df_data`; those names come from `metadata['design_vars']`. The figure "
              "draws only columns of that table: every case is a cloud of points with its own mach."}},
    {'t': 'flow', 'in': ["Coord (n_pt, 3)", "FlCc (n_casos, n_dv)", "Aux", "Vars[stage]"],
     'op': "create_jset(stage, id_group, sol, idx_flcc)",
     'out': ["tensor (n_pt·n_casos, n_col)", "db.jset · db.df_data"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        "res = npy2.sets.create_jset(stage='1', id_group='3', sol=[0, 5])\n"
        "print(tuple(res['tensor'].shape), res['info'], sorted(res))\n"
        "print(npy2.df_data.round(4).head(3).to_string())\n\n"
        "df = npy2.df_data\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "sc = ax.scatter(df.x, df.BoundaryValues_CoefPressure, c=df.mach, s=0.3, cmap='viridis')\n"
        "fig.colorbar(sc, label='mach (columna del tensor)')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x (columna del tensor)', ylabel='Cp', title=f'df_data: {len(df)} filas = 7999 puntos × 8 casos')"},
    {'t': 'md', 'x': {
        'es': "`sol=[0, 5]` elige las variables por posición dentro de `Vars['1']` (Cp e y+). En "
              "`rans5` no hay JSON y `metadata['design_vars']` es `None`: el tensor se construye, pero "
              "al poner nombres a las columnas falla. Basta con darle los nombres:",
        'en': "`sol=[0, 5]` picks the variables by position inside `Vars['1']` (Cp and y+). In "
              "`rans5` there is no JSON and `metadata['design_vars']` is `None`: the tensor is built, "
              "but naming the columns fails. Giving it the names is enough:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    npy.sets.create_jset(stage='1', id_group='3')\n"
        "except TypeError as err:\n"
        "    print('TypeError:', err)\n\n"
        "npy.metadata['design_vars'] = ['aoa', 'mach']\n"
        "res = npy.sets.create_jset(stage='1', id_group='3', idx_flcc=[0, 3])\n"
        "print(tuple(res['tensor'].shape), list(npy.df_data.columns))"},

    # ── add_to_data_dict ──────────────────────────────────────────────────
    {'t': 'method', 'name': 'add_to_data_dict', 'x': {
        'es': "Guarda un array auxiliar en `data_dict['CADGroup_<id>']['Aux']`.",
        'en': "Stores an auxiliary array in `data_dict['CADGroup_<id>']['Aux']`."}},
    {'t': 'md', 'x': {
        'es': "Es la forma de añadir una entrada extra al tensor (normales, distancia a pared…). "
              "`create_jset` la corta con `[:, idx_flcc]`, así que necesita forma "
              "`(n_puntos, n_casos)`. Aquí, la distancia de cada celda al borde de ataque, repetida "
              "para cada caso:",
        'en': "It is the way to add an extra input to the tensor (normals, wall distance…). "
              "`create_jset` cuts it with `[:, idx_flcc]`, so it needs shape `(n_points, n_cases)`. "
              "Here, the distance of each cell to the leading edge, repeated for every case:"}},
    {'t': 'flow', 'in': ['arr', 'id_group', 'array_name'], 'op': 'add_to_data_dict()',
     'out': ["data_dict['CADGroup_<id>']['Aux'][array_name]"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        "g2 = npy2.data_dict['CADGroup_3']\n"
        "d_ba = g2['Coord'][:, 0] - g2['Coord'][:, 0].min()                  # (n_puntos,)\n"
        "n_casos = g2['FlCc'].shape[0]\n"
        "npy2.sets.add_to_data_dict(np.repeat(d_ba[:, None], n_casos, axis=1), '3', 'd_ba')\n"
        "res = npy2.sets.create_jset(stage='1', id_group='3', sol=0)\n"
        "print({k: v.shape for k, v in g2['Aux'].items()}, '→', list(npy2.df_data.columns))"},
    {'t': 'md', 'x': {
        'es': "El docstring dice que también vale `(n_puntos,)`, pero con un array 1-D "
              "`create_jset` falla al cortarlo por casos:",
        'en': "The docstring says `(n_points,)` is fine too, but with a 1-D array `create_jset` "
              "fails when cutting it by cases:"}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "npy2.sets.add_to_data_dict(d_ba, '3', 'd_ba')                      # 1-D\n"
        "try:\n"
        "    npy2.sets.create_jset(stage='1', id_group='3', sol=0)\n"
        "except IndexError as err:\n"
        "    print('IndexError:', err)\n"
        "del g2['Aux']"},

    # ── métodos que necesitan la malla ────────────────────────────────────
    {'t': 'method', 'name': 'change_order_coord', 'x': {
        'es': "Reordena celdas y nodos de un grupo. Sobre este `.npy`, no funciona.",
        'en': "Reorders the cells and nodes of a group. On this `.npy`, it does not work."}},
    {'t': 'md', 'x': {
        'es': "Ordena a la vez `Coord` y `NodeCoord`, y reindexa `eltype`, `cellOrder`, `pointOrder` "
              "e `idx_sort_nodes`. El `.npy` de `save_to_npy` no trae `NodeCoord` (queda `None`), "
              "así que el primer paso ya falla:",
        'en': "It sorts `Coord` and `NodeCoord` together, and reindexes `eltype`, `cellOrder`, "
              "`pointOrder` and `idx_sort_nodes`. The `save_to_npy` `.npy` carries no `NodeCoord` "
              "(it stays `None`), so the first step already fails:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print('NodeCoord:', npy.data_dict['CADGroup_3']['NodeCoord'])\n"
        "try:\n"
        "    npy.sets.change_order_coord(id_group='3', new_order='lexsort')\n"
        "except AttributeError as err:\n"
        "    print('AttributeError:', err)"},

    {'t': 'method', 'name': 'crop_bounding_box', 'x': {
        'es': "Crea un grupo nuevo con las celdas dentro de una caja o una esfera. Necesita los nodos.",
        'en': "Creates a new group with the cells inside a box or a sphere. Needs the nodes."}},
    {'t': 'md', 'x': {
        'es': "Selecciona las celdas por `Coord`, pero después renumera la conectividad con "
              "`NodeCoord`, que aquí no existe:",
        'en': "It selects the cells by `Coord`, but then renumbers the connectivity with "
              "`NodeCoord`, which does not exist here:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    npy.sets.crop_bounding_box(id_group='3', bbox=[[-0.2, 0.0], [0, 1], [-0.01, 0.01]])\n"
        "except AttributeError as err:\n"
        "    print('AttributeError:', err)\n"
        "print(list(npy.data_dict))"},

    {'t': 'method', 'name': 'interpolate_vol2surf', 'x': {
        'es': "Pasa variables de un grupo de volumen a uno de superficie. Aquí no hay volumen.",
        'en': "Moves variables from a volume group to a surface group. There is no volume here."}},
    {'t': 'md', 'x': {
        'es': "`save_to_npy` escribe **un** grupo por fichero, y este es la superficie (grupo 3). "
              "Sin un grupo de volumen en `data_dict`, no hay de dónde interpolar. Lo mismo vale "
              "para `interpolate_msh2msh`, que además pide la malla destino como diccionario.",
        'en': "`save_to_npy` writes **one** group per file, and this one is the surface (group 3). "
              "Without a volume group in `data_dict`, there is nothing to interpolate from. The same "
              "holds for `interpolate_msh2msh`, which also asks for the target mesh as a dict."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    npy.sets.interpolate_vol2surf(vol_group='4', surf_group='3', stage='1')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    # ── exportar ──────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'save_to_npy', 'x': {
        'es': "Escribe un grupo y una etapa a `.npy`. Desde una base NUMPY, falla.",
        'en': "Writes one group and one stage to `.npy`. From a NUMPY base, it fails."}},
    {'t': 'md', 'x': {
        'es': "La ida (CODA → `.npy`) es la que se usa en la preparación. La vuelta a escribir una "
              "base que ya es NUMPY no funciona: `save_to_npy` usa la etapa como posición en el "
              "primer eje de `idx_sort`, y el fichero guardó la etapa `'1'` con un `idx_sort` de "
              "**una** sola posición (la 0).",
        'en': "The way there (CODA → `.npy`) is the one used in the setup. Writing again a base "
              "that is already NUMPY does not work: `save_to_npy` uses the stage as a position on "
              "the first axis of `idx_sort`, and the file kept stage `'1'` with an `idx_sort` of "
              "**one** single position (0)."}},
    {'t': 'flow', 'in': ["Vars['1']", 'idx_sort (1, n_casos, n_pt)'],
     'op': "save_to_npy(stage=1, …)", 'out': ['IndexError: etapa 1 fuera de rango']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(list(npy.data_dict['CADGroup_3']['Vars']), npy.data_dict['CADGroup_3']['idx_sort'].shape)\n"
        "try:\n"
        "    npy.sets.save_to_npy(stage=1, id_group='3', filepath=os.path.join(tmp, 'otra_vez'))\n"
        "except IndexError as err:\n"
        "    print('IndexError:', err)"},
    {'t': 'md', 'x': {
        'es': "Y aunque la etapa fuera la 0, `eltype` tiene ya forma `(n_casos, n_puntos)` y "
              "`save_to_npy` lo indexa como si fuera `(n_puntos,)`: también fallaría (se comprueba "
              "en la pestaña `stats`, con una base de dos etapas).",
        'en': "And even if the stage were 0, `eltype` already has shape `(n_cases, n_points)` and "
              "`save_to_npy` indexes it as if it were `(n_points,)`: it would fail too (checked in "
              "the `stats` tab, with a two-stage base)."}},

    {'t': 'method', 'name': 'save_to_h5', 'x': {
        'es': "Guarda todo `data_dict` en un HDF5 comprimido. Necesita `NodeCoord`.",
        'en': "Saves the whole `data_dict` to a compressed HDF5. Needs `NodeCoord`."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "try:\n"
        "    npy2.sets.save_to_h5(os.path.join(tmp2, 'transonic.h5'), verbose=False)\n"
        "except TypeError as err:\n"
        "    print('TypeError:', err)\n"
        "print(sorted(os.listdir(tmp2)))"},
    {'t': 'md', 'x': {
        'es': "Escribe `Coord` y luego `NodeCoord` sin comprobar si existe; h5py no acepta `None`. "
              "El fichero queda creado, a medias, en la carpeta temporal.",
        'en': "It writes `Coord` and then `NodeCoord` without checking whether it exists; h5py does "
              "not accept `None`. The file is left created, half-written, in the temporary folder."}},

    {'t': 'method', 'name': 'create_NN_pylom', 'x': {
        'es': "Exporta un grupo a `pyLOM.Dataset`. Necesita pyLOM y, en NUMPY, falla.",
        'en': "Exports a group to `pyLOM.Dataset`. Needs pyLOM and, in NUMPY, fails."}},
    {'t': 'md', 'x': {
        'es': "Usa `metadata['design_vars']` como variables del dataset (en `rans5` ya se las "
              "dimos) y pasa `cellOrder` a pyLOM como orden de los puntos, `(n_puntos,)`. El `cellOrder` "
              "de este `.npy` tiene un eje de casos y pyLOM no lo puede escribir. `create_pylom_mesh` también espera otra forma "
              "de `Conec`. El uso normal de ambos, desde CODA, está en la pestaña CODA.",
        'en': "It uses `metadata['design_vars']` as the dataset variables (already given in "
              "`rans5`) and hands `cellOrder` to pyLOM as the point order, `(n_points,)`. This "
              "`.npy`'s `cellOrder` has a case axis and pyLOM cannot write it. `create_pylom_mesh` also expects another `Conec` "
              "shape. The normal use of both, from CODA, is in the CODA tab."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "for metodo, kw in (('create_NN_pylom', dict(id_groups=3, stage=1, save_path=tmp)),\n"
        "                   ('create_pylom_mesh', dict(id_groups=3))):\n"
        "    try:\n"
        "        getattr(npy.sets, metodo)(**kw)\n"
        "    except Exception as err:\n"
        "        print(f'{metodo}: {type(err).__name__}: {err}')"},

    {'t': 'method', 'name': 'plot_wall_integrals', 'x': {
        'es': "Dibuja los monitores de integrales de pared. NUMPY no tiene monitores.",
        'en': "Plots the wall-integral monitors. NUMPY has no monitors."}},
    {'t': 'md', 'x': {
        'es': "Lee los `*_monitors_wall_boundary_integrals.dat` de las carpetas de cada caso, que "
              "el `.npy` no tiene. Además resuelve los casos con la firma del reader de CODA: en "
              "NUMPY el primer argumento es el grupo, así que el error confunde la lista de casos "
              "con un grupo.",
        'en': "It reads the `*_monitors_wall_boundary_integrals.dat` files from the folder of each "
              "case, which the `.npy` does not have. It also resolves the cases with the CODA "
              "reader's signature: in NUMPY the first argument is the group, so the error mistakes "
              "the case list for a group."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    npy.sets.plot_wall_integrals(cases_idx=[0])\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    # ── remove_data · summary ─────────────────────────────────────────────
    {'t': 'method', 'name': 'summary', 'x': {
        'es': "Resumen corto de la clase y los grupos cargados.",
        'en': "Short summary of the class and the loaded groups."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "print(npy2.sets.summary())"},

    {'t': 'method', 'name': 'remove_data', 'x': {
        'es': "Borra una etapa de un grupo, o el grupo entero.",
        'en': "Deletes one stage of a group, or the whole group."}},
    {'t': 'flow', 'in': ['id_group', 'stage (opcional)'], 'op': 'remove_data()',
     'out': ["sin Vars[stage]  ·  o sin CADGroup_<id>"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        "npy2.sets.remove_data('3', stage='1')\n"
        "print(list(npy2.data_dict['CADGroup_3']['Vars']))\n"
        "npy2.sets.remove_data('3')\n"
        "print(list(npy2.data_dict))\n"
        "try:\n"
        "    npy2.sets.remove_data('3')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},
    {'t': 'note', 'x': {
        'es': "Solo toca `data_dict` en memoria: el `.npy` sigue igual y basta otro "
              "`extract_inputs` / `extract_outputs` para recuperar lo borrado. `add_aux` (heredado de "
              "`BaseSets`) escribe en `data_dict['aux']`, fuera de los grupos, y los métodos de "
              "`CODASets` no lo leen: en NUMPY se usa `add_to_data_dict`.",
        'en': "It only touches the in-memory `data_dict`: the `.npy` stays the same and another "
              "`extract_inputs` / `extract_outputs` brings back what was deleted. `add_aux` "
              "(inherited from `BaseSets`) writes into `data_dict['aux']`, outside the groups, and "
              "`CODASets` methods do not read it: in NUMPY, use `add_to_data_dict`."}},
]
