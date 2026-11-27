KEY = ('formats', 'PYLOM', 'reader')

INTRO = {
    'es': "El formato PYLOM abre un `Dataset` de pyLOM guardado en `.h5`: coordenadas `xyz`, "
          "variables por caso (`aoa`, `mach`…) y campos por punto (Cp, y+…). Necesita **pyLOM "
          "instalado o en el `PYTHONPATH`** (por ejemplo `sys.path.append('<ruta>/pyLowOrder')` "
          "antes de importar FotR); sin él, `format='PYLOM'` no está disponible. A diferencia de "
          "CODA o NUMPY, aquí `data_dict` tiene tres cajones, `inputs`, `outputs` y `aux`, y tú "
          "eliges con un diccionario de alias qué entra en cada uno.",
    'en': "The PYLOM format opens a pyLOM `Dataset` saved as `.h5`: `xyz` coordinates, per-case "
          "variables (`aoa`, `mach`…) and per-point fields (Cp, y+…). It needs **pyLOM installed or "
          "on the `PYTHONPATH`** (for instance `sys.path.append('<path>/pyLowOrder')` before "
          "importing FotR); without it, `format='PYLOM'` is not available. Unlike CODA or NUMPY, "
          "here `data_dict` has three buckets, `inputs`, `outputs` and `aux`, and you choose with "
          "an alias dict what goes into each one.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5`: fichero pyLOM real, "
              "superficie del perfil (grupo 3), etapa 1, los 280 casos, 3 campos.",
        'en': "`data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5`: real pyLOM file, airfoil "
              "surface (group 3), stage 1, all 280 cases, 3 fields."}},
    {'id': 'transonic', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`, grupo 3, etapa 1, los 80 casos, exportado a pyLOM "
              "con `CODASets.create_NN_pylom` en una carpeta temporal (6 campos).",
        'en': "`data_TIFON/rans3_transonic_1`, group 3, stage 1, all 80 cases, exported to pyLOM "
              "with `CODASets.create_NN_pylom` into a temporary folder (6 fields)."}},
]

P5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/pylom_format'"
T1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    # ── parse_simulation_dirs ─────────────────────────────────────────────
    {'t': 'method', 'name': 'parse_simulation_dirs', 'x': {
        'es': "Carga el `Dataset` y resume variables y campos. Se ejecuta solo al crear `FRODO`.",
        'en': "Loads the `Dataset` and summarises variables and fields. Runs by itself when `FRODO` is built."}},
    {'t': 'md', 'x': {
        'es': "No hay carpetas que recorrer: es un solo fichero. Lo lee una vez con "
              "`pyLOM.Dataset.load` (queda en caché para lo demás) y anota en `sim_metadata` la "
              "forma de cada variable y campo. `df_state` se monta con las variables de "
              "`idim == 0`, una fila por caso. PYLOM no tiene stats ni residuals.",
        'en': "There are no folders to walk: it is a single file. It reads it once with "
              "`pyLOM.Dataset.load` (cached for the rest) and records in `sim_metadata` the shape "
              "of every variable and field. `df_state` is built from the variables with "
              "`idim == 0`, one row per case. PYLOM has no stats or residuals."}},
    {'t': 'flow', 'in': ['<root_dir>/<file>.h5  (pyLOM Dataset)'],
     'op': 'parse_simulation_dirs()',
     'out': ["sim_metadata  {npoints, xyz_shape, Vars, Fields}", 'df_state  (variables con idim 0)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "from FotR import FRODO\n\n"
        f"db = FRODO(root_dir={P5}, format='PYLOM', file='CADGroup_3_stage_1.h5')\n"
        "print(type(db.reader).__name__, '|', type(db.sets).__name__, '| stats:', db.stats,\n"
        "      '| residuals:', db.residuals)\n"
        "m = db.sim_metadata\n"
        "print('npoints', m['npoints'], '| xyz', m['xyz_shape'])\n"
        "print('Vars  ', m['Vars'])\n"
        "for k, v in m['Fields'].items():\n"
        "    print(f'  {k:<44}', v)\n"
        "print(db.df_state.shape)\n"
        "print(db.df_state.head(3).round(4).to_string())"},
    {'t': 'md', 'x': {
        'es': "El segundo ejemplo se fabrica desde una base CODA con `create_NN_pylom`, que guarda "
              "`<tmp>/CADGroup_3_stage_1.h5`. Lo que sale es un fichero pyLOM normal y se abre igual:",
        'en': "The second example is made from a CODA base with `create_NN_pylom`, which saves "
              "`<tmp>/CADGroup_3_stage_1.h5`. The result is a normal pyLOM file and opens the "
              "same way:"}},
    {'t': 'flow', 'in': ['base CODA, grupo 3, etapa 1'],
     'op': "sets.create_NN_pylom(id_groups=3, stage=1, save_path=<tmp>)",
     'out': ['<tmp>/CADGroup_3_stage_1.h5', "FRODO(format='PYLOM')"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        "import os, tempfile\n"
        "tmp = tempfile.mkdtemp()\n"
        f"coda = FRODO(root_dir={T1}, format='CODA')\n"
        "coda.extract_inputs(id_groups=(3,), cases_idx='all', vtu_type='surface')\n"
        "coda.extract_outputs(stage=1, id_groups=(3,), cases_idx='all', vtu_type='surface')\n"
        "coda.sets.create_NN_pylom(id_groups=3, stage=1, save_path=tmp)\n"
        "print(os.listdir(tmp))\n\n"
        "db2 = FRODO(root_dir=tmp, format='PYLOM', file='CADGroup_3_stage_1.h5')\n"
        "print('npoints', db2.sim_metadata['npoints'], '| Vars', list(db2.sim_metadata['Vars']))\n"
        "print('Fields', [k.replace('BoundaryValues_', '') for k in db2.sim_metadata['Fields']])\n"
        "print(db2.df_state.shape)"},
    {'t': 'md', 'x': {
        'es': "`df_state` ya basta para ver el espacio de diseño de cada fichero: `rans5` cubre de "
              "mach 0,3 a 1,5; `rans3_transonic_1` se queda en la franja transónica.",
        'en': "`df_state` is already enough to see the design space of each file: `rans5` covers "
              "mach 0.3 to 1.5; `rans3_transonic_1` stays in the transonic band."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "import matplotlib.pyplot as plt\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "ax.scatter(db.df_state.aoa, db.df_state.mach, s=12, label=f'rans5 ({len(db.df_state)})')\n"
        "ax.scatter(db2.df_state.aoa, db2.df_state.mach, s=12, marker='x',\n"
        "           label=f'rans3_transonic_1 ({len(db2.df_state)})')\n"
        "ax.set(xlabel='aoa', ylabel='mach', title='df_state de los dos ficheros pyLOM')\n"
        "ax.legend(fontsize=8, loc='upper left', bbox_to_anchor=(1.01, 1))\n"
        "fig.tight_layout()"},

    # ── extract_inputs ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_inputs', 'x': {
        'es': "Copia coordenadas y variables por caso a `inputs`, y campos auxiliares a `aux`.",
        'en': "Copies coordinates and per-case variables into `inputs`, and auxiliary fields into `aux`."}},
    {'t': 'md', 'x': {
        'es': "`keys_inputs` es `{alias: origen}`. El origen especial `'xyz'` son las coordenadas; "
              "cualquier otro tiene que ser una variable del dataset, y se guarda como "
              "`(n_casos, 1)`. `keys_aux` (obligatorio, aunque sea `{}`) hace lo mismo con campos "
              "del dataset que quieres como entrada y no como objetivo. Cada llamada vacía "
              "`inputs` y `aux` y rehace `df_state` con los alias.",
        'en': "`keys_inputs` is `{alias: source}`. The special source `'xyz'` is the coordinates; "
              "any other has to be a dataset variable, and it is stored as `(n_cases, 1)`. "
              "`keys_aux` (mandatory, even if `{}`) does the same with dataset fields that you want "
              "as inputs, not targets. Every call empties `inputs` and `aux` and rebuilds "
              "`df_state` with the aliases."}},
    {'t': 'flow', 'in': ["keys_inputs = {'ptos': 'xyz', 'aoa': 'aoa', …}", "keys_aux = {alias: campo}"],
     'op': 'extract_inputs(keys_inputs, keys_aux)',
     'out': ["data_dict['inputs'][alias]", "data_dict['aux'][alias]", 'df_state']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "db.extract_inputs(keys_inputs={'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'}, keys_aux={})\n"
        "for k, v in db.data_dict['inputs'].items():\n"
        "    print(f'{k:<5}', v.shape)\n"
        "print(list(db.df_state.columns), db.sim_metadata['keys_inputs'])"},
    {'t': 'md', 'x': {
        'es': "Un origen que no existe da un `KeyError` con la lista de lo que sí hay. En el "
              "segundo fichero se usa además un campo como auxiliar: y+ entra en `aux` con forma "
              "`(n_puntos, n_casos)`.",
        'en': "A source that does not exist gives a `KeyError` with the list of what is there. In "
              "the second file a field is also used as auxiliary: y+ goes into `aux` with shape "
              "`(n_points, n_cases)`."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "try:\n"
        "    db2.extract_inputs(keys_inputs={'ptos': 'xyz', 'Mach': 'Mach'}, keys_aux={})\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)\n\n"
        "db2.extract_inputs(keys_inputs={'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'},\n"
        "                   keys_aux={'yplus': 'BoundaryValues_YPlusFirstCell'})\n"
        "print({k: v.shape for k, v in db2.data_dict['inputs'].items()},\n"
        "      {k: v.shape for k, v in db2.data_dict['aux'].items()})"},

    # ── extract_outputs ───────────────────────────────────────────────────
    {'t': 'method', 'name': 'extract_outputs', 'x': {
        'es': "Copia los campos elegidos a `outputs`, con la forma de FotR.",
        'en': "Copies the chosen fields into `outputs`, in FotR's shape."}},
    {'t': 'md', 'x': {
        'es': "`keys_outputs` es `{alias: campo}`. Un escalar queda `(n_puntos, n_casos)`; un "
              "vector, que pyLOM guarda entrelazado como `(n_dim·n_puntos, n_casos)`, queda "
              "`(n_dim, n_puntos, n_casos)`. Cada llamada **sustituye** `outputs` entero: los "
              "alias de la llamada anterior desaparecen.",
        'en': "`keys_outputs` is `{alias: field}`. A scalar ends up `(n_points, n_cases)`; a "
              "vector, which pyLOM stores interleaved as `(n_dim·n_points, n_cases)`, ends up "
              "`(n_dim, n_points, n_cases)`. Every call **replaces** the whole `outputs`: the "
              "aliases of the previous call are gone."}},
    {'t': 'flow', 'in': ["keys_outputs = {'cp': 'BoundaryValues_CoefPressure', …}"],
     'op': 'extract_outputs(keys_outputs)',
     'out': ["data_dict['outputs'][alias]  (n_pt, n_casos)"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "db.extract_outputs({'yplus': 'BoundaryValues_YPlusFirstCell'})\n"
        "print(list(db.data_dict['outputs']))\n"
        "db.extract_outputs({'cp': 'BoundaryValues_CoefPressure',\n"
        "                    'cf': 'BoundaryValues_CoefSkinFrictionTangential'})\n"
        "print({k: v.shape for k, v in db.data_dict['outputs'].items()})"},
    {'t': 'md', 'x': {
        'es': "Con `inputs` y `outputs` cargados ya se puede dibujar: Cp sobre la cuerda de tres "
              "casos de cada fichero, elegidos por mach (eje y invertido).",
        'en': "With `inputs` and `outputs` loaded you can already plot: Cp along the chord for "
              "three cases of each file, picked by mach (inverted y axis)."}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "import numpy as np\n"
        "db2.extract_outputs({'cp': 'BoundaryValues_CoefPressure'})\n"
        "fig, axs = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)\n"
        "for ax, base, nombre in ((axs[0], db, 'rans5'), (axs[1], db2, 'rans3_transonic_1')):\n"
        "    x = base.data_dict['inputs']['ptos'][:, 0]\n"
        "    aoa = base.data_dict['inputs']['aoa'][:, 0]\n"
        "    mach = base.data_dict['inputs']['mach'][:, 0]\n"
        "    cp = base.data_dict['outputs']['cp']\n"
        "    for c in np.argsort(mach)[[0, len(mach) // 2, -1]]:\n"
        "        ax.plot(x, cp[:, c], '.', ms=1, label=f'caso {c}: M {mach[c]:.2f}, α {aoa[c]:.2f}')\n"
        "    ax.set(title=nombre, xlabel='x')\n"
        "    ax.legend(fontsize=7, markerscale=6)\n"
        "axs[0].set_ylabel('Cp')\n"
        "axs[0].invert_yaxis()"},
]
