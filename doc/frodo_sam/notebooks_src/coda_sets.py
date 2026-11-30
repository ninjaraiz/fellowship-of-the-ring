KEY = ('formats', 'CODA', 'sets')

INTRO = {
    'es': "Los sets de CODA trabajan sobre `data_dict`, el diccionario que llenan "
          "`extract_inputs` y `extract_outputs`: un grupo CAD por clave, con coordenadas, "
          "condiciones de vuelo (`FlCc`) y variables por stage. Con ellos se reordena, recorta e "
          "interpola ese contenido, se añaden datos propios y se exporta a tensores de "
          "entrenamiento, pyLOM, `.npy` o `.h5`.",
    'en': "CODA sets work on `data_dict`, the dictionary filled by `extract_inputs` and "
          "`extract_outputs`: one CAD group per key, with coordinates, flight conditions "
          "(`FlCc`) and variables per stage. With them that content is reordered, cropped and "
          "interpolated, your own data is added, and it is exported to training tensors, pyLOM, "
          "`.npy` or `.h5`.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: perfil 2D, 280 casos en (`aoa`, `mach`). Aquí solo tres: "
              "M = 1,39, 0,33 y 0,92, todos con `aoa` ≈ 0. Superficie del perfil (grupo CAD 3) y "
              "volumen (grupo 4).",
        'en': "`data_TIFON/rans5`: 2D airfoil, 280 cases in (`aoa`, `mach`). Only three here: "
              "M = 1.39, 0.33 and 0.92, all with `aoa` ≈ 0. Airfoil surface (CAD group 3) and "
              "volume (group 4)."}},
    {'id': 'transonic', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`: el mismo perfil con otra malla. Su caso "
              "`aoa_0.1003_mach_0.9233` también está en rans5: sirve para comprobar una "
              "interpolación entre mallas.",
        'en': "`data_TIFON/rans3_transonic_1`: the same airfoil on another mesh. Its case "
              "`aoa_0.1003_mach_0.9233` is also in rans5: it is used to check an interpolation "
              "between meshes."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
T1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    # ── setup ─────────────────────────────────────────────────────────────
    {'t': 'md', 'x': {
        'es': "**Antes de nada: llenar `data_dict`.** `extract_inputs` lee la geometría de los "
              "`.vtu` (centros de celda en `Coord`, nodos, conectividad, `FlCc`) y "
              "`extract_outputs` añade las variables de un stage en `Vars['<stage>']`, con forma "
              "(puntos, casos), o (3, puntos, casos) si es un vector. Del volumen solo se "
              "guardan presión, densidad y momento, para no cargar 28 campos.",
        'en': "**First of all: fill `data_dict`.** `extract_inputs` reads the geometry from the "
              "`.vtu` files (cell centres in `Coord`, nodes, connectivity, `FlCc`) and "
              "`extract_outputs` adds the variables of one stage in `Vars['<stage>']`, shaped "
              "(points, cases), or (3, points, cases) for a vector. From the volume only "
              "pressure, density and momentum are kept, so as not to load 28 fields."}},
    {'t': 'flow', 'in': ['output_<s>_surface.vtu', 'output_<s>_volume.vtu'],
     'op': 'extract_inputs(id_groups) + extract_outputs(stage, id_groups)',
     'out': ["data_dict['CADGroup_3']  (superficie)", "data_dict['CADGroup_4']  (volumen)"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, tempfile\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "from FotR import FRODO\n\n"
        f"db = FRODO(root_dir={R5}, format='CODA')\n"
        "casos = [0, 2, 3]\n"
        "print(db.df_state.loc[casos, ['folder', 'aoa', 'mach']].to_string())\n\n"
        "db.extract_inputs(id_groups=(3,), cases_idx=casos)\n"
        "for st in (0, 1):\n"
        "    db.extract_outputs(stage=st, id_groups=(3,), cases_idx=casos,\n"
        "        var_name_excluded=['BoundaryValues_CoefSkinFriction' + c for c in 'XYZ'])\n\n"
        "fuera = ['AugState_' + v for v in 'Density EnergyStagnationDensity Momentum SpecificHeatPressure Temperature '\n"
        "         'ThermalConductivity ThermalConductivityEffective TurbulentSANuTildeDensity ViscosityEffective '\n"
        "         'ViscosityMolecular'.split()]\n"
        "fuera += ['AugStateGrad_' + v + 'Gradient' for v in 'Density EnergyStagnationDensity MomentumX MomentumY '\n"
        "          'MomentumZ PressureEffective SpecificHeatPressure Temperature ThermalConductivity '\n"
        "          'TurbulentSANuTildeDensity ViscosityMolecular'.split()]\n"
        "fuera += ['State_EnergyStagnationDensity', 'State_TurbulentSANuTildeDensity']\n"
        "db.extract_inputs(id_groups=(4,), cases_idx=casos, vtu_type='volume')\n"
        "db.extract_outputs(stage=1, id_groups=(4,), cases_idx=casos, vtu_type='volume', var_name_excluded=fuera)\n\n"
        "for k, g in db.data_dict.items():\n"
        "    print(k, '| Coord', g['Coord'].shape, '| FlCc', g['FlCc'].shape, '| stages', list(g['Vars']))\n"
        "    print('   ', list(g['Vars']['1']))"},
    {'t': 'md', 'x': {
        'es': "Así es lo que se ha leído: el coeficiente de presión del stage 1 sobre el perfil "
              "en los tres casos (eje vertical invertido, como se suele dibujar). Las columnas de "
              "`Vars` siguen el orden de `FlCc`.",
        'en': "This is what was read: the stage 1 pressure coefficient on the airfoil for the "
              "three cases (vertical axis inverted, as usual). The columns of `Vars` follow the "
              "order of `FlCc`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "g3 = db.data_dict['CADGroup_3']\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "for j, (aoa, mach) in enumerate(g3['FlCc']):\n"
        "    ax.scatter(g3['Coord'][:, 0], g3['Vars']['1']['BoundaryValues_CoefPressure'][:, j], s=1, label=f'M = {mach:.2f}')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x [m]', ylabel='Cp', title='CADGroup_3, stage 1')\n"
        "ax.legend(markerscale=6)"},

    # ── add_to_data_dict ──────────────────────────────────────────────────
    {'t': 'method', 'name': 'add_to_data_dict', 'x': {
        'es': "Guarda un array propio en el `Aux` de un grupo CAD.",
        'en': "Stores your own array in the `Aux` of a CAD group."}},
    {'t': 'md', 'x': {
        'es': "Sirve para añadir variables que CODA no da (normales, distancia, una coordenada "
              "adimensional…). Se guarda tal cual en `data_dict['CADGroup_<id>']['Aux'][nombre]`, "
              "sin comprobar la forma. `create_jset` lo añade como columna: con forma (puntos, "
              "casos) toma la columna de cada caso, y con forma (puntos,) repite el mismo valor "
              "en todos. Aquí, `x/c` ya repetido para los tres casos.",
        'en': "It adds variables CODA does not give (normals, distance, a dimensionless "
              "coordinate…). It is stored as is in `data_dict['CADGroup_<id>']['Aux'][name]`, "
              "with no shape check. `create_jset` adds it as a column: with shape (points, cases) "
              "it takes each case's column, and with shape (points,) it repeats the same value "
              "for all of them. Here, `x/c` already repeated for the three cases."}},
    {'t': 'flow', 'in': ['np.ndarray (puntos, casos)'], 'op': 'add_to_data_dict(arr, id_group, array_name)',
     'out': ["data_dict['CADGroup_3']['Aux']['x_c']"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "def x_c(g):\n"
        "    x = g['Coord'][:, 0]\n"
        "    return np.repeat(((x - x.min()) / (x.max() - x.min()))[:, None], len(g['FlCc']), axis=1)\n\n"
        "db.sets.add_to_data_dict(x_c(g3), id_group='3', array_name='x_c')\n"
        "print({k: v.shape for k, v in g3['Aux'].items()})"},

    # ── change_order_coord ────────────────────────────────────────────────
    {'t': 'method', 'name': 'change_order_coord', 'x': {
        'es': "Cambia el orden de los puntos de un grupo, y con él el de todas sus variables.",
        'en': "Changes the order of the points of a group, and with it that of all its variables."}},
    {'t': 'md', 'x': {
        'es': "`extract_inputs` ordena los centros de celda con `'lexsort'` (por x, luego y, "
              "luego z). Para un perfil es más natural recorrerlo como una curva cerrada: "
              "`'kdtree'` va de vecino en vecino. También acepta `'centroid'`, `'convex_hull'` o "
              "una permutación propia (lista o array de índices de celda y de nodo). Reordena "
              "`Coord`, `NodeCoord`, `Conec` (filas y números de nodo), `idx_sort`, todas las "
              "`Vars` y los arrays de `Aux`.",
        'en': "`extract_inputs` sorts the cell centres with `'lexsort'` (by x, then y, then z). "
              "For an airfoil it is more natural to walk it as a closed curve: `'kdtree'` goes "
              "from neighbour to neighbour. It also accepts `'centroid'`, `'convex_hull'` or "
              "your own permutation (list or array of cell and node indices). It reorders `Coord`, "
              "`NodeCoord`, `Conec` (rows and node ids), `idx_sort`, every `Vars` entry and the "
              "`Aux` arrays."}},
    {'t': 'flow', 'in': ["Coord ordenado por 'lexsort'"], 'op': "change_order_coord(id_group, 'kdtree')",
     'out': ['Coord, NodeCoord, Conec, idx_sort, Vars, Aux en el orden nuevo']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "x_antes = g3['Coord'][:, 0].copy()\n"
        "cp = g3['Vars']['1']['BoundaryValues_CoefPressure']\n"
        "p100, cp100 = g3['Coord'][100].copy(), float(cp[100, 1])\n\n"
        "db.sets.change_order_coord(id_group='3', new_order='kdtree')\n\n"
        "g3 = db.data_dict['CADGroup_3']\n"
        "i = int(np.where((g3['Coord'] == p100).all(axis=1))[0][0])\n"
        "print('punto 100 antes:', p100.round(4).tolist(), 'Cp =', round(cp100, 6))\n"
        "print('ahora en la posición', i, 'con Cp =', round(float(g3['Vars']['1']['BoundaryValues_CoefPressure'][i, 1]), 6))\n\n"
        "fig, ax = plt.subplots(figsize=(7, 2.8))\n"
        "ax.plot(x_antes, lw=1, label=\"'lexsort'\")\n"
        "ax.plot(g3['Coord'][:, 0], lw=1, label=\"'kdtree'\")\n"
        "ax.set(xlabel='índice del punto', ylabel='x [m]')\n"
        "ax.legend()"},
    {'t': 'md', 'x': {
        'es': "Con `'lexsort'` la x crece sin más, mezclando extradós e intradós; con `'kdtree'` "
              "va del borde de salida al de ataque por una cara y vuelve por la otra (los últimos "
              "puntos saltan: el recorrido no sale perfecto). El punto y su Cp siguen juntos, el "
              "`Aux` `x_c` también, y `Conec` sigue describiendo cada celda. Una permutación "
              "propia puede ser un `np.ndarray`; si no es una permutación válida, da `ValueError`:",
        'en': "With `'lexsort'` x simply grows, mixing upper and lower sides; with `'kdtree'` it "
              "goes from the trailing edge to the leading edge along one side and back along the "
              "other (the last points jump: the path is not perfect). The point and its Cp stay "
              "together, so does the `Aux` `x_c`, and `Conec` still describes every cell. Your own "
              "permutation can be an `np.ndarray`; if it is not a valid permutation, it raises "
              "`ValueError`:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print('Aux x_c alineado con Coord:', np.allclose(g3['Aux']['x_c'], x_c(g3)))\n"
        "C, N = g3['Conec'], g3['NodeCoord']\n"
        "w = (C >= 0)[:, :, None]\n"
        "cen = (N[np.where(C >= 0, C, 0)] * w).sum(axis=1) / w.sum(axis=1)\n"
        "print('max |centroide(Conec) - Coord| =', np.abs(cen - g3['Coord']).max())\n\n"
        "perm, perm_nodos = np.arange(len(g3['Coord'])), np.arange(len(g3['NodeCoord']))\n"
        "db.sets.change_order_coord('3', perm, perm_nodos)   # identidad: no cambia nada\n"
        "print('np.ndarray → sin error')\n"
        "try:\n"
        "    db.sets.change_order_coord('3', perm[:-1], perm_nodos)\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},

    # ── crop_bounding_box ─────────────────────────────────────────────────
    {'t': 'method', 'name': 'crop_bounding_box', 'x': {
        'es': "Crea un grupo nuevo con las celdas dentro de una caja o de una esfera.",
        'en': "Creates a new group with the cells inside a box or a sphere."}},
    {'t': 'md', 'x': {
        'es': "Se da `bbox=[[xmin, xmax], [ymin, ymax], [zmin, zmax]]` o "
              "`radius_center=(radio, centro)`, nunca los dos. Las celdas se eligen por su "
              "centro (`Coord`); el grupo nuevo se llama `CADGroup_<id><sufijo>` y lleva `Coord`, "
              "nodos, conectividad renumerada y todas las `Vars` recortadas (no el `Aux`). En el "
              "volumen funciona:",
        'en': "Give `bbox=[[xmin, xmax], [ymin, ymax], [zmin, zmax]]` or "
              "`radius_center=(radius, centre)`, never both. Cells are chosen by their centre "
              "(`Coord`); the new group is called `CADGroup_<id><suffix>` and carries `Coord`, "
              "nodes, renumbered connectivity and every `Vars` entry cropped (not `Aux`). On the "
              "volume it works:"}},
    {'t': 'flow', 'in': ["CADGroup_4", 'bbox | radius_center'], 'op': 'crop_bounding_box(id_group, bbox, new_group_suffix)',
     'out': ["CADGroup_4_cerca", "CADGroup_4_borde"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "db.sets.crop_bounding_box('4', bbox=[[-0.3, 0.5], [0, 1], [-0.2, 0.2]], new_group_suffix='_cerca')\n"
        "db.sets.crop_bounding_box('4', radius_center=(0.01, [0.1747, 0.5, 0.0]), new_group_suffix='_borde')\n"
        "for k in ('CADGroup_4', 'CADGroup_4_cerca', 'CADGroup_4_borde'):\n"
        "    g = db.data_dict[k]\n"
        "    print(f\"{k:18s} {len(g['Coord']):7d} celdas  p: {g['Vars']['1']['AugState_PressureEffective'].shape}\")\n\n"
        "c = db.data_dict['CADGroup_4_cerca']\n"
        "fig, ax = plt.subplots(figsize=(8, 3.6))\n"
        "p = c['Vars']['1']['AugState_PressureEffective'][:, 2]\n"
        "lo, hi = np.percentile(p, [1, 99])\n"
        "sc = ax.scatter(c['Coord'][:, 0], c['Coord'][:, 2], c=p, s=0.3, cmap='coolwarm', vmin=lo, vmax=hi, rasterized=True)\n"
        "b = db.data_dict['CADGroup_4_borde']['Coord']\n"
        "ax.scatter(b[:, 0], b[:, 2], s=0.3, c='k')\n"
        "fig.colorbar(sc, label='p (stage 1)')\n"
        "ax.set(aspect='equal', xlabel='x [m]', ylabel='z [m]', title='CADGroup_4_cerca, M = 0.92 (negro: _borde)')"},
    {'t': 'md', 'x': {
        'es': "En la superficie funciona igual. Aquí se recorta el borde de ataque del perfil: "
              "el grupo nuevo se queda solo con los nodos que usan sus celdas, y `Conec` se "
              "renumera a esos nodos (el `-1` de relleno, si lo hay, se conserva).",
        'en': "On the surface it works the same. Here the leading edge of the aerofoil is cropped: "
              "the new group keeps only the nodes its cells use, and `Conec` is renumbered to "
              "those nodes (the `-1` padding, if any, is kept)."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "db.sets.crop_bounding_box('3', bbox=[[-0.18, -0.12], [0, 1], [-0.02, 0.02]], new_group_suffix='_ba')\n"
        "ba = db.data_dict['CADGroup_3_ba']\n"
        "for k, g in (('CADGroup_3', g3), ('CADGroup_3_ba', ba)):\n"
        "    print(f\"{k:14s} celdas {len(g['Coord']):5d} | nodos {len(g['NodeCoord']):5d} | Conec máx {g['Conec'].max()}\")"},

    # ── interpolate_vol2surf ──────────────────────────────────────────────
    {'t': 'method', 'name': 'interpolate_vol2surf', 'x': {
        'es': "Lleva variables del volumen a los puntos de una superficie.",
        'en': "Brings volume variables onto the points of a surface."}},
    {'t': 'md', 'x': {
        'es': "La superficie de CODA solo trae `Cp`, fricción e `y+`. Para tener presión o "
              "momento en la pared, este método busca, para cada centro de la superficie, los "
              "`k` centros de volumen más cercanos (KD-tree) y hace una media pesada con 1/d. El "
              "resultado se guarda en la superficie como `<var>_interp`.",
        'en': "CODA's surface only brings `Cp`, friction and `y+`. To have pressure or momentum "
              "at the wall, this method looks, for every surface centre, for the `k` closest "
              "volume centres (KD-tree) and takes a 1/d weighted mean. The result is stored on "
              "the surface as `<var>_interp`."}},
    {'t': 'flow', 'in': ["CADGroup_4  (volumen)", "CADGroup_3  (superficie)"],
     'op': 'interpolate_vol2surf(vol_group, surf_group, stage, vars, k)',
     'out': ["CADGroup_3 Vars[stage]['<var>_interp']"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "db.sets.interpolate_vol2surf(vol_group='4', surf_group='3', stage='1',\n"
        "                             vars=['AugState_PressureEffective', 'State_Momentum'], k=4)\n"
        "print({k: v.shape for k, v in g3['Vars']['1'].items() if k.endswith('_interp')})\n\n"
        "p, cp = g3['Vars']['1']['AugState_PressureEffective_interp'][:, 1], g3['Vars']['1']['BoundaryValues_CoefPressure'][:, 1]\n"
        "print('correlación p_interp – Cp (M = 0.33):', round(float(np.corrcoef(p, cp)[0, 1]), 4))\n"
        "fig, ax = plt.subplots(figsize=(6, 3))\n"
        "ax.scatter(cp, p, s=1)\n"
        "ax.set(xlabel='Cp de la superficie', ylabel='p interpolada del volumen', title='M = 0.33, stage 1')"},
    {'t': 'md', 'x': {
        'es': "Como Cp = (p − p∞)/q∞, la relación debería ser una recta. Casi lo es "
              "(correlación 0,99). La presión interpolada sale de centros de celda de volumen, "
              "que no están sobre la pared, así que no tiene por qué coincidir exactamente.",
        'en': "Since Cp = (p − p∞)/q∞, the relation should be a straight line. It nearly is "
              "(correlation 0.99). The interpolated pressure comes from volume cell centres, "
              "which are not on the wall, so it need not match exactly."}},

    # ── interpolate_msh2msh ───────────────────────────────────────────────
    {'t': 'method', 'name': 'interpolate_msh2msh', 'x': {
        'es': "Pasa todas las variables de un grupo a otra malla, como grupo nuevo.",
        'en': "Moves every variable of a group onto another mesh, as a new group."}},
    {'t': 'md', 'x': {
        'es': "`new_mesh` es un dict con al menos `Coord` (por ejemplo, el grupo de otra base). "
              "Se interpolan todos los stages y variables (salvo `GlobalNumber` y `CADGroupID`) "
              "con `'idw'` (por defecto), `'griddata'` o `'pyvista'`. El grupo nuevo copia las "
              "claves de `new_mesh`, toma `FlCc` del origen y recibe las `Vars` interpoladas. "
              "Aquí: la superficie de rans5 (8181 celdas) sobre la malla de "
              "rans3_transonic_1 (7999 celdas), y se compara con la solución propia de esa base "
              "para el mismo caso.",
        'en': "`new_mesh` is a dict with at least `Coord` (for example, the group of another "
              "database). Every stage and variable (except `GlobalNumber` and `CADGroupID`) is "
              "interpolated with `'idw'` (default), `'griddata'` or `'pyvista'`. The new group "
              "copies the keys of `new_mesh`, takes `FlCc` from the source and receives the "
              "interpolated `Vars`. Here: the rans5 surface (8181 cells) onto the "
              "rans3_transonic_1 mesh (7999 cells), compared with that database's own solution "
              "for the same case."}},
    {'t': 'flow', 'in': ["CADGroup_3 (rans5)", "new_mesh = CADGroup_3 (rans3_transonic_1)"],
     'op': "interpolate_msh2msh(id_group_src, new_group_id, new_mesh, method='idw')",
     'out': ["CADGroup_3_t1: Coord de la malla nueva + Vars interpoladas"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        f"tr = FRODO(root_dir={T1}, format='CODA')\n"
        "print(tr.reader.case_per_idx(1), '| en rans5:', db.reader.case_per_idx(3))\n"
        "tr.extract_inputs(id_groups=(3,), cases_idx=[1])\n"
        "tr.extract_outputs(stage=1, id_groups=(3,), cases_idx=[1])\n"
        "malla_t1 = tr.data_dict['CADGroup_3']\n\n"
        "db.sets.interpolate_msh2msh(id_group_src='3', new_group_id='3_t1', new_mesh=malla_t1, method='idw', k=4)\n"
        "n = db.data_dict['CADGroup_3_t1']\n"
        "print('Coord', n['Coord'].shape, '| FlCc', n['FlCc'].shape, '| stages', list(n['Vars']))\n"
        "print({k: v.shape for k, v in n['Vars']['1'].items()})\n\n"
        "cp_i = n['Vars']['1']['BoundaryValues_CoefPressure'][:, 2]      # columna 2 = M 0.92 en rans5\n"
        "cp_t = malla_t1['Vars']['1']['BoundaryValues_CoefPressure'][:, 0]\n"
        "d = np.abs(cp_i - cp_t)\n"
        "print(f'|ΔCp|: mediana {np.median(d):.4f}, máx {d.max():.3f} en x = {n[\"Coord\"][d.argmax(), 0]:.4f}')\n"
        "print('puntos con |ΔCp| > 0.02:', int((d > 0.02).sum()), 'de', len(d), '| sus x:', np.round(np.sort(n['Coord'][d > 0.02, 0])[[0, -1]], 3))\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "ax.scatter(n['Coord'][:, 0], cp_t, s=4, c='0.6', label='rans3_transonic_1 (su solución)')\n"
        "ax.scatter(n['Coord'][:, 0], cp_i, s=0.5, c='C3', label='rans5 interpolado')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x [m]', ylabel='Cp', title='aoa_0.1003_mach_0.9233, stage 1')\n"
        "ax.legend(markerscale=4)"},
    {'t': 'md', 'x': {
        'es': "Las dos soluciones del mismo caso coinciden: la mediana de |ΔCp| es 0,004. La "
              "diferencia mayor (0,11) está en el borde de ataque (x ≈ −0,171), donde el Cp "
              "cambia muy deprisa y cada malla tiene sus celdas en otro sitio.",
        'en': "The two solutions of the same case agree: the median |ΔCp| is 0.004. The largest "
              "difference (0.11) is at the leading edge (x ≈ −0.171), where Cp changes very fast "
              "and each mesh has its cells somewhere else."}},

    # ── create_jset ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'create_jset', 'x': {
        'es': "Junta coordenadas, condiciones de vuelo, `Aux` y variables en un solo tensor de entrenamiento.",
        'en': "Joins coordinates, flight conditions, `Aux` and variables into one training tensor."}},
    {'t': 'md', 'x': {
        'es': "Una fila por (punto, caso): `[x y z | aoa mach | Aux | variables]`. `sol` elige "
              "variables por su **índice** en `Vars[stage]` (cuentan `GlobalNumber` y "
              "`CADGroupID`, que van primero); los vectores se saltan con un aviso. Devuelve un "
              "dict con el tensor de torch, su versión escalada a [0, 1] y los mínimos y "
              "máximos; además deja `db.jset` y una tabla `db.df_data`. Con `save_path` lo "
              "guarda (`.npy`, `.h5` o `.pt`).",
        'en': "One row per (point, case): `[x y z | aoa mach | Aux | variables]`. `sol` picks "
              "variables by their **index** in `Vars[stage]` (`GlobalNumber` and `CADGroupID` "
              "count, and come first); vectors are skipped with a warning. It returns a dict "
              "with the torch tensor, its version scaled to [0, 1] and the minima and maxima; it "
              "also leaves `db.jset` and a table `db.df_data`. With `save_path` it saves it "
              "(`.npy`, `.h5` or `.pt`)."}},
    {'t': 'flow', 'in': ['Coord', 'FlCc', "Aux", "Vars[stage][sol]"],
     'op': 'create_jset(stage, id_group, sol, idx_flcc, save_path)',
     'out': ['tensor (puntos·casos, columnas)', 'db.jset · db.df_data']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(list(enumerate(g3['Vars']['1']))[:4])\n"
        "tmp = tempfile.mkdtemp()\n"
        "res = db.sets.create_jset(stage='1', id_group='3', sol=[2], save_path=os.path.join(tmp, 'jset.npy'))\n"
        "print(list(res), '| tensor', tuple(res['tensor'].shape), '| info', res['info'])\n"
        "print('guardado:', os.listdir(tmp))\n"
        "print(db.df_data.iloc[[0, 8181, 16362]].round(4).to_string())"},
    {'t': 'md', 'x': {
        'es': "24 543 filas = 8181 puntos × 3 casos; el bloque de cada caso va seguido. Las "
              "filas 0, 8181 y 16 362 son el mismo punto en los tres casos.",
        'en': "24,543 rows = 8181 points × 3 cases; each case's block comes in one piece. Rows "
              "0, 8181 and 16,362 are the same point in the three cases."}},

    # ── create_pylom_mesh ─────────────────────────────────────────────────
    {'t': 'method', 'name': 'create_pylom_mesh', 'x': {
        'es': "Convierte la geometría de un grupo en un `Mesh` de pyLOM.",
        'en': "Turns the geometry of a group into a pyLOM `Mesh`."}},
    {'t': 'md', 'x': {
        'es': "Necesita pyLOM (aquí, desde `~/repos/pyLowOrder` en el `PYTHONPATH`). Los puntos de "
              "la malla son los nodos (`NodeCoord`) y las celdas, las filas de `Conec`; los tipos "
              "de celda VTK se traducen a los de pyLOM (triángulo 5 → 2, cuadrilátero 9 → 3, "
              "hexaedro 12 → 5, prisma 13 → 6…). Un tipo sin equivalente da `ValueError`. Con la "
              "superficie y con el volumen, los centros de celda que calcula pyLOM vuelven a dar "
              "`Coord`:",
        'en': "It needs pyLOM (here, from `~/repos/pyLowOrder` on the `PYTHONPATH`). The mesh points "
              "are the nodes (`NodeCoord`) and the cells the rows of `Conec`; VTK cell types are "
              "translated into pyLOM's (triangle 5 → 2, quad 9 → 3, hexahedron 12 → 5, prism "
              "13 → 6…). A type with no equivalent raises `ValueError`. With the surface and with "
              "the volume, the cell centres pyLOM computes give back `Coord`:"}},
    {'t': 'flow', 'in': ['NodeCoord · Conec · eltype (VTK)'], 'op': 'create_pylom_mesh(id_groups)',
     'out': ['[pyLOM.Mesh]  (un Mesh por grupo)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "m3, m4 = db.sets.create_pylom_mesh(['3', '4'])\n"
        "for k, m in (('CADGroup_3', m3), ('CADGroup_4', m4)):\n"
        "    g = db.data_dict[k]\n"
        "    print(f\"{k}: {m.npoints} nodos, {m.ncells} celdas, VTK {np.unique(g['eltype'])} -> pyLOM {np.unique(m.eltype)}\")\n"
        "    print('   max |centro pyLOM - Coord| =', f\"{np.abs(m.xyzc - g['Coord']).max():.1e}\")"},

    # ── create_NN_pylom ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'create_NN_pylom', 'x': {
        'es': "Empaqueta un grupo y un stage en un `Dataset` de pyLOM, listo para ROM o redes.",
        'en': "Packs one group and one stage into a pyLOM `Dataset`, ready for ROMs or networks."}},
    {'t': 'md', 'x': {
        'es': "Cada variable del stage (salvo `GlobalNumber` y `CADGroupID`) pasa a ser un "
              "campo del `Dataset`: los escalares como (puntos, casos) y los vectores "
              "entrelazados, (puntos·3, casos). Las variables paramétricas son las de diseño "
              "(`aoa`, `mach`) o las que se den en `external_vars`. Los NaN se rellenan con "
              "`nan_fill_value` (o error, con `nan_policy='raise'`). Con `save_path` escribe "
              "`<grupo>_stage_<s>.h5`.",
        'en': "Every variable of the stage (except `GlobalNumber` and `CADGroupID`) becomes a "
              "field of the `Dataset`: scalars as (points, cases) and vectors interleaved, "
              "(points·3, cases). The parametric variables are the design ones (`aoa`, `mach`) "
              "or those given in `external_vars`. NaNs are filled with `nan_fill_value` (or an "
              "error, with `nan_policy='raise'`). With `save_path` it writes "
              "`<group>_stage_<s>.h5`."}},
    {'t': 'flow', 'in': ['Coord', "Vars[stage]", 'FlCc | external_vars'],
     'op': 'create_NN_pylom(id_groups, stage, save_path)',
     'out': ['[pyLOM.Dataset]', '<save_path>/CADGroup_<id>_stage_<s>.h5']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "[ds] = db.sets.create_NN_pylom(id_groups='3', stage=1, save_path=tmp)\n"
        "print(ds)\n"
        "print('ficheros:', sorted(os.listdir(tmp)))"},
    {'t': 'md', 'x': {
        'es': "Dos variables paramétricas (las de diseño) y cinco campos: los tres de la "
              "superficie y los dos que trajo `interpolate_vol2surf`. `GlobalNumber` y "
              "`CADGroupID` no entran.",
        'en': "Two parametric variables (the design ones) and five fields: the three from the "
              "surface and the two brought by `interpolate_vol2surf`. `GlobalNumber` and "
              "`CADGroupID` are left out."}},

    # ── save_to_npy ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'save_to_npy', 'x': {
        'es': "Guarda un grupo, uno o varios stages y unos casos en un `.npy` que lee el formato NUMPY.",
        'en': "Saves one group, one or more stages and some cases to a `.npy` the NUMPY format reads."}},
    {'t': 'md', 'x': {
        'es': "`case_idx` son posiciones **locales** en el `FlCc` del grupo (0 = primer caso "
              "extraído), no índices de `df_cases`. `FlCc`, `idx_sort`, `idx_sort_nodes`, `Vars` y "
              "`Aux` salen con esos casos y en ese orden; la geometría (`Coord`, `NodeCoord`, "
              "`Conec`, `eltype`…) va tal cual, porque es la misma en todos. `stage` admite una "
              "lista o `'all'`. Los escalares se guardan traspuestos, (casos, puntos). Se abre con "
              "`FRODO(format='NUMPY', file=…)` o con `np.load(..., allow_pickle=True).item()`.",
        'en': "`case_idx` are **local** positions in the group's `FlCc` (0 = first extracted "
              "case), not `df_cases` indices. `FlCc`, `idx_sort`, `idx_sort_nodes`, `Vars` and `Aux` "
              "come out with those cases and in that order; the geometry (`Coord`, `NodeCoord`, "
              "`Conec`, `eltype`…) goes as is, since it is the same for all of them. `stage` takes "
              "a list or `'all'`. Scalars are saved transposed, (cases, points). It is opened with "
              "`FRODO(format='NUMPY', file=…)` or with `np.load(..., allow_pickle=True).item()`."}},
    {'t': 'flow', 'in': ["CADGroup_3, stage 1", 'case_idx (locales)'],
     'op': 'save_to_npy(stage, id_group, filepath, case_idx, ignore_vars)',
     'out': ["<filepath>.npy  →  {'CADGroup_3': {...}}"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "f = os.path.join(tmp, 'g3_stage1')\n"
        "db.sets.save_to_npy(stage=1, id_group='3', filepath=f, case_idx=[0, 2], ignore_vars=['GlobalNumber', 'CADGroupID'])\n"
        "g = np.load(f + '.npy', allow_pickle=True).item()['CADGroup_3']\n"
        "print('FlCc', g['FlCc'].round(3).tolist())\n"
        "for k in ('Coord', 'NodeCoord', 'Conec', 'eltype', 'idx_sort'):\n"
        "    print(f'{k:10s}', g[k].shape)\n"
        "print('Vars', {k: v.shape for k, v in g['Vars']['1'].items()})\n"
        "print('Aux ', {k: v.shape for k, v in g['Aux'].items()})"},

    # ── remove_data ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'remove_data', 'x': {
        'es': "Borra de `data_dict` un grupo entero o un stage de un grupo.",
        'en': "Deletes from `data_dict` a whole group or one stage of a group."}},
    {'t': 'md', 'x': {
        'es': "Solo toca la memoria, no los ficheros. Sin `stage` borra el grupo; con `stage` "
              "(texto, como las claves de `Vars`) solo ese stage. Si no existe, `KeyError`. "
              "Aquí se quita el volumen antes de guardar el `.h5`.",
        'en': "It only touches memory, not files. Without `stage` it deletes the group; with "
              "`stage` (text, like the `Vars` keys) only that stage. If it does not exist, "
              "`KeyError`. Here the volume is removed before saving the `.h5`."}},
    {'t': 'flow', 'in': ['data_dict'], 'op': 'remove_data(id_group, stage=None)', 'out': ['data_dict sin ese grupo / stage']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print('antes  :', list(db.data_dict))\n"
        "db.sets.remove_data('4')\n"
        "db.sets.remove_data('4_cerca')\n"
        "db.sets.remove_data('3_t1', stage='0')\n"
        "print('después:', list(db.data_dict), '| stages de 3_t1:', list(db.data_dict['CADGroup_3_t1']['Vars']))\n"
        "try:\n"
        "    db.sets.remove_data('3', stage=1)          # entero, no texto\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    # ── save_to_h5 ────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'save_to_h5', 'x': {
        'es': "Guarda todo `data_dict` en un `.h5` comprimido.",
        'en': "Saves the whole `data_dict` to a compressed `.h5`."}},
    {'t': 'md', 'x': {
        'es': "Un grupo HDF5 por grupo CAD con su geometría, y las variables en "
              "`Vars/<stage>/{Scalars, Vectors, Gradients}`, traspuestas a (casos, puntos) o "
              "(casos, puntos, 3), y el `Aux` en `Aux/<nombre>`. Compresión GZIP 4. De la "
              "geometría guarda lo que el grupo tenga (un grupo de `interpolate_msh2msh` con solo "
              "`Coord` también vale). Se escribe con un nombre temporal y se mueve al final: un "
              "error no deja un fichero a medias. Con `overwrite=False` no pisa uno existente.",
        'en': "One HDF5 group per CAD group with its geometry, and the variables in "
              "`Vars/<stage>/{Scalars, Vectors, Gradients}`, transposed to (cases, points) or "
              "(cases, points, 3), and `Aux` in `Aux/<name>`. GZIP level 4 compression. Of the "
              "geometry it keeps whatever the group has (a group from `interpolate_msh2msh` with "
              "only `Coord` works too). It is written under a temporary name and moved at the "
              "end: an error never leaves a half-written file. With `overwrite=False` it does not "
              "replace an existing one."}},
    {'t': 'flow', 'in': ['data_dict (todos los grupos)'], 'op': 'save_to_h5(filepath, overwrite)',
     'out': ['<filepath>.h5  (GZIP)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import h5py\n\n"
        "h5 = os.path.join(tmp, 'data_dict.h5')\n"
        "db.sets.save_to_h5(h5, verbose=False)\n"
        "print(f'{os.path.getsize(h5) / 1e6:.1f} MB')\n"
        "with h5py.File(h5, 'r') as fh:\n"
        "    print(list(fh))\n"
        "    fh['CADGroup_3/Vars/1'].visititems(lambda name, obj: print('  Vars/1/' + name, getattr(obj, 'shape', '')))"},
]
