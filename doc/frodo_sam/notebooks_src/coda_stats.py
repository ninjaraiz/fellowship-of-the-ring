KEY = ('formats', 'CODA', 'stats')

INTRO = {
    'es': "Los stats de CODA describen los campos ya extraídos en `data_dict`: estadísticos de un "
          "stage (media, dispersión, percentiles) y diferencias entre stages, punto a punto, para "
          "ver cuánto cambió la solución y dónde. No leen ficheros: hay que llamar antes a "
          "`extract_inputs` y `extract_outputs`.",
    'en': "CODA stats describe the fields already extracted into `data_dict`: statistics of one "
          "stage (mean, spread, percentiles) and differences between stages, point by point, to "
          "see how much the solution changed and where. They read no files: `extract_inputs` and "
          "`extract_outputs` must be called first.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: perfil f22 en RANS, 280 casos, dos stages. Se usan 12 casos "
              "(tres con α ≈ 0 y nueve con α > 4,2° y 0,7 < M < 0,85), superficie del perfil (grupo CAD 3).",
        'en': "`data_TIFON/rans5`: f22 aerofoil in RANS, 280 cases, two stages. 12 cases are used "
              "(three with α ≈ 0 and nine with α > 4.2° and 0.7 < M < 0.85), aerofoil surface (CAD group 3)."}},
    {'id': 'rans3t', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`: el mismo perfil con otra malla, 80 casos transónicos. "
              "Se usan dos casos y el `.vtu` de **volumen**, que trae variables vectoriales.",
        'en': "`data_TIFON/rans3_transonic_1`: the same aerofoil on another mesh, 80 transonic cases. "
              "Two cases and the **volume** `.vtu`, which holds vector variables, are used."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
R3 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"
CP = "BoundaryValues_CoefPressure"

CELLS = [
    {'t': 'md', 'x': {
        'es': "**Preparación.** Los stats trabajan sobre `data_dict['CADGroup_<id>']`: `FlCc` da el "
              "número de casos y `Vars['<stage>'][var]` los valores, una columna por caso. Cargamos "
              "los dos stages de 12 casos de `rans5`.",
        'en': "**Setup.** Stats work on `data_dict['CADGroup_<id>']`: `FlCc` gives the number of "
              "cases and `Vars['<stage>'][var]` the values, one column per case. We load both "
              "stages of 12 `rans5` cases."}},
    {'t': 'flow', 'in': ["data_dict['CADGroup_3']['Vars']['0' | '1'][var]  (n_celdas, n_casos)",
                         "data_dict['CADGroup_3']['FlCc']  (n_casos, n_dv)"],
     'op': 'db.stats.<método>(id_group=\'3\', …)',
     'out': ['tablas (DataFrame)', 'figuras', 'db.stats_results · db.stage_diff_results']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "from FotR import FRODO\n\n"
        f"r5 = FRODO(root_dir={R5}, format='CODA')\n"
        "dc = r5.metadata['df_cases']\n"
        "r5.reader.define_subset('demo', [2, 4, 7] + dc.query('aoa > 4.2 and 0.7 < mach < 0.85').case_idx.tolist())\n"
        "fuera = ['BoundaryValues_CoefSkinFrictionX', 'BoundaryValues_CoefSkinFrictionY',\n"
        "         'BoundaryValues_CoefSkinFrictionZ']\n"
        "r5.extract_inputs(id_groups=(3,), subset='demo')\n"
        "for st in (0, 1):\n"
        "    r5.extract_outputs(stage=st, id_groups=(3,), subset='demo', var_name_excluded=fuera)\n"
        "grp = r5.data_dict['CADGroup_3']\n"
        "casos = r5.reader.active_cases_idx['CADGroup_3']\n"
        "print('columna → case_idx:', dict(enumerate(casos)))\n"
        "print(sorted(grp['Vars']['1']))"},
    {'t': 'note', 'x': {
        'es': "En los stats, `cases_idx` y la columna `case_idx` de las tablas son **posiciones de "
              "columna** dentro del grupo (0…11 aquí). Las tablas por caso traen además "
              "`df_case_idx`, el número del caso en `df_cases` (lo traducen con "
              "`reader.active_cases_idx`).",
        'en': "In stats, `cases_idx` and the `case_idx` column of the tables are **column positions** "
              "inside the group (0…11 here). The per-case tables also carry `df_case_idx`, the "
              "case number in `df_cases` (translated with `reader.active_cases_idx`)."}},

    # ── compute_stats ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'compute_stats', 'x': {
        'es': "Media, desviación, mínimo, máximo y percentiles de cada variable en un stage.",
        'en': "Mean, deviation, minimum, maximum and percentiles of every variable at one stage."}},
    {'t': 'md', 'x': {
        'es': "Por defecto junta todos los puntos de todos los casos elegidos en una sola muestra y "
              "da **una fila por variable**. Quita siempre `GlobalNumber` y `CADGroupID`, y descarta "
              "los NaN/Inf antes de calcular. El resultado se guarda también en "
              "`db.stats_results['CADGroup_<id>_stage_<stage>']`.",
        'en': "By default it pools every point of every selected case into one sample and gives "
              "**one row per variable**. It always drops `GlobalNumber` and `CADGroupID`, and "
              "discards NaN/Inf before computing. The result is also stored in "
              "`db.stats_results['CADGroup_<id>_stage_<stage>']`."}},
    {'t': 'flow', 'in': ["Vars[str(stage)]", 'cases_idx', 'percentiles'],
     'op': 'compute_stats(id_group, stage, variables, per_case)',
     'out': ["{'table': DataFrame, 'variables': [...]}", "db.stats_results[…]"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "res = r5.stats.compute_stats(id_group='3', stage=1)\n"
        "cols = ['mean', 'std', 'min', 'p5', 'p50', 'p95', 'max', 'n_points', 'n_cases']\n"
        "print(res['table'][cols].to_string(float_format='{:.4g}'.format))\n"
        "print(list(r5.stats_results))"},
    {'t': 'md', 'x': {
        'es': "Con `per_case=True` sale **una fila por (variable, caso)**: sirve para encontrar el "
              "caso raro. Aquí, el Cp del stage 1 por caso, con α y M al lado. El mínimo es el pico "
              "de succión.",
        'en': "With `per_case=True` there is **one row per (variable, case)**: useful to find the odd "
              "case. Here, the stage 1 Cp per case, with α and M next to it. The minimum is the "
              "suction peak."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        f"pc = r5.stats.compute_stats(id_group='3', stage=1, variables='{CP}',\n"
        "                             per_case=True)['table'].reset_index()\n"
        "pc['case'] = [casos[j] for j in pc.case_idx]\n"
        "pc['aoa'], pc['mach'] = grp['FlCc'][pc.case_idx, 0], grp['FlCc'][pc.case_idx, 1]\n"
        "print(pc[['case_idx', 'case', 'aoa', 'mach', 'min', 'p5', 'p50', 'p95', 'max']]\n"
        "      .to_string(index=False, float_format='{:.3f}'.format))"},
    {'t': 'md', 'x': {
        'es': "La misma tabla, dibujada: barra de p5 a p95 de Cp en cada caso, la mediana y el "
              "mínimo. Los tres casos con α ≈ 0 tienen un rango estrecho; con α > 4° el rango crece y "
              "el pico de succión baja a entre −1,7 y −2,4.",
        'en': "The same table, drawn: a bar from p5 to p95 of Cp for every case, the median and the "
              "minimum. The three cases with α ≈ 0 have a narrow range; with α > 4° the range grows "
              "and the suction peak drops to between −1.7 and −2.4."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import matplotlib.pyplot as plt\n"
        "fig, ax = plt.subplots(figsize=(8, 3.4))\n"
        "x = range(len(pc))\n"
        "ax.vlines(x, pc.p5, pc.p95, lw=6, color='tab:blue', alpha=0.5, label='p5–p95')\n"
        "ax.plot(x, pc.p50, 'k_', ms=12, label='mediana')\n"
        "ax.plot(x, pc['min'], 'rv', ms=5, label='mínimo')\n"
        "ax.set_xticks(list(x), [f'{c}\\nα={a:.1f}\\nM={m:.2f}' for c, a, m in zip(pc.case, pc.aoa, pc.mach)], fontsize=7)\n"
        "ax.invert_yaxis()\n"
        "ax.set(ylabel='Cp', title='rans5, stage 1: Cp por caso (compute_stats, per_case=True)')\n"
        "ax.legend(fontsize=8, ncol=3, loc='upper left')\n"
        "ax.grid(axis='y', alpha=0.3)"},
    {'t': 'md', 'x': {
        'es': "Las variables vectoriales, guardadas como (n_dim, n_celdas, n_casos), se reducen "
              "antes: `vector_handling='magnitude'` usa el módulo y `'components'` da una fila por "
              "componente (`<var>_0`, `_1`, `_2`). En la superficie no hay vectores; en el volumen "
              "de `rans3_transonic_1` sí (el momento):",
        'en': "Vector variables, stored as (n_dim, n_cells, n_cases), are reduced first: "
              "`vector_handling='magnitude'` uses the norm and `'components'` gives one row per "
              "component (`<var>_0`, `_1`, `_2`). The surface has no vectors; the "
              "`rans3_transonic_1` volume does (momentum):"}},
    {'t': 'code', 'ds': 'rans3t', 'x':
        f"r3 = FRODO(root_dir={R3}, format='CODA')\n"
        "r3.extract_inputs(id_groups=(4,), vtu_type='volume', cases_idx=[0, 40])\n"
        "vol = r3.load_vtu_from_stage(r3.reader.case_per_idx(0), 1, 'volume')\n"
        "keep = ['State_Density', 'State_Momentum']\n"
        "r3.extract_outputs(stage=1, id_groups=(4,), vtu_type='volume', cases_idx=[0, 40],\n"
        "                   var_name_excluded=[v for v in vol.cell_data if v not in keep])\n"
        "print('State_Momentum', r3.data_dict['CADGroup_4']['Vars']['1']['State_Momentum'].shape)\n"
        "cols = ['mean', 'std', 'min', 'p50', 'max']\n"
        "for vh in ('magnitude', 'components'):\n"
        "    t = r3.stats.compute_stats(id_group='4', stage=1, variables='State_Momentum',\n"
        "                               vector_handling=vh)['table']\n"
        "    print(t[cols].to_string(float_format='{:.4f}'.format))"},
    {'t': 'md', 'x': {
        'es': "La componente 1 (y) es nula: la malla es una extrusión en y y el flujo es plano.",
        'en': "Component 1 (y) is zero: the mesh is an extrusion in y and the flow is planar."}},

    # ── stage_difference_stats ────────────────────────────────────────────
    {'t': 'method', 'name': 'stage_difference_stats', 'x': {
        'es': "Estadísticos de la diferencia punto a punto entre stages, por caso y en conjunto.",
        'en': "Statistics of the point-wise difference between stages, per case and pooled."}},
    {'t': 'md', 'x': {
        'es': "Para cada par de stages (`pairs='consecutive'`, `'all'` o una lista) calcula "
              "`diff = stage_b − stage_a` en cada punto (o `(b − a)/(|a| + eps)` con "
              "`diff_mode='relative'`) y lo resume en dos tablas: `per_case` (una fila por variable "
              "y caso) y `global` (todos los casos juntos). Solo compara las variables que están en "
              "los dos stages.",
        'en': "For every pair of stages (`pairs='consecutive'`, `'all'` or a list) it computes "
              "`diff = stage_b − stage_a` at every point (or `(b − a)/(|a| + eps)` with "
              "`diff_mode='relative'`) and summarises it in two tables: `per_case` (one row per "
              "variable and case) and `global` (all cases together). It only compares variables "
              "present in both stages."}},
    {'t': 'flow', 'in': ["Vars['0'][var]", "Vars['1'][var]"],
     'op': 'stage_difference_stats(id_group, stages=(0, 1), diff_mode, paired_test)',
     'out': ["{'0_vs_1': {'per_case', 'global', 'raw_diff'}}", 'db.stage_diff_results']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "dif = r5.stats.stage_difference_stats(id_group='3', stages=(0, 1))\n"
        "print(list(dif), list(dif['0_vs_1']))\n"
        "cols = ['mean', 'std', 'min', 'p5', 'p50', 'p95', 'max']\n"
        "print(dif['0_vs_1']['global'][cols].to_string(float_format='{:.3g}'.format))"},
    {'t': 'md', 'x': {
        'es': "La mediana del cambio es casi cero, pero los extremos no: hay casos en los que el "
              "stage 1 movió bastante la solución. La tabla `per_case` dice cuáles: en Cp, los tres "
              "casos con α ≈ 0 cambian menos de 0,14 en cualquier punto; los de α > 4°, hasta 1,88 "
              "(caso 255). Con "
              "`paired_test='wilcoxon'` (o `'ttest'`) añade, por caso, un test pareado entre los "
              "valores de los dos stages. Los puntos vecinos de una malla no son independientes, así "
              "que el p-valor sale demasiado pequeño: sirve para comparar casos entre sí, no como "
              "probabilidad.",
        'en': "The median change is almost zero, but the extremes are not: in some cases stage 1 "
              "moved the solution quite a lot. The `per_case` table says which: in Cp, the three "
              "cases with α ≈ 0 change less than 0.14 at any point; those with α > 4°, up to 1.88 "
              "(case 255). With "
              "`paired_test='wilcoxon'` (or `'ttest'`) it adds, per case, a paired test between the "
              "values of both stages. Neighbouring mesh points are not independent, so the p-value "
              "comes out too small: use it to compare cases with each other, not as a probability."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        f"dif = r5.stats.stage_difference_stats(id_group='3', stages=(0, 1), variables='{CP}',\n"
        "                                       paired_test='wilcoxon')\n"
        "t = dif['0_vs_1']['per_case'].reset_index()\n"
        "t['case'] = [casos[j] for j in t.case_idx]\n"
        "t['max|diff|'] = t[['min', 'max']].abs().max(axis=1)\n"
        "print(t[['case_idx', 'case', 'mean', 'std', 'max|diff|', 'test_stat', 'test_pvalue']]\n"
        "      .to_string(index=False, float_format='{:.3g}'.format))"},
    {'t': 'md', 'x': {
        'es': "Con `diff_mode='relative'` el cambio es relativo al stage a, y `store_raw_diff=True` "
              "guarda la matriz de diferencias (n_celdas, n_casos) para dibujarla o analizarla "
              "aparte. Las celdas con Cp ≈ 0 disparan el cambio relativo (de ahí `relative_eps`), "
              "así que aquí es más útil para `YPlusFirstCell`, que nunca es cero. Su mediana sube un 30 % "
              "del stage 0 al 1:",
        'en': "With `diff_mode='relative'` the change is relative to stage a, and "
              "`store_raw_diff=True` keeps the (n_cells, n_cases) difference matrix to plot or "
              "analyse it separately. Cells with Cp ≈ 0 blow up the relative change (hence "
              "`relative_eps`), so here it is more useful for `YPlusFirstCell`, which is never zero. Its median goes up "
              "30 % from stage 0 to 1:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "rel = r5.stats.stage_difference_stats(id_group='3', stages=(0, 1), diff_mode='relative',\n"
        "                                      variables='BoundaryValues_YPlusFirstCell',\n"
        "                                      store_raw_diff=True)['0_vs_1']\n"
        "print(rel['global'][['mean', 'p5', 'p50', 'p95', 'n_points', 'n_cases']].to_string(float_format='{:.3g}'.format))\n"
        "print('raw_diff:', {k: v.shape for k, v in rel['raw_diff'].items()})\n"
        "print('guardado en db.stage_diff_results:', list(r5.stage_diff_results))"},

    # ── stage_difference_stats_variable ───────────────────────────────────
    {'t': 'method', 'name': 'stage_difference_stats_variable', 'x': {
        'es': "Una sola variable entre stages: dónde cambia (sobre la geometría) y en qué casos (en el espacio de diseño).",
        'en': "One variable between stages: where it changes (on the geometry) and in which cases (in design space)."}},
    {'t': 'md', 'x': {
        'es': "Calcula la misma diferencia que el método anterior para **una** variable y la "
              "ordena de tres maneras: `by_point` (una fila por punto y caso), `by_case` (métricas "
              "por caso: `max_diff`, `L_2_diff`, `mean_diff`… junto a sus variables de diseño) y "
              "`by_bin_stats` (estadísticos por tramo de la coordenada `coord_idx`, partida en "
              "`n_coord_bins` cuantiles). Las figuras se piden con `plots={...}`: `boxplot` y "
              "`violinplot` (diferencia por tramo de coordenada), `scatter` (métrica por caso en el "
              "espacio de diseño), `histogram` e `histogram2D`.",
        'en': "It computes the same difference as the previous method for **one** variable and "
              "arranges it three ways: `by_point` (one row per point and case), `by_case` (per-case "
              "metrics: `max_diff`, `L_2_diff`, `mean_diff`… next to its design variables) and "
              "`by_bin_stats` (statistics per slice of coordinate `coord_idx`, split into "
              "`n_coord_bins` quantiles). Figures are asked for with `plots={...}`: `boxplot` and "
              "`violinplot` (difference per coordinate slice), `scatter` (per-case metric in design "
              "space), `histogram` and `histogram2D`."}},
    {'t': 'flow', 'in': ["Vars['0'][var] · Vars['1'][var]", 'Coord[:, coord_idx]', 'FlCc'],
     'op': 'stage_difference_stats_variable(id_group, stages, variable, plots)',
     'out': ["{'0_vs_1': {'by_point', 'by_case', 'by_bin_stats'}}", 'boxplot · scatter · histogram…',
             'db.stage_diff_variable_results']},
    {'t': 'code', 'ds': 'rans5', 'x':
        f"sv = r5.stats.stage_difference_stats_variable(\n"
        f"    id_group='3', stages=(0, 1), variable='{CP}',\n"
        "    coord_idx=0, n_coord_bins=10, case_metric='max_abs_diff', figsize=(8, 3.6),\n"
        "    plots={'boxplot': True, 'scatter': True},\n"
        "    kwargs_plots={'boxplot': {'marker_size': 2}})\n"
        "r = sv['0_vs_1']\n"
        "print({k: v.shape for k, v in r.items()})\n"
        "print(r['by_case'][['case_idx', 'df_case_idx', 'aoa', 'mach', 'max_abs_diff', 'L_2_diff']]\n"
        "      .to_string(index=False, float_format='{:.3g}'.format))"},
    {'t': 'md', 'x': {
        'es': "El boxplot reparte los puntos de todos los casos en 10 tramos de x con casi el mismo "
              "número de celdas cada uno: los cambios grandes se concentran en el primer tramo, el "
              "del borde de ataque, donde está el pico de succión. El scatter pone cada caso en "
              "(α, M) coloreado por su `max_abs_diff`, con el número del caso en `df_cases` "
              "(`df_case_idx`). La tabla por tramos, con algunas de sus columnas:",
        'en': "The boxplot splits the points of every case into 10 slices of x with almost the same "
              "number of cells each: the large changes gather in the first slice, the leading edge, "
              "where the suction peak is. The scatter places every case in (α, M) coloured by its "
              "`max_abs_diff`, with its case number in `df_cases` (`df_case_idx`). The per-slice "
              "table, with some of its columns:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "print(r['by_bin_stats'][['coord_bin', 'n_points', 'median', 'iqr', 'abs_max', 'rms', 'outlier_percent']]\n"
        "      .to_string(index=False, float_format='{:.3g}'.format))"},
    {'t': 'md', 'x': {
        'es': "Con `save_dir` las figuras no se muestran: se guardan en esa carpeta, y además se "
              "escribe un `.npz` con las tres tablas, cuyo nombre lleva `db.name` con los espacios "
              "y signos cambiados por `_` (`FRODO_Database` por defecto). Aquí con el histograma, "
              "en una carpeta temporal:",
        'en': "With `save_dir` the figures are not shown: they are saved in that folder, and an "
              "`.npz` with the three tables is written too, named after `db.name` with spaces and "
              "signs turned into `_` (`FRODO_Database` by default). Here with the histogram, in a "
              "temporary folder:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, tempfile\n"
        "tmp = tempfile.mkdtemp()\n"
        "r5.stats.stage_difference_stats_variable(\n"
        "    id_group='3', stages=(0, 1), variable='BoundaryValues_CoefSkinFrictionTangential',\n"
        "    plots={'histogram': True, 'boxplot': True}, figsize=(7, 3.5), save_dir=tmp)\n"
        "print(sorted(os.listdir(tmp)))"},
]
