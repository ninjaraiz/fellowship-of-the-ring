KEY = ('formats', 'CODA', 'residuals')

INTRO = {
    'es': "Los residuals de CODA leen lo que el solver escribe en cada carpeta de caso: los "
          "monitores `.dat` de cada stage (residuos, CFL, integrales de pared) y el log de Slurm "
          "`-out.txt`. Con eso se ve si un caso ha convergido, se resume una campaña entera, se "
          "preparan reinicios y se siguen casos en directo.",
    'en': "CODA residuals read what the solver writes in every case folder: the `.dat` monitors "
          "of each stage (residuals, CFL, wall integrals) and the Slurm log `-out.txt`. With "
          "that you see whether a case converged, summarise a whole campaign, prepare restarts "
          "and follow cases live.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: perfil 2D, 280 casos en (`aoa`, `mach`), dos stages. 93 casos "
              "se relanzaron (tienen `ci.h5` y dos logs `-out.txt`).",
        'en': "`data_TIFON/rans5`: 2D airfoil, 280 cases in (`aoa`, `mach`), two stages. 93 cases "
              "were relaunched (they have `ci.h5` and two `-out.txt` logs)."}},
    {'id': 'transonic', 'x': {
        'es': "`data_TIFON/rans3_transonic_1`: el mismo perfil, 80 casos transónicos, dos stages "
              "terminados en todos.",
        'en': "`data_TIFON/rans3_transonic_1`: the same airfoil, 80 transonic cases, two stages "
              "finished in all of them."}},
]

R5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5'"
T1 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans3_transonic_1'"

CELLS = [
    # ── get_df_residuals_from_case ────────────────────────────────────────
    {'t': 'method', 'name': 'get_df_residuals_from_case', 'x': {
        'es': "La historia de residuos de un caso, todos sus stages seguidos, como DataFrame.",
        'en': "The residual history of one case, all its stages in a row, as a DataFrame."}},
    {'t': 'md', 'x': {
        'es': "Por cada stage lee tres monitores: `TimeIntegration` (el residuo `r`), "
              "`stage<s>InitialResidual` (`r0`) y `CFLRamp` (la escala `S`). Añade dos columnas "
              "por residuo: `_norm` = r / r0 y `_scaled` = r / S. `total_iterations` cuenta las "
              "filas de todos los stages seguidos. El caso se da por `case_idx` (fila de "
              "`df_state`) o por `case_name` (carpeta).",
        'en': "For every stage it reads three monitors: `TimeIntegration` (the residual `r`), "
              "`stage<s>InitialResidual` (`r0`) and `CFLRamp` (the scale `S`). It adds two "
              "columns per residual: `_norm` = r / r0 and `_scaled` = r / S. `total_iterations` "
              "counts the rows of all stages in a row. The case is given by `case_idx` (row of "
              "`df_state`) or by `case_name` (folder)."}},
    {'t': 'flow',
     'in': ['output_<s>__monitors_TimeIntegration.dat', 'output_<s>__monitors_stage<s>InitialResidual.dat',
            'output_<s>__monitors_CFLRamp.dat'],
     'op': 'get_df_residuals_from_case(case_idx, stage)',
     'out': ['DataFrame: <res> · <res>_norm · <res>_scaled · stage · total_iterations']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "from FotR import FRODO\n\n"
        f"rans5 = FRODO(root_dir={R5}, format='CODA')\n"
        "print(rans5.reader.case_per_idx(3))\n"
        "df = rans5.residuals.get_df_residuals_from_case(case_idx=3)\n"
        "print(df.shape, '| filas por stage:', df.groupby('stage').size().to_dict())\n"
        "cols = ['stage', 'Iteration', 'total_iterations', 'DensityResidual',\n"
        "        'DensityResidual_norm', 'DensityResidual_scaled']\n"
        "print(df[cols].iloc[[0, 1, -2, -1]].to_string())"},
    {'t': 'md', 'x': {
        'es': "`Iteration` vuelve a empezar en cada stage; `total_iterations` no. En la "
              "iteración 0 la escala `S` es nula y `_scaled` sale `inf`. `MomentumY` es la "
              "dirección normal al plano de este caso 2D: su residuo es ruido numérico (~1e-13) y "
              "su `_norm` no significa nada (aquí, ~1e15). Por eso los criterios de convergencia "
              "de esta clase lo excluyen.",
        'en': "`Iteration` starts again at every stage; `total_iterations` does not. At "
              "iteration 0 the scale `S` is zero and `_scaled` comes out `inf`. `MomentumY` is "
              "the direction normal to the plane of this 2D case: its residual is numerical noise "
              "(~1e-13) and its `_norm` means nothing (here, ~1e15). That is why the convergence "
              "criteria of this class leave it out."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "last = df.iloc[-1]\n"
        "print(f\"MomentumYResidual = {last['MomentumYResidual']:.1e}   _norm = {last['MomentumYResidual_norm']:.1e}\")\n"
        "solo0 = rans5.residuals.get_df_residuals_from_case(case_name='aoa_0.1003_mach_0.9233', stage=[0])\n"
        "print('solo stage 0:', solo0.shape)"},

    # ── get_df_residuals_from_txt ─────────────────────────────────────────
    {'t': 'method', 'name': 'get_df_residuals_from_txt', 'x': {
        'es': "Los residuos sacados del log de Slurm `-out.txt`, no de los `.dat`.",
        'en': "The residuals taken from the Slurm log `-out.txt`, not from the `.dat` files."}},
    {'t': 'md', 'x': {
        'es': "CODA solo escribe los `.dat` al terminar cada stage; el `-out.txt` crece mientras "
              "corre. Este método lo lee línea a línea con una expresión regular y devuelve "
              "iteración, CFL y tres residuos (densidad, momento, energía). Se le pasa la "
              "**carpeta** del caso. Si hay varios logs (un caso reiniciado), `txt_from_end=1` "
              "lee el último y `txt_from_end=2` el anterior. Es estático: no necesita `FRODO`.",
        'en': "CODA only writes the `.dat` files when each stage ends; the `-out.txt` grows while "
              "it runs. This method reads it line by line with a regular expression and returns "
              "iteration, CFL and three residuals (density, momentum, energy). It takes the case "
              "**folder**. If there are several logs (a restarted case), `txt_from_end=1` reads "
              "the last one and `txt_from_end=2` the one before. It is static: it does not need "
              "`FRODO`."}},
    {'t': 'flow', 'in': ['<caso>/*-out.txt  (log de Slurm)'],
     'op': 'get_df_residuals_from_txt(case_path, txt_from_end)',
     'out': ['DataFrame: iters · cfl · rho_res · mom_res · energ_res']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import matplotlib.pyplot as plt\n\n"
        "path = rans5.sim_metadata['aoa_0.1003_mach_0.9233']['path']\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "for k, label in ((2, 'primer log (atascado)'), (1, 'último log (reinicio)')):\n"
        "    t = rans5.residuals.get_df_residuals_from_txt(path, verbose=False, txt_from_end=k)\n"
        "    print(f'txt_from_end={k}:', t.shape, '| última fila:', t.iloc[-1].round(8).to_dict())\n"
        "    ax.semilogy(t['iters'], t['rho_res'], lw=0.8, label=label)\n"
        "ax.set(xlabel='iteración del log', ylabel='rho_res', title='aoa_0.1003_mach_0.9233')\n"
        "ax.legend()"},
    {'t': 'md', 'x': {
        'es': "El primer log tiene los dos stages: ~500 iteraciones del stage 0 y las 10 000 del "
              "límite del stage 1, que acaba con `rho_res` ≈ 3e-2. El reinicio solo corre el "
              "stage 1 y para a las 1652 iteraciones. Cada log cuenta las iteraciones desde su "
              "propio arranque.",
        'en': "The first log holds both stages: ~500 iterations of stage 0 and the 10,000 of the "
              "stage 1 limit, which ends with `rho_res` ≈ 3e-2. The restart only runs stage 1 and "
              "stops after 1652 iterations. Each log counts iterations from its own start."}},

    # ── plot_residuals_from_case ──────────────────────────────────────────
    {'t': 'method', 'name': 'plot_residuals_from_case', 'x': {
        'es': "La historia de residuos de un caso, dibujada, con el CFL debajo.",
        'en': "The residual history of one case, drawn, with the CFL below."}},
    {'t': 'md', 'x': {
        'es': "Usa `get_df_residuals_from_case` y dibuja las columnas de un `mode`: `'scaled'` "
              "(por defecto), `'norm'` o `'absolute'`, frente a `total_iterations`. Los "
              "`**kwargs` van a `plt.subplots` (por ejemplo `figsize`). Con `save_dir` guarda el "
              "PNG en vez de mostrarlo.",
        'en': "It uses `get_df_residuals_from_case` and draws the columns of one `mode`: "
              "`'scaled'` (default), `'norm'` or `'absolute'`, against `total_iterations`. The "
              "`**kwargs` go to `plt.subplots` (for example `figsize`). With `save_dir` it saves "
              "the PNG instead of showing it."}},
    {'t': 'flow', 'in': ['get_df_residuals_from_case()'], 'op': 'plot_residuals_from_case(case, mode)',
     'out': ['figura: residuos + CFL']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "rans5.residuals.plot_residuals_from_case(case_idx=3, mode='norm', figsize=(8, 4.5))"},

    # ── get_all_final_residuals ───────────────────────────────────────────
    {'t': 'method', 'name': 'get_all_final_residuals', 'x': {
        'es': "La última fila de residuos de cada caso, en una tabla con sus variables de diseño.",
        'en': "The last residual row of every case, in one table with its design variables."}},
    {'t': 'md', 'x': {
        'es': "Recorre `sim_metadata`, llama a `get_df_residuals_from_case` y se queda con la "
              "última fila. Con `only_finished=True` (por defecto) salta los casos con menos "
              "stages que `num_stages`. Con `load_in_metadata=True` (por defecto) **escribe** "
              "`metadata/all_final_residuals.csv`: aquí se pone a `False` para no tocar la base.",
        'en': "It walks `sim_metadata`, calls `get_df_residuals_from_case` and keeps the last "
              "row. With `only_finished=True` (default) it skips cases with fewer stages than "
              "`num_stages`. With `load_in_metadata=True` (default) it **writes** "
              "`metadata/all_final_residuals.csv`: here it is set to `False` so the database is "
              "not touched."}},
    {'t': 'flow', 'in': ['un caso → última fila'], 'op': 'get_all_final_residuals(stage, subset)',
     'out': ['DataFrame: una fila por caso', 'metadata/all_final_residuals.csv (si load_in_metadata)']},
    {'t': 'code', 'ds': 'transonic', 'x':
        f"tr = FRODO(root_dir={T1}, format='CODA')\n"
        "fin = tr.residuals.get_all_final_residuals(load_in_metadata=False)\n"
        "print(fin.shape)\n"
        "print(fin[['aoa', 'mach', 'stage', 'total_iterations', 'DensityResidual_norm',\n"
        "           'EnergyStagnationDensityResidual_norm']].head(4).to_string())"},
    {'t': 'md', 'x': {
        'es': "Con `subset` solo entran los casos de un subconjunto definido antes con "
              "`define_subset`. Así se resume una parte de rans5 sin leer sus 280 casos:",
        'en': "With `subset` only the cases of a subset defined earlier with `define_subset` "
              "enter. That way part of rans5 is summarised without reading its 280 cases:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "rans5.define_subset(name='supersonico', cases_idx=list(rans5.df_state.query('mach > 1.4').index))\n"
        "fin5 = rans5.residuals.get_all_final_residuals(subset='supersonico', load_in_metadata=False)\n"
        "print(fin5[['aoa', 'mach', 'total_iterations', 'DensityResidual_norm']].round(6).to_string())"},

    # ── update_converged_state ────────────────────────────────────────────
    {'t': 'method', 'name': 'update_converged_state', 'x': {
        'es': "Marca en `df_state` qué casos han convergido según un umbral.",
        'en': "Marks in `df_state` which cases converged, by a threshold."}},
    {'t': 'md', 'x': {
        'es': "Un caso converge si **todos** sus residuos `_norm` finales están por debajo de "
              "`threshold` (1e-4 por defecto), salvo los de `exclude_residuals` (por defecto "
              "`MomentumYResidual`). Escribe la columna `Converged` (0/1) en `df_state`. Solo "
              "cuenta los casos terminados.",
        'en': "A case converges if **all** its final `_norm` residuals are below `threshold` "
              "(1e-4 by default), except those in `exclude_residuals` (by default "
              "`MomentumYResidual`). It writes the column `Converged` (0/1) in `df_state`. Only "
              "finished cases count."}},
    {'t': 'flow', 'in': ['get_all_final_residuals()', 'threshold'], 'op': 'update_converged_state()',
     'out': ["df_state['Converged']"]},
    {'t': 'code', 'ds': 'transonic', 'x':
        "for th in (1e-4, 1e-5):\n"
        "    tr.residuals.update_converged_state(threshold=th)\n"
        "    print(f'threshold={th:g}:', tr.df_state['Converged'].value_counts().to_dict())\n"
        "print(tr.df_state[['folder', 'Converged']].head(3).to_string())"},

    # ── dos normalizaciones ──────────────────────────────────────────────
    {'t': 'h', 'x': {'es': "Dos normalizaciones del residuo", 'en': "Two residual normalisations"}},
    {'t': 'md', 'x': {
        'es': "`_norm` divide por el `r0` que CODA escribe al empezar **cada stage**. El paper de la "
              "base TIFON (`examples/TIFON_paper/fig3_convergence.py`) mide otra cosa: la reducción "
              "respecto al residuo de corriente libre, el de la primera iteración del stage 0. Las "
              "dos coinciden solo si el `r0` del stage 1 es ese residuo de corriente libre, y eso "
              "depende de cómo se lanzó el caso. La celda calcula las dos en los 280 casos de rans5, "
              "con el máximo de momento y energía, como el paper.",
        'en': "`_norm` divides by the `r0` CODA writes at the start of **every stage**. The paper of "
              "the TIFON database (`examples/TIFON_paper/fig3_convergence.py`) measures something "
              "else: the reduction from the free-stream residual, the one of the first iteration of "
              "stage 0. Both agree only if the `r0` of stage 1 is that free-stream residual, and that "
              "depends on how the case was launched. The cell computes both on the 280 cases of "
              "rans5, with the maximum of momentum and energy, as the paper does."}},
    {'t': 'flow', 'in': ['stage 0: r(primera iteración)', 'stage 1: r(última) · r0 del stage 1'],
     'op': 'r / r0  frente a  r / r_libre',
     'out': ['_norm (por stage)', 'reducción respecto a corriente libre']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import numpy as np\n"
        "import pandas as pd\n"
        "from FotR.solver_tools.coda_log import find_logs\n\n"
        "RES = ['MomentumResidual', 'EnergyStagnationDensityResidual']\n"
        "filas = []\n"
        "for folder, meta in rans5.sim_metadata.items():\n"
        "    df = rans5.residuals.get_df_residuals_from_case(case_name=folder, stage=[0, 1])\n"
        "    s0, s1 = df[df['stage'] == 0], df[df['stage'] == 1]\n"
        "    filas.append({'folder': folder,\n"
        "                  'libre': max(s1[c].iloc[-1] / s0[c].iloc[0] for c in RES),\n"
        "                  'norm': max(s1[c + '_norm'].iloc[-1] for c in RES),\n"
        "                  'r0_s1': (s1[RES[0]].iloc[0] / s1[RES[0] + '_norm'].iloc[0]\n"
        "                            / s0[RES[0]].iloc[0]),\n"
        "                  'relanzado': len(find_logs(meta['path'])) > 1})\n"
        "red = pd.DataFrame(filas)\n"
        "red['norm / libre'] = red['norm'] / red['libre']\n"
        "print(red.groupby('relanzado')[['r0_s1', 'norm / libre']].median().to_string())\n"
        "print(red.groupby('relanzado')['norm / libre'].agg(['count', 'min', 'max']).to_string())\n"
        "for th in (1e-4, 1e-5):\n"
        "    print(f\"por debajo de {th:g}:  _norm {(red['norm'] < th).sum()}  |  \"\n"
        "          f\"corriente libre {(red['libre'] < th).sum()}  (de {len(red)})\")"},
    {'t': 'md', 'x': {
        'es': "`r0_s1` es el `r0` del stage 1 en unidades del residuo de corriente libre. En los casos "
              "relanzados vale 1: su `_norm` **es** la reducción respecto a corriente libre. En los "
              "que corrieron de un tirón, el stage 1 arranca con el residuo que dejó el stage 0 (en "
              "momento, unas 3000 veces menor) y su `_norm` sale entre 2600 y 10 000 veces mayor. "
              "La misma base, con el mismo umbral, da un recuento de casos convergidos distinto "
              "según la medida:",
        'en': "`r0_s1` is the `r0` of stage 1 in units of the free-stream residual. In the relaunched "
              "cases it is 1: their `_norm` **is** the reduction from free stream. In those that ran "
              "in one go, stage 1 starts from the residual stage 0 left (for momentum, about 3000 times "
              "smaller) and their `_norm` comes out 2600 to 10,000 times larger. The same database, "
              "with the same threshold, gives a different count of converged cases depending on the "
              "measure:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import matplotlib.pyplot as plt\n\n"
        "fig, ax = plt.subplots(figsize=(6.4, 4.6))\n"
        "for rel, mk, txt in ((False, 'o', 'de un tirón'), (True, '^', 'relanzado')):\n"
        "    s = red[red['relanzado'] == rel]\n"
        "    ax.loglog(s['libre'], s['norm'], mk, ms=5, alpha=.8, label=f'{txt} ({len(s)})')\n"
        "ax.plot([1e-9, 1e-2], [1e-9, 1e-2], color='0.55', lw=1, label='_norm = corriente libre')\n"
        "ax.axhline(1e-4, ls='--', lw=1, color='0.35')\n"
        "ax.text(1.3e-9, 1.4e-4, 'umbral por defecto de update_converged_state', fontsize=8)\n"
        "ax.set(xlabel='reducción respecto a corriente libre', ylabel='_norm final del stage 1',\n"
        "       title='rans5: máx. de momento y energía al final del stage 1')\n"
        "ax.legend(loc='lower right')"},
    {'t': 'md', 'x': {
        'es': "La fila de casos de un tirón pegada a 1e-5 son los que CODA paró por su criterio de "
              "residuo, cuyo umbral en el log de rans5 es 1e-5: ese criterio se mide, como `_norm`, "
              "respecto al `r0` del stage. Por encima de 1e-4 quedan los que pararon por Cauchy o por "
              "el máximo de iteraciones.",
        'en': "The row of one-go cases right at 1e-5 are the ones CODA stopped by its residual "
              "criterion, whose threshold in the rans5 logs is 1e-5: that criterion is measured, like "
              "`_norm`, against the `r0` of the stage. Above 1e-4 are those stopped by Cauchy or by "
              "the maximum number of iterations."}},
    {'t': 'note', 'x': {
        'es': "`update_converged_state` y `only_converged` usan `_norm`: en una base con casos "
              "relanzados y casos de un tirón, el umbral no significa lo mismo para todos. Para "
              "comparar casos entre sí, la reducción respecto a corriente libre es la medida "
              "homogénea; `_norm` dice cuánto ha bajado el residuo **dentro** del stage.",
        'en': "`update_converged_state` and `only_converged` use `_norm`: in a database with "
              "relaunched cases and one-go cases, the threshold does not mean the same for all of "
              "them. To compare cases with each other, the reduction from free stream is the "
              "homogeneous measure; `_norm` says how much the residual dropped **within** the stage."}},

    # ── plot_all_final_residuals ──────────────────────────────────────────
    {'t': 'method', 'name': 'plot_all_final_residuals', 'x': {
        'es': "Los residuos finales de todos los casos, sobre el espacio de diseño.",
        'en': "The final residuals of every case, over the design space."}},
    {'t': 'md', 'x': {
        'es': "Un panel por residuo, menos los de `exclude_residuals` (por defecto solo "
              "`MomentumY`, como en `update_converged_state`). Cada punto es un "
              "caso en (`aoa`, `mach`), coloreado por su residuo final; estrella si **todos** los "
              "residuos dibujados están bajo `lim_converged` (1e-5 por defecto), círculo si no. "
              "Con `activate_idx=True` pone el índice de `df_state` junto a cada punto. El tamaño "
              "se pasa con `figsize=`.",
        'en': "One panel per residual, except those in `exclude_residuals` (only `MomentumY` by "
              "default, as in `update_converged_state`). Each point is "
              "a case in (`aoa`, `mach`), coloured by its final residual; a star if **all** "
              "plotted residuals are below `lim_converged` (1e-5 by default), a circle "
              "otherwise. With `activate_idx=True` it writes the `df_state` index next to each "
              "point. The size is given with `figsize=`."}},
    {'t': 'flow', 'in': ['get_all_final_residuals()'], 'op': 'plot_all_final_residuals(mode, lim_converged)',
     'out': ['figura: un panel por residuo', 'metadata/non_converged_cases.csv (si print_non_converged)']},
    {'t': 'code', 'ds': 'transonic', 'x':
        "tr.residuals.plot_all_final_residuals(mode='norm', lim_converged=1e-5, activate_idx=False,\n"
        "                                      figsize=(10, 11))"},
    {'t': 'md', 'x': {
        'es': "Los círculos son los casos que `update_converged_state(threshold=1e-5)` marca sin "
              "converger: los dos miran los mismos residuos `_norm`. El de turbulencia suele ser "
              "el último en bajar; para no tenerlo en cuenta se pasa "
              "`exclude_residuals=('MomentumYResidual', 'TurbulentSANuTilde')` a cualquiera de los "
              "dos. Con la tabla de antes se ve cuánto cambia:",
        'en': "The circles are the cases `update_converged_state(threshold=1e-5)` marks as not "
              "converged: both look at the same `_norm` residuals. The turbulence one is usually "
              "the last to drop; to leave it out, pass "
              "`exclude_residuals=('MomentumYResidual', 'TurbulentSANuTilde')` to either of them. "
              "The earlier table shows how much it changes:"}},
    {'t': 'code', 'ds': 'transonic', 'x':
        "norm = [c for c in fin.columns if c.endswith('_norm') and 'MomentumY' not in c]\n"
        "sin_sa = [c for c in norm if 'TurbulentSANuTilde' not in c]\n"
        "print('sin converger (con SA, por defecto):', int((fin[norm] >= 1e-5).any(axis=1).sum()))\n"
        "print('sin converger (sin SA):             ', int((fin[sin_sa] >= 1e-5).any(axis=1).sum()))"},

    # ── get_df_metrics ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'get_df_metrics', 'x': {
        'es': "Media y varianza de los coeficientes (CL, CD…) en las últimas iteraciones, por caso y stage.",
        'en': "Mean and variance of the coefficients (CL, CD…) over the last iterations, per case and stage."}},
    {'t': 'md', 'x': {
        'es': "Parte de `df_state`, le une los residuos finales de cada stage y lee los "
              "`*_monitors_wall_boundary_integrals.dat`: de las últimas `iter_var` filas saca "
              "`<var>_mean_stage<s>` y `<var>_var_stage<s>`. Es la tabla `df_post` que usa "
              "`merge_datasets`. Con `save=True` la escribe en `metadata/df_post.csv`.",
        'en': "It starts from `df_state`, joins the final residuals of every stage and reads "
              "the `*_monitors_wall_boundary_integrals.dat`: from the last `iter_var` rows it "
              "takes `<var>_mean_stage<s>` and `<var>_var_stage<s>`. It is the `df_post` table "
              "that `merge_datasets` uses. With `save=True` it writes it to "
              "`metadata/df_post.csv`."}},
    {'t': 'flow', 'in': ['df_state', 'output_<s>__monitors_wall_boundary_integrals.dat'],
     'op': 'get_df_metrics(var_metrics, iter_var)',
     'out': ['df_post: <var>_mean_stage<s> · <var>_var_stage<s> · residuos finales']},
    {'t': 'code', 'ds': 'transonic', 'x':
        "post = tr.residuals.get_df_metrics(var_metrics=['CoefLift', 'CoefDrag'], iter_var=500)\n"
        "print(post.shape)\n"
        "print(post[['aoa', 'mach', 'CoefLift_mean_stage1', 'CoefLift_var_stage1',\n"
        "            'CoefDrag_mean_stage1']].head(4).to_string())\n\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "sc = ax.scatter(post['aoa'], post['CoefLift_mean_stage1'], c=post['mach'], s=18, cmap='viridis')\n"
        "fig.colorbar(sc, label='mach')\n"
        "ax.set(xlabel='aoa [°]', ylabel='CL medio (stage 1)', title='rans3_transonic_1')"},

    # ── integrals_convergence_criteria ────────────────────────────────────
    {'t': 'method', 'name': 'integrals_convergence_criteria', 'x': {
        'es': "Media y desviación típica de cada integral de pared en las últimas iteraciones, con mapas.",
        'en': "Mean and standard deviation of every wall integral over the last iterations, with maps."}},
    {'t': 'md', 'x': {
        'es': "Toma todas las columnas del `_wall_boundary_integrals.dat` (menos "
              "`columns_to_remove`) y calcula su media y su desviación típica en las últimas "
              "`iterations_back` filas. Una desviación pequeña indica que el coeficiente ya no "
              "se mueve. Con `only_converged=True` se queda solo con los casos cuyos residuos "
              "`_norm` bajan de `residual_threshold`. Usa un solo stage, el último de cada caso "
              "salvo que se pida otro con `stage=`: nunca junta los monitores de dos stages. "
              "`mode='2D'` dibuja mapas de puntos; `'3D'` superficies Plotly.",
        'en': "It takes every column of `_wall_boundary_integrals.dat` (except "
              "`columns_to_remove`) and computes its mean and standard deviation over the last "
              "`iterations_back` rows. A small deviation means the coefficient no longer moves. "
              "With `only_converged=True` it keeps only the cases whose `_norm` residuals are "
              "below `residual_threshold`. It uses one stage, the last one of each case unless "
              "another is asked for with `stage=`: it never joins the monitors of two stages. "
              "`mode='2D'` draws scatter maps; `'3D'` Plotly surfaces."}},
    {'t': 'flow', 'in': ['*_wall_boundary_integrals.dat', 'residuos finales (filtro)'],
     'op': 'integrals_convergence_criteria(iterations_back, mode)',
     'out': ['result_mean', 'result_std', 'figura (si plot=True)']},
    {'t': 'code', 'ds': 'transonic', 'x':
        "mean, std = tr.residuals.integrals_convergence_criteria(\n"
        "    iterations_back=500, columns_to_remove=('total_iter', 'Iteration', 'Time', 'CoefMomentY'),\n"
        "    mode='2D', plot=True, figsize=(9, 5.5))\n"
        "print(mean.shape, std.shape)\n"
        "print(std[['aoa', 'mach', 'CoefLift', 'CoefDrag']].describe().loc[['min', '50%', 'max']].to_string())"},
    {'t': 'code', 'ds': 'transonic', 'x':
        "mean_c, std_c = tr.residuals.integrals_convergence_criteria(\n"
        "    iterations_back=500, only_finished=True, only_converged=True, residual_threshold=1e-5)\n"
        "print('casos con residuos _norm < 1e-5:', len(mean_c), 'de', len(mean))"},

    # ── restart_stalled_cases ─────────────────────────────────────────────
    {'t': 'method', 'name': 'restart_stalled_cases', 'x': {
        'es': "Prepara (y si se pide, relanza) los casos cuyo último stage se atascó.",
        'en': "Prepares (and if asked, resubmits) the cases whose last stage stalled."}},
    {'t': 'md', 'x': {
        'es': "Automatiza el reinicio manual: `output_<s>.h5` pasa a `ci.h5`, se borran los "
              "demás `output_<s>*`, el script de Python pasa a `custom_ci = True` y "
              "`stages = ['stage<s>']`, y el `run.sh` recibe nodo y CPUs. Con `dry_run=True` (por "
              "defecto) **no toca nada**: devuelve la tabla de lo que haría. Si no corre en el "
              "clúster `cluster`, avisa de que no ha podido mirar la cola de Slurm.",
        'en': "It automates the manual restart: `output_<s>.h5` becomes `ci.h5`, the other "
              "`output_<s>*` are deleted, the Python script gets `custom_ci = True` and "
              "`stages = ['stage<s>']`, and `run.sh` gets node and CPUs. With `dry_run=True` "
              "(default) it **touches nothing**: it returns the table of what it would do. If it "
              "does not run on cluster `cluster`, it warns that it could not check the Slurm "
              "queue."}},
    {'t': 'flow', 'in': ['output_<s>.h5 · output_<s>*', 'run.sh · run_*.py'],
     'op': 'restart_stalled_cases(cases, cpus, node, dry_run=True)',
     'out': ['tabla: folder · status · reason · changes', '(dry_run=False: ficheros cambiados; submit=True: sbatch)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import warnings\n\n"
        "with warnings.catch_warnings(record=True) as w:\n"
        "    warnings.simplefilter('always')\n"
        "    plan = rans5.residuals.restart_stalled_cases([0, 3], cpus=48, node='n004', cluster='linux')\n"
        "for x in w:\n"
        "    print('Aviso:', str(x.message)[:150], '…')\n"
        "print(plan[['folder', 'status', 'reason']].to_string())\n"
        "for c in plan.loc[1, 'changes']:\n"
        "    print('  ', c if not c.startswith('delete') else f\"delete: {c.count(',') + 1} ficheros output_1*\")"},
    {'t': 'note', 'x': {
        'es': "Esta celda se ejecutó en nibbler (clúster `nibbler`) con `dry_run=True`: ningún "
              "fichero de rans5 cambió. El caso 3 ya se había reiniciado una vez, por eso el plan "
              "dice que sobrescribiría el `ci.h5` existente.",
        'en': "This cell ran on nibbler (cluster `nibbler`) with `dry_run=True`: no rans5 file "
              "changed. Case 3 had already been restarted once, which is why the plan says it "
              "would overwrite the existing `ci.h5`."}},

    # ── monitor_cases ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'monitor_cases', 'x': {
        'es': "Una página web en directo que sigue una lista de casos mientras corren. Es **la "
              "forma de ver los casos** de una campaña CODA.",
        'en': "A live web page that follows a list of cases while they run. It is **the way "
              "to look at the cases** of a CODA campaign."}},
    {'t': 'md', 'x': {
        'es': "¿Quieres saber cómo va una campaña sin abrir cuarenta `-out.txt` a mano? Esto. "
              "Arranca un servidor pequeño en un proceso aparte, que relee el log de Slurm de "
              "cada caso cada 5 s, y te da una página para el navegador: un caso cada vez, con "
              "su estado, sus criterios de parada y sus gráficas, y una tabla con todos. Sustituye "
              "a `plot_state_calculation`, que pintaba los mismos logs en una rejilla de "
              "matplotlib estática y se retiró el 11/12/2026. Funciona igual con casos que "
              "corren (en flexo o donde sea, mientras la carpeta se vea desde aquí) que con "
              "casos terminados.",
        'en': "Want to know how a campaign is doing without opening forty `-out.txt` files by "
              "hand? This. It starts a small server in a separate process that re-reads the "
              "Slurm log of every case every 5 s, and gives you a page for the browser: one "
              "case at a time, with its status, its stop criteria and its plots, and a table "
              "of all of them. It replaces `plot_state_calculation`, which drew the same logs "
              "in a static matplotlib grid and was removed on 11/12/2026. It works the same "
              "with running cases (on flexo or anywhere else, as long as the folder is visible "
              "from here) and with finished ones."}},
    {'t': 'md', 'x': {
        'es': "**1. Lanzarlo.** Los casos se eligen con uno solo de `cases` (números `case_idx`, "
              "nombres de carpeta, un DataFrame filtrado de `df_cases` o `'all'`), `subset` (un "
              "subconjunto de `define_subset`) o `query` (una consulta sobre `df_cases`). La "
              "llamada vuelve enseguida: el servidor sigue vivo aunque cierres el notebook.",
        'en': "**1. Start it.** Cases are picked with exactly one of `cases` (`case_idx` "
              "numbers, folder names, a filtered `df_cases` DataFrame or `'all'`), `subset` (a "
              "subset from `define_subset`) or `query` (a query on `df_cases`). The call "
              "returns at once: the server stays alive even if you close the notebook."}},
    {'t': 'code', 'ds': 'rans5', 'run': False, 'x':
        "mon = rans5.residuals.monitor_cases([219, 228, 243])         # case_idx o carpetas\n"
        "# mon = rans5.residuals.monitor_cases(query='mach > 0.78 and aoa > 4')\n"
        "# mon = rans5.residuals.monitor_cases('all')\n"
        "mon            # <CODA monitor http://127.0.0.1:8765/ pid=... running>"},
    {'t': 'md', 'x': {
        'es': "**2. Abrirlo en tu navegador.** El servidor escucha en `127.0.0.1` de nibbler, "
              "así que hay que reenviar el puerto a tu PC. Si lanzaste la celda desde un "
              "notebook o una terminal de VS Code, normalmente lo hace solo; si no:",
        'en': "**2. Open it in your browser.** The server listens on nibbler's `127.0.0.1`, so "
              "the port has to be forwarded to your computer. If you ran the cell from a VS "
              "Code notebook or terminal, it usually happens by itself; if not:"}},
    {'t': 'table',
     'head': [{'es': 'paso', 'en': 'step'}, {'es': 'qué hacer', 'en': 'what to do'}],
     'rows': [
        [{'es': '**a**', 'en': '**a**'},
         {'es': "Comprueba que abajo a la izquierda de VS Code pone `SSH: nibbler`.",
          'en': "Check that the bottom left of VS Code says `SSH: nibbler`."}],
        [{'es': '**b**', 'en': '**b**'},
         {'es': "`Ctrl+J` y pestaña **PUERTOS** (**PORTS**), junto a TERMINAL. Si no sale: "
                "`Ctrl+Shift+P` → *Focus on Ports View*.",
          'en': "`Ctrl+J` and the **PORTS** tab, next to TERMINAL. Not there: "
                "`Ctrl+Shift+P` → *Focus on Ports View*."}],
        [{'es': '**c**', 'en': '**c**'},
         {'es': "Si `8765` (el puerto de `mon.url`) no está en la lista: **Reenviar un puerto** "
                "(*Forward a Port*), `8765`, Enter.",
          'en': "If `8765` (the port of `mon.url`) is not listed: **Forward a Port**, `8765`, "
                "Enter."}],
        [{'es': '**d**', 'en': '**d**'},
         {'es': "`Ctrl+clic` en la **Dirección reenviada** (*Forwarded Address*), normalmente "
                "`http://localhost:8765/`. Necesita internet en tu PC (carga Plotly).",
          'en': "`Ctrl+click` the **Forwarded Address**, usually `http://localhost:8765/`. It "
                "needs internet on your computer (it loads Plotly)."}]]},
    {'t': 'md', 'x': {
        'es': "¿No carga? Lo que suele pasar (servidor apagado, otro puerto en nibbler o en tu "
              "PC) y cómo hacerlo sin VS Code está al final de la [guía de FRODO](#frodo/_guide). "
              "Para una ventana propia, sin pestañas: `brave --app=http://localhost:8765/`.",
        'en': "Does not load? The usual reasons (server stopped, another port on nibbler or on "
              "your computer) and how to do it without VS Code are at the end of the [FRODO "
              "guide](#frodo/_guide). For a window of its own, without tabs: "
              "`brave --app=http://localhost:8765/`."}},
    {'t': 'md', 'x': {
        'es': "**3. Leer la página.** Así se ve un caso de rans5 que llegó al límite de "
              "iteraciones sin cumplir los residuos:",
        'en': "**3. Read the page.** This is a rans5 case that hit the iteration limit "
              "without meeting the residual criteria:"}},
    {'t': 'img', 'src': 'img/coda_monitor/caso.png',
     'alt': {'es': 'Monitor de CODA: vista de un caso', 'en': 'CODA monitor: one case'}},
    {'t': 'table',
     'head': [{'es': 'zona', 'en': 'area'}, {'es': 'qué dice', 'en': 'what it says'}],
     'rows': [
        [{'es': '**barra de arriba**', 'en': '**top bar**'},
         {'es': "‹ › o el desplegable cambian de caso; **Tabla** pasa a la vista de todos.",
          'en': "‹ › or the drop-down change case; **Table** switches to the view of all."}],
        [{'es': '**cabecera**', 'en': '**header**'},
         {'es': "estado (en color), stage, iteración frente al límite, s/iteración, tiempo "
                "hasta el límite, tiempo transcurrido, última escritura, job y nodo, y si "
                "arrancó de una condición inicial (`<ci_name>.h5`) o de corriente libre.",
          'en': "status (coloured), stage, iteration against the limit, s/iteration, time to "
                "the limit, elapsed time, last write, job and node, and whether it started "
                "from an initial condition (`<ci_name>.h5`) or from free stream."}],
        [{'es': '**chips**', 'en': '**chips**'},
         {'es': "un criterio de parada cada uno, valor / umbral: ✓ verde si se cumple, ✗ si no. "
                "Los `Δ` son los de Cauchy. El gris dice si los residuos se estancaron.",
          'en': "one stop criterion each, value / threshold: green ✓ if met, ✗ if not. The "
                "`Δ` ones are Cauchy. The grey one says whether the residuals stagnated."}],
        [{'es': '**stage**', 'en': '**stage**'},
         {'es': "elige el stage de las gráficas y de los chips.",
          'en': "picks the stage of the plots and chips."}],
        [{'es': '**gráficas**', 'en': '**plots**'},
         {'es': "residuos relativos con su umbral (línea discontinua); un panel por "
                "coeficiente, con la ventana de Cauchy sombreada (**coef.:** alterna entre el "
                "tramo final y la serie entera); y la CFL.",
          'en': "relative residuals with their threshold (dashed line); one panel per "
                "coefficient, with the Cauchy window shaded (**coef.:** toggles between the "
                "final stretch and the whole series); and the CFL."}]]},
    {'t': 'md', 'x': {
        'es': "La tecla `t` (o el botón **Tabla**) enseña todos los casos a la vez; las flechas "
              "← → cambian de caso. Un clic en una fila abre ese caso.",
        'en': "The `t` key (or the **Table** button) shows every case at once; the ← → arrows "
              "change case. A click on a row opens that case."}},
    {'t': 'img', 'src': 'img/coda_monitor/tabla.png',
     'alt': {'es': 'Monitor de CODA: tabla de casos', 'en': 'CODA monitor: table of cases'}},
    {'t': 'table',
     'head': [{'es': 'estado', 'en': 'status'}, {'es': 'qué significa', 'en': 'what it means'}],
     'rows': [
        [{'es': '○ sin log', 'en': '○ no log'},
         {'es': "todavía no hay `-out.txt` (el job no ha empezado).",
          'en': "no `-out.txt` yet (the job has not started)."}],
        [{'es': '◌ relanzado, en cola', 'en': '◌ restarted, queued'},
         {'es': "el último log acabó y la salida de su stage ya es `<ci_name>.h5`: "
                "`restart_stalled_cases` lo dejó listo y el job nuevo aún no escribe.",
          'en': "the last log ended and its stage output is already `<ci_name>.h5`: "
                "`restart_stalled_cases` prepared it and the new job has not written yet."}],
        [{'es': '▷ arrancando · ▶ corriendo', 'en': '▷ starting · ▶ running'},
         {'es': "hay log; con iteraciones, corriendo.",
          'en': "there is a log; with iterations, running."}],
        [{'es': '… sin señales', 'en': '… quiet'},
         {'es': "más de 15 min (`stale_after`) sin escribir: ¿colgado, o el nodo se cayó?",
          'en': "more than 15 min (`stale_after`) without writing: hung, or the node died?"}],
        [{'es': '✓ terminado', 'en': '✓ finished'},
         {'es': "acabó cumpliendo los criterios.", 'en': "ended meeting the criteria."}],
        [{'es': '⚠ límite de iteraciones', 'en': '⚠ iteration limit'},
         {'es': "acabó en el máximo de iteraciones sin cumplirlos.",
          'en': "ended at the iteration limit without meeting them."}],
        [{'es': '✗ NaN · cancelado · error', 'en': '✗ NaN · cancelled · error'},
         {'es': "divergió, Slurm lo canceló, o acabó con el `-err.txt` no vacío.",
          'en': "diverged, Slurm cancelled it, or it ended with a non-empty `-err.txt`."}]]},
    {'t': 'note', 'x': {
        'es': "Todo se deduce de los ficheros: el monitor no habla con Slurm (desde nibbler no "
              "se ve el de flexo). El servidor se para solo a los 30 minutos sin la página "
              "abierta (`idle_timeout`); para pararlo antes, `mon.stop()` o `kill <pid>`.",
        'en': "Everything is worked out from the files: the monitor does not talk to Slurm "
              "(flexo's cannot be seen from nibbler). The server stops by itself 30 minutes "
              "after the page was closed (`idle_timeout`); to stop it earlier, `mon.stop()` or "
              "`kill <pid>`."}},
    {'t': 'md', 'x': {
        'es': "**Sin navegador.** Lo que enseña la página también se puede pedir en JSON "
              "(`/api/summary`). Aquí se arranca con `port=0` (puerto libre), se lee el resumen "
              "y se para en la misma celda.",
        'en': "**Without a browser.** What the page shows can also be requested as JSON "
              "(`/api/summary`). Here it is started with `port=0` (a free port), the summary "
              "is read and it is stopped in the same cell."}},
    {'t': 'flow', 'in': ['<caso>/*-out.txt  (cada interval s)'],
     'op': 'monitor_cases(cases | subset | query, port)',
     'out': ['MonitorHandle: url · pid · alive() · stop()', 'página: /  ·  JSON: /api/summary']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import json, urllib.request\n\n"
        "mon = rans5.residuals.monitor_cases(query='mach > 1.48', port=0, idle_timeout=60)\n"
        "try:\n"
        "    summary = json.load(urllib.request.urlopen(mon.url + 'api/summary', timeout=30))\n"
        "finally:\n"
        "    mon.stop()\n"
        "print(mon)\n"
        "for c in summary['cases']:\n"
        "    print(f\"{c['label']}  {c['status']}  stage {c['stage']}  it {c['iteration']}/{c['max_iterations']}\"\n"
        "          f\"  {c['sec_per_iter']:.2f} s/it  ci={c['ci']}\")\n"
        "    for r in c['checks']['1']['residuals']:\n"
        "        print(f\"   {r['variable']:32s} {r['value']:.2e} < {r['threshold']:g}  {r['ok']}\")\n"
        "    for k in c['checks']['1']['cauchy']:\n"
        "        print(f\"   Cauchy {k['variable']:25s} {k['delta']:.2e} < {k['threshold']:g}  {k['ok']}\")"},
    {'t': 'md', 'x': {
        'es': "Es lo mismo que enseña la página para cada caso. El criterio de Cauchy es "
              "`max |x_i − x_actual|` sobre las últimas `samples` iteraciones (aquí 1000). En "
              "los dos casos, al terminar, se cumplían todos los criterios del stage 1, muy "
              "antes del límite de 10 000 iteraciones.",
        'en': "It is the same the page shows for each case. The Cauchy criterion is "
              "`max |x_i − x_current|` over the last `samples` iterations (1000 here). In both "
              "cases, when they ended, every stage 1 criterion was met, well before the 10,000 "
              "iteration limit."}},
]
