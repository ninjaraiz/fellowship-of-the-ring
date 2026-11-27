KEY = ('formats', 'NUMPY', 'stats')

INTRO = {
    'es': "Las estadísticas de una base NUMPY son las de CODA: la clase es `CODAStats` y solo lee "
          "`Coord`, `FlCc` y `Vars` de `data_dict`, que el `.npy` sí trae. Por eso aquí todo "
          "funciona igual que en CODA; la explicación completa de cada método está en la pestaña "
          "CODA. Lo único propio de NUMPY es que `save_to_npy` guarda **una** etapa por fichero: "
          "para comparar etapas hay que montar un `.npy` con dos.",
    'en': "The statistics of a NUMPY base are CODA's: the class is `CODAStats` and it only reads "
          "`Coord`, `FlCc` and `Vars` from `data_dict`, which the `.npy` does carry. So everything "
          "here works as in CODA; the full explanation of each method is in the CODA tab. The only "
          "NUMPY-specific point is that `save_to_npy` stores **one** stage per file: comparing "
          "stages needs a `.npy` with two.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`, grupo 3, 20 casos (uno de cada 14), etapas 0 y 1 unidas en un "
              "solo `.npy` (con `metadata/cases_metadata.json`), en una carpeta temporal.",
        'en': "`data_TIFON/rans5`, group 3, 20 cases (one every 14), stages 0 and 1 joined in a "
              "single `.npy` (with `metadata/cases_metadata.json`), in a temporary folder."}},
    {'id': 'transonic', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`, grupo 3, 8 casos (uno de cada 10), solo la etapa 1, "
              "tal como la escribe `save_to_npy`.",
        'en': "`data_TIFON/rans3_transonic_1`, group 3, 8 cases (one every 10), stage 1 only, as "
              "`save_to_npy` writes it."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
T1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "**Preparación: un `.npy` con dos etapas.** `save_to_npy` se llama una vez por etapa. "
              "Los dos ficheros tienen la misma geometría y los mismos casos, así que basta juntar "
              "sus `Vars` y apilar sus `idx_sort` (un eje por etapa) en un solo diccionario. El "
              "formato NUMPY admite varias etapas en `Vars`; es `save_to_npy` el que escribe una.",
        'en': "**Setup: a `.npy` with two stages.** `save_to_npy` is called once per stage. Both "
              "files have the same geometry and cases, so it is enough to join their `Vars` and "
              "stack their `idx_sort` (one axis per stage) in a single dict. The NUMPY format allows "
              "several stages in `Vars`; it is `save_to_npy` that writes one."}},
    {'t': 'flow', 'in': ['save_to_npy(stage=0) → s0.npy', 'save_to_npy(stage=1) → s1.npy'],
     'op': "np.save({'CADGroup_3': {…, 'Vars': {'0': …, '1': …}}})",
     'out': ['rans5_g3_s01.npy', "FRODO(format='NUMPY')  con dos etapas"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, json, tempfile\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "from FotR import FRODO\n\n"
        "tmp = tempfile.mkdtemp()\n"
        f"coda = FRODO(root_dir={R5}, format='CODA')\n"
        "casos = list(range(0, 280, 14))                 # 20 casos\n"
        "coda.extract_inputs(id_groups=(3,), cases_idx=casos, vtu_type='surface')\n"
        "for etapa in (0, 1):\n"
        "    coda.extract_outputs(stage=etapa, id_groups=(3,), cases_idx=casos, vtu_type='surface',\n"
        "                         var_name_excluded=['GlobalNumber', 'CADGroupID'])\n"
        "    coda.sets.save_to_npy(stage=etapa, id_group='3', filepath=os.path.join(tmp, f's{etapa}'))\n\n"
        "s0, s1 = (np.load(os.path.join(tmp, f's{e}.npy'), allow_pickle=True).item()['CADGroup_3']\n"
        "          for e in (0, 1))\n"
        "juntos = dict(s1, Vars={'0': s0['Vars']['0'], '1': s1['Vars']['1']},\n"
        "              idx_sort=np.concatenate([s0['idx_sort'], s1['idx_sort']]))\n"
        "np.save(os.path.join(tmp, 'rans5_g3_s01.npy'), {'CADGroup_3': juntos}, allow_pickle=True)\n"
        "os.makedirs(os.path.join(tmp, 'metadata'))\n"
        "with open(os.path.join(tmp, 'metadata', 'cases_metadata.json'), 'w') as fh:\n"
        "    json.dump({'design_vars': ['aoa', 'mach']}, fh)\n\n"
        "npy = FRODO(root_dir=tmp, format='NUMPY', file='rans5_g3_s01.npy')\n"
        "npy.extract_inputs(id_groups='3')\n"
        "for etapa in (0, 1):\n"
        "    npy.extract_outputs(stage=etapa, id_groups='3')\n"
        "print(type(npy.stats).__name__, '|', npy.sim_metadata['CADGroup_3']['stages'],\n"
        "      '|', juntos['idx_sort'].shape)"},
    {'t': 'code', 'ds': 'transonic', 'x':
        "tmp2 = tempfile.mkdtemp()\n"
        f"coda2 = FRODO(root_dir={T1}, format='CODA')\n"
        "casos2 = list(range(0, 80, 10))\n"
        "coda2.extract_inputs(id_groups=(3,), cases_idx=casos2, vtu_type='surface')\n"
        "coda2.extract_outputs(stage=1, id_groups=(3,), cases_idx=casos2, vtu_type='surface',\n"
        "                      var_name_excluded=['GlobalNumber', 'CADGroupID'])\n"
        "coda2.sets.save_to_npy(stage=1, id_group='3', filepath=os.path.join(tmp2, 'transonic_g3'))\n"
        "npy2 = FRODO(root_dir=tmp2, format='NUMPY', file='transonic_g3.npy')\n"
        "npy2.extract_inputs(id_groups='3')\n"
        "npy2.extract_outputs(stage=1, id_groups='3')\n"
        "print(npy2.sim_metadata['CADGroup_3']['stages'], npy2.data_dict['CADGroup_3']['FlCc'].shape)"},

    {'t': 'md', 'x': {
        'es': "Esta base de dos etapas sirve también para comprobar lo que dice la pestaña `sets`: "
              "aunque `idx_sort` tenga ya las dos etapas, volver a escribirla con `save_to_npy` "
              "falla, porque `eltype` llega con forma `(n_casos, n_puntos)` y se indexa como "
              "`(n_puntos,)`.",
        'en': "This two-stage base also serves to check what the `sets` tab says: although "
              "`idx_sort` now has both stages, writing it again with `save_to_npy` fails, because "
              "`eltype` arrives with shape `(n_cases, n_points)` and is indexed as `(n_points,)`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print('eltype', npy.data_dict['CADGroup_3']['eltype'].shape)\n"
        "try:\n"
        "    npy.sets.save_to_npy(stage=0, id_group='3', filepath=os.path.join(tmp, 'otra_vez'))\n"
        "except IndexError as err:\n"
        "    print('IndexError:', err)"},

    # ── compute_stats ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'compute_stats', 'x': {
        'es': "Media, desviación, extremos y percentiles de cada variable de una etapa.",
        'en': "Mean, deviation, extremes and percentiles of every variable of one stage."}},
    {'t': 'md', 'x': {
        'es': "Junta todos los puntos de todos los casos elegidos y da una fila por variable "
              "(`per_case=False`), o una fila por variable y caso (`per_case=True`). Sin "
              "`variables`, usa todas menos `GlobalNumber` y `CADGroupID`.",
        'en': "It pools every point of every selected case and gives one row per variable "
              "(`per_case=False`), or one row per variable and case (`per_case=True`). Without "
              "`variables`, it uses all of them except `GlobalNumber` and `CADGroupID`."}},
    {'t': 'flow', 'in': ["Vars[stage][var]  (n_pt, n_casos)", 'cases_idx'],
     'op': 'compute_stats(id_group, stage, variables, per_case)',
     'out': ["{'table': DataFrame, 'variables': [...]}"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        "st = npy2.stats.compute_stats(id_group='3', stage=1)\n"
        "print(st['table'][['mean', 'std', 'min', 'p50', 'max']].to_string(float_format='%.3g'))"},
    {'t': 'md', 'x': {
        'es': "Con `per_case=True` sale una fila por caso. Aquí el Cp mínimo de cada caso de "
              "`rans5` frente a su mach: los casos subsónicos tienen la succión más fuerte.",
        'en': "With `per_case=True` there is one row per case. Here the minimum Cp of every `rans5` "
              "case against its mach: the subsonic cases have the strongest suction."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "cp = 'BoundaryValues_CoefPressure'\n"
        "pc = npy.stats.compute_stats(id_group='3', stage=1, variables=cp, per_case=True)['table']\n"
        "print(pc[['mean', 'min', 'max']].head(4).to_string(float_format='%.3f'))\n\n"
        "flcc = npy.data_dict['CADGroup_3']['FlCc']\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "sc = ax.scatter(flcc[:, 1], pc['min'].to_numpy(), c=flcc[:, 0], cmap='viridis')\n"
        "fig.colorbar(sc, label='aoa')\n"
        "ax.set(xlabel='mach', ylabel='Cp mínimo del caso', title='rans5, etapa 1: compute_stats(per_case=True)')"},

    # ── stage_difference_stats ────────────────────────────────────────────
    {'t': 'method', 'name': 'stage_difference_stats', 'x': {
        'es': "Estadística de la diferencia punto a punto entre dos etapas.",
        'en': "Statistics of the point-wise difference between two stages."}},
    {'t': 'md', 'x': {
        'es': "Para cada par de etapas calcula `etapa_b − etapa_a` en cada punto y la resume por "
              "caso (`per_case`) y con todo junto (`global`). Opcionalmente añade un test pareado "
              "por caso (`paired_test='wilcoxon'` o `'ttest'`).",
        'en': "For every pair of stages it computes `stage_b − stage_a` at each point and "
              "summarises it per case (`per_case`) and pooled (`global`). Optionally it adds a "
              "paired test per case (`paired_test='wilcoxon'` or `'ttest'`)."}},
    {'t': 'flow', 'in': ["Vars['0'][var]", "Vars['1'][var]"],
     'op': "stage_difference_stats(id_group, stages=(0, 1), …)",
     'out': ["{'0_vs_1': {'per_case', 'global', 'raw_diff'}}", 'db.stage_diff_results']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "dif = npy.stats.stage_difference_stats(id_group='3', stages=(0, 1), variables=cp,\n"
        "                                       paired_test='wilcoxon')\n"
        "r = dif['0_vs_1']\n"
        "print(r['global'][['mean', 'std', 'min', 'max', 'n_cases']].to_string(float_format='%.4f'))\n"
        "print(r['per_case'][['mean', 'max', 'test_pvalue']].head(5).to_string(float_format='%.3g'))"},
    {'t': 'md', 'x': {
        'es': "Con una sola etapa en el fichero (el `.npy` de `save_to_npy`) no hay pareja que "
              "comparar:",
        'en': "With a single stage in the file (the `save_to_npy` `.npy`) there is no pair to "
              "compare:"}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "try:\n"
        "    npy2.stats.stage_difference_stats(id_group='3', stages=(0, 1))\n"
        "except KeyError as err:\n"
        "    print('KeyError:', err)"},

    # ── stage_difference_stats_variable ───────────────────────────────────
    {'t': 'method', 'name': 'stage_difference_stats_variable', 'x': {
        'es': "Lo mismo para una sola variable, con figuras: dónde en el perfil y dónde en el espacio de diseño.",
        'en': "The same for one variable, with figures: where on the airfoil and where in the design space."}},
    {'t': 'md', 'x': {
        'es': "El **boxplot** agrupa los puntos en franjas de `x` (cuantiles, `n_coord_bins`) y "
              "muestra cómo cambia Cp entre etapas en cada franja. El **scatter** pone un punto por "
              "caso en el plano (aoa, mach), coloreado por `case_metric` (aquí la norma L2 de la "
              "diferencia). Las figuras salen con `plots={...}`; por defecto no dibuja ninguna.",
        'en': "The **boxplot** groups the points into `x` strips (quantiles, `n_coord_bins`) and "
              "shows how Cp changes between stages in each strip. The **scatter** puts one point per "
              "case on the (aoa, mach) plane, coloured by `case_metric` (here the L2 norm of the "
              "difference). Figures are drawn with `plots={...}`; by default it draws none."}},
    {'t': 'flow', 'in': ["Vars['0'][var] · Vars['1'][var]", 'Coord[:, coord_idx]', 'FlCc'],
     'op': "stage_difference_stats_variable(…, plots={'boxplot': True, 'scatter': True})",
     'out': ["{'0_vs_1': {'by_point', 'by_case'}}", 'boxplot por x · scatter en (aoa, mach)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "dv = npy.stats.stage_difference_stats_variable(\n"
        "    id_group='3', stages=(0, 1), variable=cp, coord_idx=0, n_coord_bins=8,\n"
        "    case_metric='L_2_diff', plots={'boxplot': True, 'scatter': True}, figsize=(8, 3.4))\n"
        "bc = dv['0_vs_1']['by_case']\n"
        "print(bc[['case_idx', 'aoa', 'mach', 'max_abs_diff', 'L_2_diff']]\n"
        "      .sort_values('L_2_diff', ascending=False).head(4).to_string(index=False, float_format='%.3f'))"},
    {'t': 'md', 'x': {
        'es': "En casi todos los puntos la diferencia es casi cero (cajas planas), con colas de "
              "±0,5; la mayor (−1,6) está en la franja del borde de ataque. En el espacio de diseño, "
              "los casos que más cambian entre etapas son los de aoa alto y mach bajo (los de la "
              "tabla).",
        'en': "At almost every point the difference is nearly zero (flat boxes), with tails of "
              "±0.5; the largest one (−1.6) is in the leading-edge strip. In the design space, the "
              "cases that change most between stages are those with high aoa and low mach (the ones "
              "in the table)."}},

    {'t': 'method', 'name': 'summary', 'x': {
        'es': "Resumen corto de la clase y los grupos cargados.",
        'en': "Short summary of the class and the loaded groups."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(npy.stats.summary())"},
]
