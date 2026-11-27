KEY = ('formats', 'PYLOM', 'sets')

INTRO = {
    'es': "Los sets de PYLOM trabajan sobre los tres cajones que deja el reader (`inputs`, "
          "`outputs`, `aux`): dan acceso cómodo a coordenadas, variables y campos, montan el "
          "tensor de entrenamiento y devuelven los datos a un `Dataset` de pyLOM. Como el reader, "
          "necesitan **pyLOM instalado o en el `PYTHONPATH`**.",
    'en': "PYLOM sets work on the three buckets the reader leaves (`inputs`, `outputs`, `aux`): "
          "they give easy access to coordinates, variables and fields, build the training tensor "
          "and turn the data back into a pyLOM `Dataset`. Like the reader, they need **pyLOM "
          "installed or on the `PYTHONPATH`**.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5`: fichero pyLOM real, 8181 "
              "puntos de la superficie del perfil, 280 casos (aoa, mach), 3 campos.",
        'en': "`data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5`: real pyLOM file, 8181 "
              "points of the airfoil surface, 280 cases (aoa, mach), 3 fields."}},
    {'id': 'subsonic', 'x': {
        'es': "Un segundo fichero pyLOM creado en el propio cuaderno con `to_pylom_dataset`: los "
              "casos de `rans5` con mach < 0,7 y solo Cp, guardado en una carpeta temporal y "
              "vuelto a abrir con `format='PYLOM'`.",
        'en': "A second pyLOM file created in this notebook with `to_pylom_dataset`: the `rans5` "
              "cases with mach < 0.7 and only Cp, saved in a temporary folder and opened again "
              "with `format='PYLOM'`."}},
]

P5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/pylom_format'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "**Preparación.** Se abre el fichero y se cargan coordenadas, `aoa`, `mach` y dos "
              "campos con los métodos del reader.",
        'en': "**Setup.** The file is opened and coordinates, `aoa`, `mach` and two fields are "
              "loaded with the reader methods."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, tempfile\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "from FotR import FRODO\n\n"
        f"db = FRODO(root_dir={P5}, format='PYLOM', file='CADGroup_3_stage_1.h5')\n"
        "db.extract_inputs(keys_inputs={'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'}, keys_aux={})\n"
        "db.extract_outputs({'cp': 'BoundaryValues_CoefPressure',\n"
        "                    'yplus': 'BoundaryValues_YPlusFirstCell'})\n"
        "print(type(db.sets).__name__)"},

    # ── summary ───────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'summary', 'x': {
        'es': "Imprime y devuelve una tabla con cada array de los tres cajones.",
        'en': "Prints and returns a table with every array of the three buckets."}},
    {'t': 'flow', 'in': ["data_dict['inputs' | 'outputs' | 'aux']"], 'op': 'summary()',
     'out': ['texto: alias · shape · dtype']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "texto = db.sets.summary()"},

    # ── names ─────────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'field_names', 'x': {
        'es': "Alias de los campos de `outputs`.",
        'en': "Aliases of the fields in `outputs`."}},
    {'t': 'method', 'name': 'variable_names', 'x': {
        'es': "Alias de las variables de `inputs`, sin las coordenadas.",
        'en': "Aliases of the variables in `inputs`, without the coordinates."}},
    {'t': 'md', 'x': {
        'es': "Son los alias que elegiste en `extract_inputs` / `extract_outputs`, no los nombres "
              "del fichero. `variable_names` deja fuera `ptos` y `xyz`.",
        'en': "They are the aliases you chose in `extract_inputs` / `extract_outputs`, not the "
              "file names. `variable_names` leaves out `ptos` and `xyz`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(db.sets.field_names(), db.sets.variable_names())"},

    # ── get_xyz ───────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'get_xyz', 'x': {
        'es': "Devuelve las coordenadas, `(n_puntos, n_dim)`.",
        'en': "Returns the coordinates, `(n_points, n_dim)`."}},
    {'t': 'md', 'x': {
        'es': "Busca el alias `ptos` o `xyz` en `inputs`. Aquí el perfil está en el plano x–z "
              "(y = 0,5 en todos los puntos).",
        'en': "It looks for the alias `ptos` or `xyz` in `inputs`. Here the airfoil lies in the "
              "x–z plane (y = 0.5 at every point)."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "xyz = db.sets.get_xyz()\n"
        "print(xyz.shape, 'y únicas:', np.unique(xyz[:, 1]))\n"
        "print('x', xyz[:, 0].min().round(4), '…', xyz[:, 0].max().round(4),\n"
        "      '| z', xyz[:, 2].min().round(4), '…', xyz[:, 2].max().round(4))"},

    # ── get_variable ──────────────────────────────────────────────────────
    {'t': 'method', 'name': 'get_variable', 'x': {
        'es': "Devuelve una variable por caso como vector 1-D.",
        'en': "Returns one per-case variable as a 1-D vector."}},
    {'t': 'md', 'x': {
        'es': "En `inputs` se guarda como `(n_casos, 1)`; `get_variable` la aplana a "
              "`(n_casos,)`. Con dos variables se ve el diseño de experimentos de la base:",
        'en': "In `inputs` it is stored as `(n_cases, 1)`; `get_variable` flattens it to "
              "`(n_cases,)`. With two variables the design of experiments of the base shows:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "aoa, mach = db.sets.get_variable('aoa'), db.sets.get_variable('mach')\n"
        "print(aoa.shape, '| mach', mach.min().round(3), '…', mach.max().round(3))\n"
        "try:\n"
        "    db.sets.get_variable('Re')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)\n\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "ax.scatter(aoa, mach, s=10, c=np.where(mach < 0.7, 'tab:blue', 'tab:gray'))\n"
        "ax.axhline(0.7, color='tab:blue', lw=0.8, ls='--')\n"
        "ax.set(xlabel='aoa', ylabel='mach', title='rans5: 280 casos (azul: mach < 0.7)')"},

    # ── get_field ─────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'get_field', 'x': {
        'es': "Devuelve un campo, opcionalmente una componente (`idim`) y unos casos (`section`).",
        'en': "Returns a field, optionally one component (`idim`) and some cases (`section`)."}},
    {'t': 'md', 'x': {
        'es': "`section` corta el último eje (casos): vale un entero, un `slice` o una lista. "
              "`idim` solo tiene sentido en campos vectoriales; en uno escalar es un `ValueError`.",
        'en': "`section` cuts the last axis (cases): an int, a `slice` or a list works. `idim` "
              "only makes sense on vector fields; on a scalar one it is a `ValueError`."}},
    {'t': 'flow', 'in': ['nombre', 'idim (vectores)', 'section (casos)'], 'op': 'get_field()',
     'out': ['(n_pt, n_casos)  ·  (n_pt, len(section))']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "casos = [int(np.argmin(mach)), int(np.argmin(abs(mach - 0.9))), int(np.argmax(mach))]\n"
        "cp3 = db.sets.get_field('cp', section=casos)\n"
        "print(db.sets.get_field('cp').shape, '→', cp3.shape, 'casos', casos)\n"
        "try:\n"
        "    db.sets.get_field('cp', idim=0)\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'md', 'x': {
        'es': "Esos tres casos (el mach más bajo, uno cerca de 0,9 y el más alto) dibujados sobre "
              "`xyz`: a la izquierda, Cp frente a x; a la derecha, el perfil coloreado por Cp "
              "para el caso de mach 0,9 (eje z ampliado).",
        'en': "Those three cases (the lowest mach, one near 0.9 and the highest) drawn over "
              "`xyz`: left, Cp against x; right, the airfoil coloured by Cp for the mach 0.9 "
              "case (z axis stretched)."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "fig, (a1, a2) = plt.subplots(1, 2, figsize=(8, 3.2))\n"
        "for j, c in enumerate(casos):\n"
        "    a1.plot(xyz[:, 0], cp3[:, j], '.', ms=1, label=f'M {mach[c]:.2f}, α {aoa[c]:.2f}')\n"
        "a1.invert_yaxis()\n"
        "a1.set(xlabel='x', ylabel='Cp', title='get_field(section=casos)')\n"
        "a1.legend(fontsize=7, markerscale=6)\n"
        "sc = a2.scatter(xyz[:, 0], xyz[:, 2], c=cp3[:, 1], s=2, cmap='coolwarm')\n"
        "fig.colorbar(sc, ax=a2, label='Cp')\n"
        "a2.set(xlabel='x', ylabel='z', title=f'caso {casos[1]}, M {mach[casos[1]]:.2f}')\n"
        "fig.tight_layout()"},

    # ── add_aux ───────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'add_aux', 'x': {
        'es': "Añade un array auxiliar a `aux` (una entrada extra del tensor, no un objetivo).",
        'en': "Adds an auxiliary array to `aux` (an extra tensor input, not a target)."}},
    {'t': 'md', 'x': {
        'es': "Guarda el array en `data_dict['aux']` y su descripción en "
              "`sim_metadata['keys_aux']`. Aquí, la posición a lo largo de la cuerda, `x/c`, igual "
              "para todos los casos (`(n_puntos,)`):",
        'en': "It stores the array in `data_dict['aux']` and its description in "
              "`sim_metadata['keys_aux']`. Here, the position along the chord, `x/c`, the same "
              "for every case (`(n_points,)`):"}},
    {'t': 'flow', 'in': ['array_name', 'array', 'notes'], 'op': 'add_aux()',
     'out': ["data_dict['aux'][array_name]", "sim_metadata['keys_aux'][array_name] = notes"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "xc = (xyz[:, 0] - xyz[:, 0].min()) / np.ptp(xyz[:, 0])\n"
        "db.sets.add_aux('xc', xc, 'posición a lo largo de la cuerda, 0 → 1')\n"
        "print({k: v.shape for k, v in db.data_dict['aux'].items()}, db.sim_metadata['keys_aux'])"},

    # ── create_jset ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'create_jset', 'x': {
        'es': "Monta el tensor plano: una fila por (punto, caso).",
        'en': "Builds the flat tensor: one row per (point, case)."}},
    {'t': 'md', 'x': {
        'es': "Cada fila es `[x y z | aoa mach | aux… | campos…]`. `idx_flcc` elige casos, `sol` "
              "elige componentes (ver abajo), `save_path` guarda en `.h5` o `.pt`, y `ref` aplica la "
              "normalización min–max de otro tensor (para un conjunto de test). Deja el resultado "
              "en `db.dict_tensors` y una tabla con nombres en `db.df_data`.",
        'en': "Every row is `[x y z | aoa mach | aux… | fields…]`. `idx_flcc` picks cases, `sol` "
              "picks components (see below), `save_path` saves to `.h5` or `.pt`, and `ref` applies "
              "the min–max scaling of another tensor (for a test set). It leaves the result in "
              "`db.dict_tensors` and a named table in `db.df_data`."}},
    {'t': 'flow', 'in': ["inputs: ptos · aoa · mach", "aux: xc", "outputs: cp · yplus"],
     'op': 'create_jset(sol, idx_flcc, save_path, ref)',
     'out': ["{'tensor', 'scaled', 'mins', 'maxs', 'info'}", 'db.dict_tensors · db.df_data']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import h5py\n"
        "tmp = tempfile.mkdtemp()\n"
        "train = [c for c in range(len(mach)) if c % 5]          # 4 de cada 5 casos\n"
        "test = [c for c in range(len(mach)) if c % 5 == 0]\n"
        "res = db.sets.create_jset(idx_flcc=train, sol=0, save_path=os.path.join(tmp, 'train.h5'))\n"
        "print(tuple(res['tensor'].shape), res['info'], list(db.df_data.columns))\n"
        "with h5py.File(os.path.join(tmp, 'train.h5')) as fh:\n"
        "    print({k: fh[k].shape for k in fh})\n\n"
        "res_t = db.sets.create_jset(idx_flcc=test, sol=0, ref=res)\n"
        "print('test', tuple(res_t['tensor'].shape), '| misma escala:',\n"
        "      bool((res_t['mins'] == res['mins']).all()), '| scaled',\n"
        "      res_t['scaled'].min().item().__round__(3), '…', res_t['scaled'].max().item().__round__(3))"},
    {'t': 'md', 'x': {
        'es': "Ojo con `sol`: aquí `sol=0` **no** deja solo `cp`; siguen las dos salidas "
              "(`noutputs` 2). PYLOMSets pasa todos los campos a `SAM.Gardener.create_final_tensor`, "
              "y allí `sol` elige componentes **dentro** de cada campo (útil en vectores); en "
              "campos escalares no quita nada. En `CODASets.create_jset`, en cambio, `sol` elige "
              "variables. Para quedarse con un campo, basta con no extraer los demás. Con "
              "`ref=res`, el test usa los mínimos y máximos del entrenamiento, así que sus valores "
              "escalados pueden salirse un poco de [0, 1] (aquí, −0,001).",
        'en': "Watch `sol`: here `sol=0` does **not** keep only `cp`; both outputs stay "
              "(`noutputs` 2). PYLOMSets hands every field to `SAM.Gardener.create_final_tensor`, "
              "and there `sol` picks components **inside** each field (useful for vectors); on "
              "scalar fields it removes nothing. In `CODASets.create_jset`, instead, `sol` picks "
              "variables. To keep one field, just do not extract the others. With `ref=res`, the "
              "test set uses the training minima and maxima, so its scaled values may fall "
              "slightly outside [0, 1] (here, −0.001)."}},

    # ── to_pylom_dataset ──────────────────────────────────────────────────
    {'t': 'method', 'name': 'to_pylom_dataset', 'x': {
        'es': "Vuelve a montar un `pyLOM.Dataset` con lo que hay en `data_dict`.",
        'en': "Builds a `pyLOM.Dataset` again from what is in `data_dict`."}},
    {'t': 'md', 'x': {
        'es': "Toma las coordenadas, las variables de `inputs` y los campos de `outputs` (los "
              "vectores vuelven a la forma entrelazada de pyLOM). **No** incluye `aux`. Con él se "
              "fabrica el segundo ejemplo: primero se recortan `inputs` y `outputs` a los casos con "
              "mach < 0,7 y solo Cp, y luego se guarda con `Dataset.save`.",
        'en': "It takes the coordinates, the `inputs` variables and the `outputs` fields (vectors "
              "go back to pyLOM's interleaved layout). It does **not** include `aux`. The second "
              "example is made with it: first `inputs` and `outputs` are cut to the cases with "
              "mach < 0.7 and Cp only, then it is saved with `Dataset.save`."}},
    {'t': 'flow', 'in': ["data_dict['inputs'] · data_dict['outputs']"], 'op': 'to_pylom_dataset()',
     'out': ['pyLOM.Dataset', 'ds.save(<tmp>/rans5_subsonico.h5)', "FRODO(format='PYLOM')"]},
    {'t': 'code', 'ds': 'subsonic', 'x':
        "sub = np.where(mach < 0.7)[0]\n"
        "dd = db.data_dict\n"
        "dd['inputs'] = {'ptos': xyz, 'aoa': dd['inputs']['aoa'][sub], 'mach': dd['inputs']['mach'][sub]}\n"
        "dd['outputs'] = {'cp': dd['outputs']['cp'][:, sub]}\n"
        "ds = db.sets.to_pylom_dataset()\n"
        "print(ds)\n"
        "print({k: v['idim'] for k, v in ds.vars.items()})\n"
        "ds.save(os.path.join(tmp, 'rans5_subsonico.h5'))\n"
        "print(sorted(os.listdir(tmp)))"},
    {'t': 'md', 'x': {
        'es': "Ojo al `idim`: `to_pylom_dataset` numera las variables 0, 1, … mientras que el "
              "fichero original tiene `aoa` y `mach` las dos con `idim` 0. Al reabrir, el reader "
              "monta `df_state` solo con las de `idim` 0, así que `mach` no aparece hasta que se "
              "pide en `extract_inputs`:",
        'en': "Watch the `idim`: `to_pylom_dataset` numbers the variables 0, 1, … while the "
              "original file has both `aoa` and `mach` with `idim` 0. On reopening, the reader "
              "builds `df_state` only with the `idim` 0 ones, so `mach` does not show up until it "
              "is asked for in `extract_inputs`:"}},
    {'t': 'code', 'ds': 'subsonic', 'x':
        "sub_db = FRODO(root_dir=tmp, format='PYLOM', file='rans5_subsonico.h5')\n"
        "print(sub_db.sim_metadata['Vars'])\n"
        "print('df_state al abrir:', list(sub_db.df_state.columns), sub_db.df_state.shape)\n"
        "sub_db.extract_inputs({'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'}, keys_aux={})\n"
        "sub_db.extract_outputs({'cp': 'cp'})\n"
        "print('tras extract_inputs:', list(sub_db.df_state.columns), sub_db.df_state.shape)\n"
        "print('Cp idéntico:', np.array_equal(sub_db.sets.get_field('cp'), dd['outputs']['cp']))"},
    {'t': 'md', 'x': {
        'es': "El nuevo fichero funciona con los mismos sets. Por ejemplo, el Cp medio de los "
              "casos subsónicos y su dispersión a lo largo de la cuerda:",
        'en': "The new file works with the same sets. For instance, the mean Cp of the subsonic "
              "cases and its spread along the chord:"}},
    {'t': 'code', 'ds': 'subsonic', 'x':
        "x = sub_db.sets.get_xyz()[:, 0]\n"
        "cp = sub_db.sets.get_field('cp')\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "ax.plot(x, cp.mean(axis=1), '.', ms=1, label='media de los casos')\n"
        "ax.plot(x, cp.min(axis=1), '.', ms=1, label='mínimo entre casos')\n"
        "ax.plot(x, cp.max(axis=1), '.', ms=1, label='máximo entre casos')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x', ylabel='Cp', title=f'rans5_subsonico.h5: {cp.shape[1]} casos con mach < 0.7')\n"
        "ax.legend(fontsize=8, markerscale=6)"},
]
