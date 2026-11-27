KEY = ('formats', 'HORSES3D', 'residuals')

INTRO = {
    'es': "Los residuals leen el fichero `.residuals` que HORSES3D escribe junto a cada solución: "
          "una fila por iteración con el tiempo, los tiempos de cálculo y el residuo de cada "
          "ecuación. Todo se pide por caso y por orden `p`.",
    'en': "Residuals read the `.residuals` file HORSES3D writes next to each solution: one row "
          "per iteration with time, wall times and the residual of each equation. Everything is "
          "asked for per case and per order `p`.",
}

DATASETS = [
    {'id': 'esfera', 'x': {
        'es': "`my_ESPHERE_1`: un caso terminado (`re_200`, p2, un millón de iteraciones) y otro sin correr.",
        'en': "`my_ESPHERE_1`: one finished case (`re_200`, p2, a million iterations) and one not run."}},
    {'id': 'marino', 'x': {
        'es': "`wind_turbine_marino2024/model_A`: un caso con p2 → p5 terminados.",
        'en': "`wind_turbine_marino2024/model_A`: one case with p2 → p5 finished."}},
]

ESF = "'/home/m.jaraiz/Documentos/COMAC/my_ESPHERE_1'"
MAR = "'/home/m.jaraiz/Documentos/COMAC/wind_turbine_marino2024/model_A'"

CELLS = [
    {'t': 'method', 'name': 'get_df_residuals_from_case', 'x': {
        'es': "La historia de residuos de un caso y un `p`, como DataFrame.",
        'en': "The residual history of one case and one `p`, as a DataFrame."}},
    {'t': 'md', 'x': {
        'es': "Busca el `.residuals` que el reader asoció a esa solución y lo lee entero. El caso se "
              "da por `case_idx` o por `case_name`; `p='max'` toma el orden más alto disponible.",
        'en': "Finds the `.residuals` the reader linked to that solution and reads it whole. The "
              "case is given by `case_idx` or `case_name`; `p='max'` takes the highest order available."}},
    {'t': 'flow', 'in': ["RESULTS/<stem>.residuals"], 'op': 'get_df_residuals_from_case(case, p)',
     'out': ['DataFrame: Iteration · Time · continuity · …']},
    {'t': 'code', 'ds': 'marino', 'x':
        "from FotR import FRODO\n\n"
        f"marino = FRODO(root_dir={MAR}, format='HORSES3D')\n"
        "df = marino.residuals.get_df_residuals_from_case(case_idx=0, p=2)\n"
        "print(df.shape)\n"
        "print(df[['Iteration', 'Time', 'continuity', 'x-momentum', 'energy']].tail(3).to_string(index=False))"},

    {'t': 'method', 'name': 'plot_residuals_from_case', 'x': {
        'es': "Lo mismo, dibujado: residuos frente a la iteración, en escala logarítmica.",
        'en': "The same, drawn: residuals against iteration, on a log scale."}},
    {'t': 'flow', 'in': ["RESULTS/<stem>.residuals"], 'op': 'plot_residuals_from_case(case, p, columns)',
     'out': ['figura (save_dir= para guardarla)']},
    {'t': 'code', 'ds': 'marino', 'x':
        "marino.residuals.plot_residuals_from_case(case_idx=0, p=2,\n"
        "    columns=['continuity', 'x-momentum', 'energy'])"},
    {'t': 'md', 'x': {
        'es': "Con el disco actuador los residuos no bajan a cero: la estela es estacionaria pero el "
              "término fuente mantiene un nivel. Para decidir si está convergido mejor mirar las "
              "sondas o las fuerzas del disco que este gráfico solo.",
        'en': "With the actuator disk the residuals do not go to zero: the wake is steady but the "
              "source term keeps a level. To judge convergence, look at the probes or the disk "
              "forces rather than at this plot alone."}},

    {'t': 'method', 'name': 'get_all_final_residuals', 'x': {
        'es': "La última fila de residuos de cada caso, en una tabla.",
        'en': "The last residual row of every case, in one table."}},
    {'t': 'md', 'x': {
        'es': "Recorre los casos (todos, un subset o `cases_idx`) y se queda con la última iteración "
              "de cada uno, junto a sus variables de diseño. Con `only_finished=True` (por defecto) "
              "se salta los que no han terminado.",
        'en': "Goes through the cases (all, a subset or `cases_idx`) and keeps the last iteration "
              "of each, with its design variables. With `only_finished=True` (default) it skips "
              "the unfinished ones."}},
    {'t': 'flow', 'in': ["un .residuals por caso"], 'op': 'get_all_final_residuals(p)',
     'out': ['DataFrame: una fila por caso', 'metadata/… (si load_in_metadata)']},
    {'t': 'code', 'ds': 'esfera', 'x':
        f"esfera = FRODO(root_dir={ESF}, format='HORSES3D')\n"
        "fin = esfera.residuals.get_all_final_residuals(p=2, load_in_metadata=False)\n"
        "print(fin[['case', 'M', 're', 'p', 'Iteration', 'continuity', 'energy']].to_string(index=False))"},
    {'t': 'code', 'ds': 'marino', 'x':
        "for p in (2, 3, 4, 5):\n"
        "    f = marino.residuals.get_all_final_residuals(p=p, load_in_metadata=False)\n"
        "    print(p, int(f['Iteration'].iloc[0]), round(float(f['Time'].iloc[0]), 2),\n"
        "          f'{float(f[\"continuity\"].iloc[0]):.2e}')"},

    {'t': 'method', 'name': 'update_converged_state', 'x': {
        'es': "Marca en `df_state` qué casos han convergido según un umbral.",
        'en': "Marks in `df_state` which cases converged, by a threshold."}},
    {'t': 'md', 'x': {
        'es': "Un caso converge si **todos** sus residuos finales están por debajo de `threshold`. "
              "Escribe la columna `Converged` (0/1) en `df_state`.",
        'en': "A case converges if **all** its final residuals are below `threshold`. It writes "
              "the column `Converged` (0/1) in `df_state`."}},
    {'t': 'flow', 'in': ['residuos finales', 'threshold'], 'op': 'update_converged_state()',
     'out': ["df_state['Converged']"]},
    {'t': 'code', 'ds': 'esfera', 'x':
        "esfera.residuals.update_converged_state(threshold=1e-2, p=2)\n"
        "print(esfera.df_state[['case', 'state', 'Converged']].to_string(index=False))"},

    {'t': 'method', 'name': 'plot_all_final_residuals', 'x': {
        'es': "Los residuos finales de todos los casos, frente a las variables de diseño.",
        'en': "The final residuals of every case, against the design variables."}},
    {'t': 'flow', 'in': ["get_all_final_residuals()"], 'op': 'plot_all_final_residuals(p)',
     'out': ['figura: un panel por residuo']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "esfera.residuals.plot_all_final_residuals(p=2, residual_columns=['continuity', 'energy'])"},
    {'t': 'md', 'x': {
        'es': "Con un solo caso terminado hay un punto por panel; el gráfico cobra sentido en "
              "campañas con muchos casos, para ver de un vistazo cuáles se quedaron altos. El "
              "color usa su propio umbral, `lim_converged` (1e-5 por defecto), no la columna "
              "`Converged` de `update_converged_state`: por eso aquí sale en rojo.",
        'en': "With one finished case there is one point per panel; the plot makes sense in "
              "campaigns with many cases, to see at a glance which ones stayed high. The colour "
              "uses its own threshold, `lim_converged` (1e-5 by default), not the `Converged` "
              "column of `update_converged_state`: that is why it is red here."}},
]
