KEY = ('formats', 'CODA_SINGLE', 'sets')

INTRO = {
    'es': "Los sets de CODA_SINGLE trabajan **sin malla común**: cada caso tiene su número de "
          "celdas, así que nada es una matriz `(puntos, casos)`. Unos métodos operan dentro de "
          "cada caso (`compute_var`), otros reducen cada caso a un número para comparar mallas "
          "(`reduce_cases`), otros exportan caso a caso (`create_jset`, `save_to_npy`, "
          "`save_to_h5`, `to_pylom`). Solo `sample_on` interpola a puntos comunes, y solo si se "
          "pide: en un GCI interpolar borraría justo la diferencia que se quiere medir.",
    'en': "CODA_SINGLE sets work **with no common mesh**: every case has its own cell count, so "
          "nothing is a `(points, cases)` matrix. Some methods operate inside each case "
          "(`compute_var`), others reduce each case to a number to compare meshes "
          "(`reduce_cases`), others export case by case (`create_jset`, `save_to_npy`, "
          "`save_to_h5`, `to_pylom`). Only `sample_on` interpolates to common points, and only "
          "when asked: in a GCI, interpolating would erase the very difference being measured.",
}

DATASETS = [
    {'id': 'sub', 'x': {
        'es': "`GCI/aoa_3.303_m_0.541`: perfil TIFON subsónico (M = 0,54, α = 3,3°), 11 mallas "
              "`f0.75` … `f10`, grupo 3 (pared) de la etapa 1.",
        'en': "`GCI/aoa_3.303_m_0.541`: subsonic TIFON aerofoil (M = 0.54, α = 3.3°), 11 meshes "
              "`f0.75` … `f10`, group 3 (wall) of stage 1."}},
    {'id': 'sup', 'x': {
        'es': "`GCI/aoa_0.022_m_1.386`: el mismo perfil y mallas en supersónico (M = 1,39, α ≈ 0°).",
        'en': "`GCI/aoa_0.022_m_1.386`: same aerofoil and meshes, supersonic (M = 1.39, α ≈ 0°)."}},
]

GCI = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/GCI'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "Punto de partida para todo el cuaderno: las dos bases con la pared (grupo 3) y "
              "las variables de la etapa 1 ya extraídas (ver la pestaña reader).",
        'en': "Starting point for the whole notebook: both databases with the wall (group 3) and "
              "the stage-1 variables already extracted (see the reader tab)."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "import warnings\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "from FotR import FRODO\n\n"
        f"GCI = {GCI}\n"
        "EXCL = ['GlobalNumber', 'CADGroupID']\n"
        "CP = 'BoundaryValues_CoefPressure'\n"
        "warnings.simplefilter('ignore')\n"
        "dbs = {}\n"
        "for name, root in (('sub', 'aoa_3.303_m_0.541'), ('sup', 'aoa_0.022_m_1.386')):\n"
        "    db = FRODO(root_dir=f'{GCI}/{root}', format='CODA_SINGLE')\n"
        "    db.extract_inputs(id_groups=(3,))\n"
        "    db.extract_outputs(stage=1, id_groups=(3,), var_name_excluded=EXCL)\n"
        "    dbs[name] = db\n"
        "sub, sup = dbs['sub'], dbs['sup']\n"
        "print(type(sub.sets).__name__, '|', list(sub.data_dict))"},

    # ── n_cases ───────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'n_cases', 'x': {
        'es': "Cuántos casos (mallas) tiene un grupo extraído.",
        'en': "How many cases (meshes) an extracted group holds."}},
    {'t': 'md', 'x': {
        'es': "Es la longitud de `case_order`. El grupo se nombra como `'3'` o `'CADGroup_3'`; "
              "un grupo no extraído es un `KeyError` que dice cuáles hay.",
        'en': "It is the length of `case_order`. The group is named `'3'` or `'CADGroup_3'`; a "
              "group not extracted is a `KeyError` that lists the available ones."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "print(sub.sets.n_cases('3'), sub.sets.n_cases('CADGroup_3'))\n"
        "try:\n"
        "    sub.sets.n_cases('2')\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    # ── case_refs ─────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'case_refs', 'x': {
        'es': "Un «asa» (`CaseRef`) por caso, que sabe leer su geometría y sus variables.",
        'en': "One handle (`CaseRef`) per case, which knows how to read its geometry and variables."}},
    {'t': 'md', 'x': {
        'es': "Un `CaseRef` guarda la dirección del caso, no sus datos: carpeta, grupo CAD, tipo "
              "de `.vtu` y orden. Si el array ya está en `data_dict` lo devuelve; si no, relee el "
              "`.vtu` con `read_case_geometry` / `read_case_vars`. Una variable que el caso no "
              "tiene da `None`, no ceros. `cases_idx` es la posición dentro de `case_order`.",
        'en': "A `CaseRef` keeps the address of the case, not its data: folder, CAD group, `.vtu` "
              "type and ordering. If the array is already in `data_dict` it returns it; if not, it "
              "re-reads the `.vtu` with `read_case_geometry` / `read_case_vars`. A variable the "
              "case lacks gives `None`, not zeros. `cases_idx` is the position inside "
              "`case_order`."}},
    {'t': 'flow', 'in': ["data_dict['CADGroup_3']", 'cases_idx'], 'op': 'case_refs(id_group, cases_idx)',
     'out': ['[CaseRef, …]: .name · .npts · .coord() · .var(nombre, stage)']},
    {'t': 'code', 'ds': 'sub', 'x':
        "refs = sub.sets.case_refs('3', cases_idx=[0, 5, 10])\n"
        "for ref in refs:\n"
        "    print(ref, '|', ref.npts, 'celdas |', ref.mesh_file, '|', ref.var(CP, 1).shape)\n"
        "print(refs[0].varnames(1)[:3], '…')\n"
        "print(refs[0].var(CP, 0).shape)   # etapa 0 no extraída: la relee del .vtu\n"
        "print(refs[0].var('no_existe', 1))"},

    # ── compute_var ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'compute_var', 'x': {
        'es': "Crea una variable nueva en cada caso a partir de una fórmula.",
        'en': "Creates a new variable in every case from a formula."}},
    {'t': 'md', 'x': {
        'es': "La fórmula se evalúa **una vez por caso**, con los arrays de ese caso, por un "
              "intérprete restringido (sin `eval`). Puede usar las variables de la etapa, las "
              "design vars como escalares (`aoa`, `mach`, `mesh`), `externals`, `pi` y funciones "
              "como `sqrt`, `abs`, `log`. El resultado es otra lista por caso en "
              "`Vars[stage][name]`.",
        'en': "The formula is evaluated **once per case**, with that case's arrays, by a "
              "restricted parser (no `eval`). It can use the stage variables, the design vars as "
              "scalars (`aoa`, `mach`, `mesh`), `externals`, `pi` and functions such as `sqrt`, "
              "`abs`, `log`. The result is another per-case list in `Vars[stage][name]`."}},
    {'t': 'flow', 'in': ["Vars['1'][…] de cada caso", 'design vars · externals'],
     'op': "compute_var(name, formula, stage, id_group)",
     'out': ["Vars['1'][name]  (lista por caso)"]},
    {'t': 'code', 'ds': 'sub', 'x':
        "cf = sub.sets.compute_var(\n"
        "    'cf_mag', 'sqrt(BoundaryValues_CoefSkinFrictionX**2 + BoundaryValues_CoefSkinFrictionZ**2)',\n"
        "    stage=1, id_group='3')\n"
        "print(len(cf), [a.shape[0] for a in cf[:3]], '…')\n"
        "# design var + constante externa: (p - p∞)/p∞ = Cp·γ·M²/2\n"
        "dp = sub.sets.compute_var('dp_pinf', 'BoundaryValues_CoefPressure * gamma * mach**2 / 2',\n"
        "                          stage=1, id_group='3', externals={'gamma': 1.4})\n"
        "print('(p - p∞)/p∞ en f0.75: min', dp[0].min().round(3), 'max', dp[0].max().round(3))\n"
        "try:\n"
        "    sub.sets.compute_var('cf_mag', 'abs(cf_mag)', stage=1, id_group='3')\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'md', 'x': {
        'es': "Un nombre que no existe en la fórmula **no** lanza error: cada caso guarda `None` "
              "con un aviso (aquí se capturan los avisos para verlos).",
        'en': "An unknown name in the formula does **not** raise: every case stores `None` with "
              "a warning (warnings are captured here to show them)."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "with warnings.catch_warnings(record=True) as avisos:\n"
        "    warnings.simplefilter('always')\n"
        "    out = sub.sets.compute_var('bad', 'Cp_mal_escrito * 2', stage=1, id_group='3')\n"
        "print(out[:3], '…', len(avisos), 'avisos')\n"
        "print(str(avisos[0].message)[:140])"},
    {'t': 'md', 'x': {
        'es': "El esfuerzo de fricción `cf_mag` de la malla más fina, sobre la cuerda:",
        'en': "The friction magnitude `cf_mag` of the finest mesh, along the chord:"}},
    {'t': 'code', 'ds': 'sub', 'x':
        "xyz = sub.data_dict['CADGroup_3']['Coord'][0]\n"
        "fig, ax = plt.subplots(figsize=(7.5, 3))\n"
        "for side, mask in (('extradós', xyz[:, 2] > 0), ('intradós', xyz[:, 2] <= 0)):\n"
        "    ax.semilogy(xyz[mask, 0], cf[0][mask], '.', ms=1.5, label=side)\n"
        "ax.set(xlabel='x [m]', ylabel='|Cf|', title='f0.75: cf_mag = sqrt(CfX² + CfZ²)')\n"
        "ax.legend(fontsize=8, markerscale=4)"},

    # ── reduce_cases ──────────────────────────────────────────────────────
    {'t': 'method', 'name': 'reduce_cases', 'x': {
        'es': "Reduce cada caso a un número por variable: la tabla que compara mallas.",
        'en': "Reduces every case to one number per variable: the table that compares meshes."}},
    {'t': 'md', 'x': {
        'es': "Un campo de `n_i` valores se queda en un escalar (`mean`, `median`, `min`, `max`, "
              "`std`, `sum`, `rms`, `absmax` o una función propia), ignorando NaN. Sale una fila "
              "por caso con sus design vars y `n_points`: justo lo que necesita "
              "`stats.richardson`. `GlobalNumber`/`CADGroupID` se rechazan.",
        'en': "A field of `n_i` values becomes a scalar (`mean`, `median`, `min`, `max`, `std`, "
              "`sum`, `rms`, `absmax` or a custom function), ignoring NaN. One row per case comes "
              "out, with its design vars and `n_points`: exactly what `stats.richardson` needs. "
              "`GlobalNumber`/`CADGroupID` are rejected."}},
    {'t': 'flow', 'in': ["Vars['1'][var]  (n_i valores por caso)"], 'op': "reduce_cases(variables, stage, id_group, how)",
     'out': ['DataFrame: una fila por caso', 'case · mesh_file · n_points · aoa · mach · mesh · <var>']},
    {'t': 'code', 'ds': 'sub', 'x':
        "t = sub.sets.reduce_cases([CP, 'cf_mag'], stage=1, id_group='3', how='mean')\n"
        "print(t[['case', 'n_points', 'mesh', CP, 'cf_mag']].to_string(index=False))\n"
        "peak = sub.sets.reduce_cases(CP, stage=1, id_group='3', how=lambda a: np.percentile(a, 1))\n"
        "print('percentil 1 de Cp (f0.75, f10):', peak[CP].iloc[[0, -1]].round(3).tolist())"},
    {'t': 'md', 'x': {
        'es': "La misma reducción en las dos condiciones, frente al número de celdas: la media "
              "de |Cf| sigue subiendo al refinar y no se ha estabilizado ni en la malla más "
              "fina. Es el tipo de tendencia que mide el GCI (pestaña stats).",
        'en': "The same reduction in both conditions, against the cell count: the mean |Cf| "
              "keeps rising with refinement and has not levelled off even on the finest mesh. "
              "This is the kind of trend the GCI measures (stats tab)."}},
    {'t': 'code', 'ds': 'sup', 'x':
        "sup.sets.compute_var('cf_mag', 'sqrt(BoundaryValues_CoefSkinFrictionX**2 + "
        "BoundaryValues_CoefSkinFrictionZ**2)', stage=1, id_group='3')\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "for name, db in dbs.items():\n"
        "    r = db.sets.reduce_cases('cf_mag', stage=1, id_group='3', how='mean')\n"
        "    ax.plot(r['n_points'], r['cf_mag'], 'o-', label=f\"{name}: M = {r['mach'].iloc[0]:.2f}\")\n"
        "ax.set_xscale('log')\n"
        "ax.set(xlabel='celdas en la pared', ylabel='media de |Cf|', title='reduce_cases(how=\"mean\")')\n"
        "ax.legend(fontsize=8)"},

    # ── create_jset ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'create_jset', 'x': {
        'es': "Tensor largo para ML punto a punto: un bloque de filas por caso.",
        'en': "Long tensor for pointwise ML: one block of rows per case."}},
    {'t': 'md', 'x': {
        'es': "Cada caso da un bloque `(n_i, x y z + design vars + variables)` con "
              "`SAM.Gardener.create_final_tensor`, y los bloques se apilan. `case_offsets` "
              "marca dónde empieza cada uno. `scaled` se normaliza con mínimos y máximos "
              "**globales**. También deja `db.jset` y una tabla `db.df_data` con columna "
              "`case`.",
        'en': "Each case gives a block `(n_i, x y z + design vars + variables)` with "
              "`SAM.Gardener.create_final_tensor`, and the blocks are stacked. `case_offsets` "
              "marks where each one starts. `scaled` is normalised with **global** minima and "
              "maxima. It also leaves `db.jset` and a `db.df_data` table with a `case` column."}},
    {'t': 'flow', 'in': ['Coord[i] · FlCc[i] · Vars[i] por caso'], 'op': 'create_jset(stage, id_group, variables, cases_idx)',
     'out': ['tensor / scaled (Σn_i, 7)', 'case_offsets · case_ids · case_order', 'db.df_data']},
    {'t': 'code', 'ds': 'sub', 'x':
        "jset = sub.sets.create_jset(stage=1, id_group='3', variables=[CP], cases_idx=[8, 9, 10])\n"
        "print(tuple(jset['tensor'].shape), jset['case_order'], jset['case_offsets'])\n"
        "print(sub.df_data.columns.tolist())\n"
        "print(sub.df_data.groupby('case', sort=False).size().to_dict())"},

    # ── save_to_npy ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'save_to_npy', 'x': {
        'es': "Guarda el grupo en un `.npy` que se vuelve a abrir con `format='NUMPY'`.",
        'en': "Saves the group to a `.npy` that opens again with `format='NUMPY'`."}},
    {'t': 'md', 'x': {
        'es': "Como NUMPY no admite listas de tamaños distintos, escribe **una clave por caso** "
              "(`CADGroup_3__f6`, `CADGroup_3__f10`…), cada una un grupo de un solo caso con su "
              "geometría dentro (no rutas). Así el fichero se puede mover.",
        'en': "Since NUMPY does not accept lists of different sizes, it writes **one key per "
              "case** (`CADGroup_3__f6`, `CADGroup_3__f10`…), each a one-case group with its "
              "geometry inside (no paths). So the file can be moved."}},
    {'t': 'flow', 'in': ["data_dict['CADGroup_3']"], 'op': 'save_to_npy(filepath, stage, id_group, cases_idx)',
     'out': ['<tmp>/gci.npy: {CADGroup_3__<caso>: {Coord, FlCc, Vars, …}}']},
    {'t': 'code', 'ds': 'sub', 'x':
        "import os, tempfile\n"
        "tmp = tempfile.mkdtemp()\n"
        "path = sub.sets.save_to_npy(os.path.join(tmp, 'gci'), stage=1, id_group='3',\n"
        "                            cases_idx=[9, 10], variables=[CP])\n"
        "data = np.load(path, allow_pickle=True).item()\n"
        "print(os.path.basename(path), list(data))\n"
        "print({k: getattr(v, 'shape', v) for k, v in data['CADGroup_3__f10'].items() if k != 'Vars'})"},
    {'t': 'md', 'x': {
        'es': "Y la vuelta: el `.npy` se abre como una base NUMPY y cada caso es su propio grupo.",
        'en': "And the way back: the `.npy` opens as a NUMPY database and every case is its own "
              "group."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "back = FRODO(root_dir=tmp, format='NUMPY', file='gci.npy')\n"
        "back.extract_inputs(id_groups='3__f10')\n"
        "back.extract_outputs(stage=1, id_groups='3__f10')\n"
        "grp = back.data_dict['CADGroup_3__f10']\n"
        "print(grp['Coord'].shape, grp['FlCc'].tolist())\n"
        "print(np.allclose(np.ravel(grp['Vars']['1'][CP]), sub.data_dict['CADGroup_3']['Vars']['1'][CP][10]))"},

    # ── save_to_h5 ────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'save_to_h5', 'x': {
        'es': "Guarda uno o más grupos en HDF5, un subgrupo por caso.",
        'en': "Saves one or more groups to HDF5, one subgroup per case."}},
    {'t': 'md', 'x': {
        'es': "HDF5 no tiene datasets irregulares, así que la estructura es explícita: "
              "`CADGroup_3/cases/<caso>/{Coord, NodeCoord, Conec, eltype, FlCc, Vars/<stage>/<var>}`. "
              "`stage=None` guarda todas las etapas presentes; `id_group=None`, todos los grupos.",
        'en': "HDF5 has no ragged datasets, so the layout is explicit: "
              "`CADGroup_3/cases/<case>/{Coord, NodeCoord, Conec, eltype, FlCc, Vars/<stage>/<var>}`. "
              "`stage=None` saves every stage present; `id_group=None`, every group."}},
    {'t': 'flow', 'in': ["data_dict['CADGroup_3']"], 'op': 'save_to_h5(filepath, stage, id_group, cases_idx)',
     'out': ['<tmp>/gci.h5: CADGroup_3/cases/<caso>/…']},
    {'t': 'code', 'ds': 'sub', 'x':
        "import h5py\n"
        "h5 = sub.sets.save_to_h5(os.path.join(tmp, 'gci'), stage=1, id_group='3', cases_idx=[10])\n"
        "with h5py.File(h5) as fh:\n"
        "    fh.visititems(lambda k, v: print(k, getattr(v, 'shape', '')) if 'Vars/1/' not in k\n"
        "                  or k.endswith(('Pressure', 'cf_mag')) else None)"},

    # ── sample_on ─────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'sample_on', 'x': {
        'es': "Interpola todos los casos a unos puntos comunes y devuelve el formato denso de CODA.",
        'en': "Interpolates every case to common points and returns CODA's dense layout."}},
    {'t': 'md', 'x': {
        'es': "Es el puente explícito a `(n_puntos, n_casos)`. El destino puede ser la malla de "
              "un caso (`'case:f10'` o su posición) o un array de puntos cualesquiera. Interpola "
              "por IDW (`k` vecinos) o `griddata`. Con `new_group_id` deja además el resultado "
              "como un grupo denso en `data_dict`.",
        'en': "It is the explicit bridge to `(n_points, n_cases)`. The target can be a case's "
              "mesh (`'case:f10'` or its position) or an array of arbitrary points. It "
              "interpolates by IDW (`k` neighbours) or `griddata`. With `new_group_id` it also "
              "leaves the result as a dense group in `data_dict`."}},
    {'t': 'flow', 'in': ['11 casos, 11 mallas', "target = 'case:f10' | array (n, 3)"],
     'op': "sample_on(target, stage, id_group, method='idw')",
     'out': ["Vars['1'][var]: (n_target, n_casos)", "data_dict['CADGroup_<new_group_id>'] (opcional)"]},
    {'t': 'code', 'ds': 'sub', 'x':
        "dense = sub.sets.sample_on('case:f10', stage=1, id_group='3', variables=[CP],\n"
        "                           new_group_id='3_on_f10')\n"
        "print(dense['target'], dense['Coord'].shape, dense['Vars']['1'][CP].shape)\n"
        "print(type(sub.data_dict['CADGroup_3_on_f10']['Coord']).__name__)"},
    {'t': 'md', 'x': {
        'es': "Con todo en la misma malla se puede restar. La diferencia de Cp de cada malla "
              "respecto a la más fina (`f0.75`), sobre los puntos de `f10`, extradós: es mayor "
              "cuanto más gruesa la malla y se concentra cerca del borde de ataque (y, en "
              "`f6`/`f10`, también en el de salida).",
        'en': "With everything on the same mesh, cases can be subtracted. The Cp difference of "
              "each mesh to the finest one (`f0.75`), on the `f10` points, upper side: larger "
              "for coarser meshes and concentrated near the leading edge (and, for `f6`/`f10`, "
              "at the trailing edge too)."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "cp = dense['Vars']['1'][CP]\n"
        "x, z = dense['Coord'][:, 0], dense['Coord'][:, 2]\n"
        "up = np.where(z > 0)[0]\n"
        "up = up[np.argsort(x[up])]\n"
        "fig, ax = plt.subplots(figsize=(7.5, 3))\n"
        "for j in (5, 7, 8, 9, 10):\n"
        "    ax.plot(x[up], cp[up, j] - cp[up, 0], lw=1, label=dense['case_order'][j])\n"
        "ax.set(xlabel='x [m]', ylabel='Cp − Cp(f0.75)', ylim=(-0.4, 0.4),\n"
        "       title='sample_on(\"case:f10\"): extradós')\n"
        "ax.legend(fontsize=8, ncols=5)"},

    # ── to_pylom ──────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'to_pylom', 'x': {
        'es': "Un `pyLOM.Dataset` por caso.",
        'en': "One `pyLOM.Dataset` per case."}},
    {'t': 'md', 'x': {
        'es': "Un `Dataset` de pyLOM tiene un solo `xyz`, así que n mallas son n `Dataset`. Las "
              "design vars van como variables y los campos como `(n_puntos, 1)`. pyLOM se importa "
              "dentro del método; si no está instalado, el error es claro. Con `save_path` "
              "escribe `<grupo>_<caso>_stage_<s>.h5`. (Para un único `Dataset`, `sample_on` antes.)",
        'en': "A pyLOM `Dataset` has a single `xyz`, so n meshes are n `Dataset`s. Design vars go "
              "as variables and fields as `(n_points, 1)`. pyLOM is imported inside the method; "
              "if it is not installed, the error is clear. With `save_path` it writes "
              "`<group>_<case>_stage_<s>.h5`. (For a single `Dataset`, `sample_on` first.)"}},
    {'t': 'flow', 'in': ['Coord[i] · FlCc[i] · Vars[i]'], 'op': 'to_pylom(stage, id_group, cases_idx, save_path)',
     'out': ['[(caso, pyLOM.Dataset), …]', '<save_path>/CADGroup_3_<caso>_stage_1.h5']},
    {'t': 'code', 'ds': 'sub', 'x':
        "import sys\n"
        "sys.path.insert(0, '/home/m.jaraiz/repos/pyLowOrder')   # pyLOM desde su repo\n"
        "pairs = sub.sets.to_pylom(stage=1, id_group='3', cases_idx=[9, 10],\n"
        "                          variables=[CP], save_path=tmp)\n"
        "name, ds = pairs[1]\n"
        "print(name)\n"
        "print(ds)\n"
        "print(sorted(f for f in os.listdir(tmp) if f.startswith('CADGroup')))"},

    # ── plot_wall_integrals (inherited) ──────────────────────────────────
    {'t': 'method', 'name': 'plot_wall_integrals', 'x': {
        'es': "(Heredado de BaseSets.) Historia de los coeficientes integrales de pared.",
        'en': "(Inherited from BaseSets.) History of the wall integral coefficients."}},
    {'t': 'md', 'x': {
        'es': "No necesita malla: lee los monitores `*_wall_boundary_integrals.dat` de cada "
              "caso. Los casos se dan siempre explícitos (posición global en `df_cases`).",
        'en': "It needs no mesh: it reads each case's `*_wall_boundary_integrals.dat` monitors. "
              "Cases are always given explicitly (global position in `df_cases`)."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "sub.sets.plot_wall_integrals(cases_idx=[0, 5, 8, 10], var_metrics=['CoefDrag'],\n"
        "                             stage=[1], figsize=(7.5, 3.2), case_key='legend')"},
]
