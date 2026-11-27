KEY = ('formats', 'CODA_SINGLE', 'residuals')

INTRO = {
    'es': "CODA_SINGLE usa **la misma clase de residuals que CODA** (`CODAResiduals`): los "
          "monitores `.dat` de cada carpeta no dependen de que la malla sea común o no. Aquí "
          "cada caso es una malla, así que estas herramientas responden a la pregunta previa "
          "a todo GCI: **¿convergió cada malla?** Las que lanzan o vigilan cálculos "
          "(`plot_state_calculation`, `restart_stalled_cases`, `monitor_cases`) se documentan "
          "en la pestaña CODA.",
    'en': "CODA_SINGLE uses **the same residuals class as CODA** (`CODAResiduals`): each "
          "folder's `.dat` monitors do not care whether the mesh is shared. Here every case is "
          "one mesh, so these tools answer the question that comes before any GCI: **did each "
          "mesh converge?** Those that launch or watch runs (`plot_state_calculation`, "
          "`restart_stalled_cases`, `monitor_cases`) are documented in the CODA tab.",
}

DATASETS = [
    {'id': 'sup', 'x': {
        'es': "`GCI/aoa_0.022_m_1.386`: perfil TIFON supersónico (M = 1,39, α ≈ 0°), 11 mallas, "
              "dos etapas cada una.",
        'en': "`GCI/aoa_0.022_m_1.386`: supersonic TIFON aerofoil (M = 1.39, α ≈ 0°), 11 meshes, "
              "two stages each."}},
    {'id': 'sub', 'x': {
        'es': "`GCI/aoa_3.303_m_0.541`: mismo perfil y mallas, subsónico (M = 0,54, α = 3,3°).",
        'en': "`GCI/aoa_3.303_m_0.541`: same aerofoil and meshes, subsonic (M = 0.54, α = 3.3°)."}},
]

GCI = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/GCI'"

CELLS = [
    # ── get_df_residuals_from_case ────────────────────────────────────────
    {'t': 'method', 'name': 'get_df_residuals_from_case', 'x': {
        'es': "La historia de residuos de una malla, todas sus etapas seguidas.",
        'en': "The residual history of one mesh, all its stages in a row."}},
    {'t': 'md', 'x': {
        'es': "Lee tres monitores por etapa: `TimeIntegration` (residuos), "
              "`stage<s>InitialResidual` (r0) y `CFLRamp` (escalas). Añade dos columnas por "
              "residuo: `_norm = r/r0` y `_scaled = r/S`, más `stage` y `total_iterations` "
              "(contador continuo entre etapas). El caso se da por nombre de carpeta o por "
              "`case_idx`.",
        'en': "Reads three monitors per stage: `TimeIntegration` (residuals), "
              "`stage<s>InitialResidual` (r0) and `CFLRamp` (scales). Adds two columns per "
              "residual: `_norm = r/r0` and `_scaled = r/S`, plus `stage` and "
              "`total_iterations` (a counter running across stages). The case is given by folder "
              "name or by `case_idx`."}},
    {'t': 'flow',
     'in': ['output_<s>__monitors_TimeIntegration.dat', '…stage<s>InitialResidual.dat · …CFLRamp.dat'],
     'op': 'get_df_residuals_from_case(case_name | case_idx, stage)',
     'out': ['DataFrame: <res> · <res>_norm · <res>_scaled · stage · total_iterations']},
    {'t': 'code', 'ds': 'sup', 'x':
        "import warnings\n"
        "from FotR import FRODO\n\n"
        f"GCI = {GCI}\n"
        "warnings.simplefilter('ignore')\n"
        "sup = FRODO(root_dir=f'{GCI}/aoa_0.022_m_1.386', format='CODA_SINGLE')\n"
        "sub = FRODO(root_dir=f'{GCI}/aoa_3.303_m_0.541', format='CODA_SINGLE')\n\n"
        "df = sup.residuals.get_df_residuals_from_case(case_name='f1')\n"
        "print(df.shape, '| filas por etapa:', df.groupby('stage').size().to_dict())\n"
        "cols = ['stage', 'Iteration', 'total_iterations', 'DensityResidual_norm',\n"
        "        'MomentumXResidual_norm', 'MomentumYResidual_norm']\n"
        "print(df[cols].tail(3).to_string(index=False))"},
    {'t': 'md', 'x': {
        'es': "`MomentumYResidual_norm` se queda cerca de 1 mientras el resto baja de 1e-5: el "
              "caso es una malla 2D extruida y la ecuación de cantidad de movimiento en y "
              "(envergadura) no tiene nada que resolver. Por eso los criterios de convergencia "
              "la excluyen por defecto.",
        'en': "`MomentumYResidual_norm` stays near 1 while the rest drop below 1e-5: the case is an "
              "extruded 2D mesh and the y (spanwise) momentum equation has nothing to solve. "
              "That is why the convergence criteria exclude it by default."}},

    # ── plot_residuals_from_case ──────────────────────────────────────────
    {'t': 'method', 'name': 'plot_residuals_from_case', 'x': {
        'es': "La misma historia, dibujada, con el CFL debajo.",
        'en': "The same history, drawn, with the CFL below."}},
    {'t': 'flow', 'in': ['get_df_residuals_from_case()'],
     'op': "plot_residuals_from_case(case, stage, mode='absolute'|'norm'|'scaled')",
     'out': ['figura: residuos (log) + CFL (save_dir= para guardarla)']},
    {'t': 'code', 'ds': 'sup', 'x':
        "sup.residuals.plot_residuals_from_case(case_name='f1', mode='norm', figsize=(7.5, 4))"},
    {'t': 'md', 'x': {
        'es': "En la etapa 0 (unas 560 primeras iteraciones) los residuos bajan 4–5 décadas. La "
              "etapa 1 arranca más alta, se mantiene arriba mientras el CFL sube despacio y solo "
              "cae hasta 1e-6 en las últimas ~600 iteraciones, cuando el CFL llega a 100. "
              "`MomentumY` no se dibuja.",
        'en': "In stage 0 (the first ~560 iterations) the residuals drop 4–5 decades. Stage 1 "
              "starts higher, stays up while the CFL climbs slowly and only falls to 1e-6 in the "
              "last ~600 iterations, once the CFL reaches 100. `MomentumY` is not drawn."}},

    # ── get_all_final_residuals ───────────────────────────────────────────
    {'t': 'method', 'name': 'get_all_final_residuals', 'x': {
        'es': "La última fila de residuos de cada malla, en una tabla.",
        'en': "The last residual row of every mesh, in one table."}},
    {'t': 'md', 'x': {
        'es': "Una fila por caso con sus design vars. `only_finished=True` salta los que no "
              "tienen todas las etapas. **Ojo**: `load_in_metadata=True` (por defecto) escribe "
              "`metadata/all_final_residuals.csv` en la base; aquí se pasa `False` para no tocar "
              "los datos.",
        'en': "One row per case with its design vars. `only_finished=True` skips those without "
              "every stage. **Note**: `load_in_metadata=True` (default) writes "
              "`metadata/all_final_residuals.csv` into the database; here `False` is passed so "
              "the data are not touched."}},
    {'t': 'flow', 'in': ['un historial por caso'], 'op': 'get_all_final_residuals(stage, only_finished)',
     'out': ['DataFrame: una fila por malla', 'metadata/all_final_residuals.csv (si load_in_metadata)']},
    {'t': 'code', 'ds': 'sup', 'x':
        "fin = sup.residuals.get_all_final_residuals(stage=[1], load_in_metadata=False)\n"
        "cols = ['mesh', 'Iteration', 'DensityResidual_norm', 'EnergyStagnationDensityResidual_norm',\n"
        "        'TurbulentSANuTildeDensityResidual_norm']\n"
        "out = fin[cols].sort_values('mesh')\n"
        "out['mesh'] = out['mesh'].map('{:g}'.format)\n"
        "out['Iteration'] = out['Iteration'].astype(int)\n"
        "out.columns = ['mesh', 'iter', 'rho_norm', 'rhoE_norm', 'SA_norm']\n"
        "print(out.to_string(index=False, float_format='%.1e'))"},
    {'t': 'md', 'x': {
        'es': "`f3` y `f6` acaban con residuos normalizados por encima de 1 tras unas 15 000 "
              "iteraciones: no convergieron. El resto llega a 1e-5 o menos (`f10`, en solo 118 "
              "iteraciones de la etapa 1).",
        'en': "`f3` and `f6` end with normalised residuals above 1 after about 15 000 "
              "iterations: they did not converge. The rest reach 1e-5 or below (`f10` in only "
              "118 stage-1 iterations)."}},

    # ── update_converged_state ────────────────────────────────────────────
    {'t': 'method', 'name': 'update_converged_state', 'x': {
        'es': "Marca en `df_state` qué mallas convergieron, con un umbral.",
        'en': "Marks in `df_state` which meshes converged, by a threshold."}},
    {'t': 'md', 'x': {
        'es': "Un caso converge si **todos** sus residuos `_norm` finales (salvo los de "
              "`exclude_residuals`, por defecto `MomentumYResidual`) están por debajo de "
              "`threshold`. Escribe `Converged` (0/1) en `df_state`. Es el filtro que hay que "
              "pasar antes del GCI (pestaña stats).",
        'en': "A case converges if **all** its final `_norm` residuals (except those in "
              "`exclude_residuals`, `MomentumYResidual` by default) are below `threshold`. It "
              "writes `Converged` (0/1) in `df_state`. It is the filter to apply before the GCI "
              "(stats tab)."}},
    {'t': 'flow', 'in': ['residuos finales _norm', 'threshold · exclude_residuals'],
     'op': 'update_converged_state(threshold)', 'out': ["df_state['Converged']"]},
    {'t': 'code', 'ds': 'sup', 'x':
        "for name, db in (('sup', sup), ('sub', sub)):\n"
        "    for thr in (1e-4, 1e-5):\n"
        "        db.residuals.update_converged_state(threshold=thr)\n"
        "        no = db.df_state.loc[db.df_state['Converged'] == 0, 'folder'].tolist()\n"
        "        print(f'{name} umbral {thr:.0e}: {11 - len(no)}/11 convergidas, no: {no}')"},

    # ── plot_all_final_residuals ──────────────────────────────────────────
    {'t': 'method', 'name': 'plot_all_final_residuals', 'x': {
        'es': "Los residuos finales de todas las mallas, frente al factor de malla.",
        'en': "The final residuals of every mesh, against the mesh factor."}},
    {'t': 'md', 'x': {
        'es': "Con una sola design var que varíe (aquí `mesh`), el gráfico es una curva por "
              "residuo frente a esa variable, en eje log si abarca más de una década. Estrella = "
              "convergido según `lim_converged` (su propio umbral, no la columna `Converged`); "
              "círculo = no. Los números arriba son los `case_idx`. Una figura por etapa.",
        'en': "With a single varying design var (here `mesh`), the plot is one curve per "
              "residual against that variable, on a log axis if it spans more than a decade. "
              "Star = converged by `lim_converged` (its own threshold, not the `Converged` "
              "column); circle = not. The numbers on top are the `case_idx`. One figure per "
              "stage."}},
    {'t': 'flow', 'in': ['get_all_final_residuals()'], 'op': "plot_all_final_residuals(mode, stage, lim_converged)",
     'out': ['una figura por etapa']},
    {'t': 'code', 'ds': 'sup', 'x':
        "sup.residuals.plot_all_final_residuals(mode='norm', stage=[1], lim_converged=1e-4,\n"
        "                                       figsize=(7.5, 3.8))"},

    # ── get_df_metrics ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'get_df_metrics', 'x': {
        'es': "Media y varianza de los coeficientes integrales al final de cada etapa, por malla.",
        'en': "Mean and variance of the integral coefficients at the end of each stage, per mesh."}},
    {'t': 'md', 'x': {
        'es': "Para cada caso y etapa lee `*_wall_boundary_integrals.dat` y promedia las "
              "últimas `iter_var` filas. Devuelve `df_state` ampliado con `<var>_mean_stage<s>` "
              "y `<var>_var_stage<s>`, además de los residuos finales. Es la tabla que alimenta "
              "`stats.richardson`. `save=False` para no escribir `metadata/df_post.csv`.",
        'en': "For each case and stage it reads `*_wall_boundary_integrals.dat` and averages the "
              "last `iter_var` rows. It returns `df_state` extended with `<var>_mean_stage<s>` "
              "and `<var>_var_stage<s>`, plus the final residuals. It is the table that feeds "
              "`stats.richardson`. `save=False` so that `metadata/df_post.csv` is not written."}},
    {'t': 'flow', 'in': ['output_<s>__monitors_wall_boundary_integrals.dat'],
     'op': 'get_df_metrics(var_metrics, iter_var)',
     'out': ['df_state + <var>_mean_stage<s> · <var>_var_stage<s>']},
    {'t': 'code', 'ds': 'sub', 'x':
        "import matplotlib.pyplot as plt\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "for name, db in (('sub', sub), ('sup', sup)):\n"
        "    m = db.residuals.get_df_metrics(var_metrics=['CoefLift', 'CoefDrag'], iter_var=1000, save=False)\n"
        "    if name == 'sub':\n"
        "        print(m[['folder', 'mesh', 'CoefLift_mean_stage1', 'CoefDrag_mean_stage1',\n"
        "                 'CoefDrag_var_stage1']].to_string(index=False, float_format='%.3g'))\n"
        "    ax.semilogx(m['mesh'], m['CoefDrag_mean_stage1'], 'o-', label=f\"{name}: M = {m['mach'].iloc[0]:.2f}\")\n"
        "ax.set(xlabel='factor de malla f', ylabel='CoefDrag (media etapa 1)')\n"
        "ax.legend(fontsize=8)"},

    # ── integrals_convergence_criteria ────────────────────────────────────
    {'t': 'method', 'name': 'integrals_convergence_criteria', 'x': {
        'es': "Media y desviación de las integrales en las últimas iteraciones, por caso.",
        'en': "Mean and deviation of the integrals over the last iterations, per case."}},
    {'t': 'md', 'x': {
        'es': "Devuelve dos tablas `(medias, desviaciones)`, una fila por caso, filtrando "
              "opcionalmente por terminados o convergidos. La desviación de las últimas "
              "iteraciones dice si la integral ya está quieta. A diferencia de "
              "`get_df_metrics`, **junta los monitores de todas las etapas** antes de tomar "
              "las últimas `iterations_back` filas.",
        'en': "Returns two tables `(means, deviations)`, one row per case, optionally filtered "
              "to finished or converged cases. The deviation over the last iterations tells "
              "whether the integral has settled. Unlike `get_df_metrics`, it **joins the "
              "monitors of every stage** before taking the last `iterations_back` rows."}},
    {'t': 'flow', 'in': ['*_wall_boundary_integrals.dat (todas las etapas)'],
     'op': 'integrals_convergence_criteria(iterations_back, only_converged)',
     'out': ['(result_mean, result_std): una fila por caso']},
    {'t': 'code', 'ds': 'sub', 'x':
        "mean, std = sub.residuals.integrals_convergence_criteria(iterations_back=1000)\n"
        "t = mean[['mesh', 'CoefDrag', 'CoefLift']].join(std[['CoefDrag']], rsuffix='_std')\n"
        "print(t.sort_values('mesh').to_string(index=False, float_format='%.3g'))"},
    {'t': 'md', 'x': {
        'es': "Cuidado con `f10`: da `CoefDrag ≈ 0,153` aquí y `0,0958` con `get_df_metrics`. "
              "Su etapa 1 solo tiene unas 480 iteraciones, así que las últimas 1000 filas "
              "incluyen el final de la etapa 0. Con mallas que convergen rápido conviene bajar "
              "`iterations_back` o usar `get_df_metrics`, que separa por etapa.",
        'en': "Watch `f10`: it gives `CoefDrag ≈ 0.153` here and `0.0958` with `get_df_metrics`. "
              "Its stage 1 only has about 480 iterations, so the last 1000 rows include the end "
              "of stage 0. With meshes that converge fast, lower `iterations_back` or use "
              "`get_df_metrics`, which splits by stage."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "import pandas as pd\n"
        "path = sub.sim_metadata['f10']['path']\n"
        "for s in (0, 1):\n"
        "    d = pd.read_csv(f'{path}/output_{s}__monitors_wall_boundary_integrals.dat', sep=r'\\s+', comment='#')\n"
        "    print(f'etapa {s}: {len(d)} filas')"},

    {'t': 'note', 'x': {
        'es': "`plot_state_calculation` (paneles leídos de los `-out.txt`), "
              "`restart_stalled_cases` (relanza casos atascados) y `monitor_cases` (monitor web "
              "en directo) funcionan igual en CODA_SINGLE; están documentados en la pestaña "
              "residuals de CODA.",
        'en': "`plot_state_calculation` (panels read from the `-out.txt` logs), "
              "`restart_stalled_cases` (relaunches stalled cases) and `monitor_cases` (live web "
              "monitor) work the same in CODA_SINGLE; they are documented in CODA's residuals "
              "tab."}},
]
