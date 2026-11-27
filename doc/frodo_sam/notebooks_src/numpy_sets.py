KEY = ('formats', 'NUMPY', 'sets')

INTRO = {
    'es': "Una base NUMPY usa **la misma clase de sets que CODA**, `CODASets`: el reader deja "
          "`data_dict` con el esquema de CODA y los métodos no distinguen de dónde vino. Aquí se ve "
          "qué hace cada método **sobre un `.npy` escrito por `save_to_npy`**; la explicación "
          "completa de cada uno está en la pestaña CODA. Ese `.npy` lleva la geometría completa "
          "(celdas, nodos y conectividad), así que los métodos que trabajan con la malla funcionan "
          "igual que en CODA. Solo quedan fuera los que necesitan algo que un `.npy` no guarda: un "
          "grupo de volumen o las carpetas de los casos.",
    'en': "A NUMPY base uses **the same sets class as CODA**, `CODASets`: the reader leaves "
          "`data_dict` with CODA's layout and the methods do not tell where it came from. Here we "
          "see what each method does **on a `.npy` written by `save_to_npy`**; the full "
          "explanation of each one is in the CODA tab. That `.npy` carries the whole geometry "
          "(cells, nodes and connectivity), so the methods that work on the mesh behave as in "
          "CODA. Only those that need something a `.npy` does not keep are left out: a volume "
          "group or the case folders.",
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
              "`rans5` no hay JSON: el reader llama a las variables de diseño `dv_0`, `dv_1`, y "
              "esos son los nombres de las columnas. Con un `metadata/cases_metadata.json` junto "
              "al `.npy` (como en `transonic`) salen los nombres de verdad:",
        'en': "`sol=[0, 5]` picks the variables by position inside `Vars['1']` (Cp and y+). In "
              "`rans5` there is no JSON: the reader calls the design variables `dv_0`, `dv_1`, and "
              "those are the column names. With a `metadata/cases_metadata.json` next to the "
              "`.npy` (as in `transonic`) the real names come out:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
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

    # ── métodos de la malla ───────────────────────────────────────────────
    {'t': 'method', 'name': 'change_order_coord', 'x': {
        'es': "Reordena celdas y nodos de un grupo, con todo lo que va alineado con ellos.",
        'en': "Reorders the cells and nodes of a group, with everything aligned to them."}},
    {'t': 'md', 'x': {
        'es': "El `.npy` trae `NodeCoord`, `Conec`, `pointOrder` e `idx_sort_nodes`, así que se "
              "reordena igual que en CODA. Después del cambio, cada fila de `Conec` sigue "
              "apuntando a los nodos de su celda: rehacer los centroides desde los nodos devuelve "
              "`Coord`.",
        'en': "The `.npy` carries `NodeCoord`, `Conec`, `pointOrder` and `idx_sort_nodes`, so it is "
              "reordered as in CODA. After the change, every `Conec` row still points to the nodes "
              "of its cell: rebuilding the centroids from the nodes gives back `Coord`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "def centroides(g):\n"
        "    C, N = g['Conec'], g['NodeCoord']\n"
        "    w = (C >= 0)[:, :, None]\n"
        "    return (N[np.where(C >= 0, C, 0)] * w).sum(axis=1) / w.sum(axis=1)\n\n"
        "g = npy.data_dict['CADGroup_3']\n"
        "print({k: g[k].shape for k in ('Coord', 'NodeCoord', 'Conec', 'idx_sort_nodes')})\n"
        "npy.sets.change_order_coord(id_group='3', new_order='centroid')\n"
        "print('max |centroide(Conec) - Coord| =', np.abs(centroides(g) - g['Coord']).max())"},

    {'t': 'method', 'name': 'crop_bounding_box', 'x': {
        'es': "Crea un grupo nuevo con las celdas dentro de una caja o una esfera.",
        'en': "Creates a new group with the cells inside a box or a sphere."}},
    {'t': 'md', 'x': {
        'es': "Elige las celdas por `Coord`, se queda con los nodos que usan y renumera `Conec`. "
              "Aquí, el borde de ataque:",
        'en': "It picks the cells by `Coord`, keeps the nodes they use and renumbers `Conec`. "
              "Here, the leading edge:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "npy.sets.crop_bounding_box(id_group='3', bbox=[[-0.2, -0.12], [0, 1], [-0.02, 0.02]],\n"
        "                           new_group_suffix='_ba')\n"
        "ba = npy.data_dict['CADGroup_3_ba']\n"
        "print(len(ba['Coord']), 'celdas,', len(ba['NodeCoord']), 'nodos | Cp', ba['Vars']['1']['BoundaryValues_CoefPressure'].shape)\n"
        "print('max |centroide(Conec) - Coord| =', np.abs(centroides(ba) - ba['Coord']).max())"},
    {'t': 'note', 'x': {
        'es': "Los `.npy` escritos por `save_to_npy` antes del 27/11/2026 no traen los nodos. El "
              "reader los sigue leyendo: `change_order_coord` y `crop_bounding_box` trabajan "
              "entonces solo con las celdas, y `create_pylom_mesh` no está disponible.",
        'en': "`.npy` files written by `save_to_npy` before 27/11/2026 carry no nodes. The reader "
              "still reads them: `change_order_coord` and `crop_bounding_box` then work on the "
              "cells only, and `create_pylom_mesh` is not available."}},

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
        'es': "Escribe un grupo, una o varias etapas y unos casos a `.npy`.",
        'en': "Writes one group, one or more stages and some cases to `.npy`."}},
    {'t': 'md', 'x': {
        'es': "Una base NUMPY se puede volver a guardar, por ejemplo con menos casos. "
              "`idx_sort` conserva todas sus etapas, así que la clave `'1'` de `Vars` sigue siendo "
              "una posición válida. `stage` acepta también una lista o `'all'`.",
        'en': "A NUMPY base can be saved again, for instance with fewer cases. `idx_sort` keeps "
              "every stage, so the `'1'` key of `Vars` is still a valid position. `stage` also "
              "accepts a list or `'all'`."}},
    {'t': 'flow', 'in': ['base NUMPY (12 casos)'], 'op': "save_to_npy(stage=1, case_idx=[0, 5, 11])",
     'out': ['<tmp>/tres.npy', "FRODO(format='NUMPY') de 3 casos"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "npy.sets.save_to_npy(stage=1, id_group='3', filepath=os.path.join(tmp, 'tres'), case_idx=[0, 5, 11])\n"
        "tres = FRODO(root_dir=tmp, format='NUMPY', file='tres.npy')\n"
        "tres.extract_inputs(id_groups='3'); tres.extract_outputs(stage=1, id_groups='3')\n"
        "g3 = tres.data_dict['CADGroup_3']\n"
        "print('FlCc', g3['FlCc'].shape, '| idx_sort', g3['idx_sort'].shape, '| Cp', g3['Vars']['1']['BoundaryValues_CoefPressure'].shape)"},

    {'t': 'method', 'name': 'save_to_h5', 'x': {
        'es': "Guarda todo `data_dict` en un HDF5 comprimido.",
        'en': "Saves the whole `data_dict` to a compressed HDF5."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "import h5py\n"
        "ruta = os.path.join(tmp2, 'transonic.h5')\n"
        "npy2.sets.save_to_h5(ruta, verbose=False)\n"
        "with h5py.File(ruta) as f:\n"
        "    print(list(f), list(f['CADGroup_3']))"},

    {'t': 'method', 'name': 'create_pylom_mesh', 'x': {
        'es': "Convierte la geometría del grupo en un `Mesh` de pyLOM.",
        'en': "Turns the group geometry into a pyLOM `Mesh`."}},
    {'t': 'method', 'name': 'create_NN_pylom', 'x': {
        'es': "Exporta un grupo y una etapa a `pyLOM.Dataset`.",
        'en': "Exports a group and a stage to `pyLOM.Dataset`."}},
    {'t': 'md', 'x': {
        'es': "Los dos necesitan pyLOM (aquí, desde `~/repos/pyLowOrder` en el `PYTHONPATH`). "
              "Funcionan igual que desde CODA; sin `cases_metadata.json`, las variables del "
              "dataset se llaman `dv_0`, `dv_1`.",
        'en': "Both need pyLOM (here, from `~/repos/pyLowOrder` on the `PYTHONPATH`). They work as "
              "from CODA; without `cases_metadata.json`, the dataset variables are called `dv_0`, "
              "`dv_1`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "(malla,) = npy.sets.create_pylom_mesh('3')\n"
        "print('Mesh:', malla.npoints, 'nodos,', malla.ncells, 'celdas')\n"
        "(ds,) = npy.sets.create_NN_pylom('3', stage=1, save_path=tmp)\n"
        "print('Dataset:', sorted(ds.fieldnames), '| variables:', sorted(ds.varnames))\n"
        "print(sorted(f for f in os.listdir(tmp) if f.endswith('.h5')))"},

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
