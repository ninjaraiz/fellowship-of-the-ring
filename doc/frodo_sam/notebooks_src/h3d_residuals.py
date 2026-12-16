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
    {'id': 'adp', 'x': {
        'es': "`ADP_fan_NASA`: el fan ADP de la NASA (sector de 22,5°), con la producción p2 "
              "corriendo en una GPU de nibbler (job 14031) y p3 esperando.",
        'en': "`ADP_fan_NASA`: NASA's ADP fan (22.5° sector), with the p2 production running "
              "on a nibbler GPU (job 14031) and p3 waiting."}},
]

ESF = "'/home/m.jaraiz/Documentos/COMAC/my_ESPHERE_1'"
MAR = "'/home/m.jaraiz/Documentos/COMAC/wind_turbine_marino2024/model_A'"
ADP = "'/home/m.jaraiz/Documentos/COMAC/ADP_fan_NASA'"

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

    # ── monitor_cases ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'monitor_cases', 'x': {
        'es': "Una página web en directo que sigue las soluciones mientras corren: el monitor "
              "de CODA, para HORSES3D.",
        'en': "A live web page that follows the solutions while they run: the CODA monitor, "
              "for HORSES3D."}},
    {'t': 'md', 'x': {
        'es': "Arranca un servidor pequeño en un proceso aparte, que cada 5 s relee lo que el "
              "solver va añadiendo en `RESULTS/`: el `.residuals`, los `.surface` y `.probe` de "
              "los monitores y las sondas, los `.massflow` del test de gasto y los "
              "autoguardados. También lee el log de Slurm de `LOG/`, que se asocia a su control "
              "por la línea `Job name` (o `Control file`) que escribe `run.sh`. Cada entrada de "
              "la página es una **solución**, es decir, un caso y un orden `p`. Sirve igual para "
              "casos que corren en nibbler o en flexo (si la carpeta se ve desde aquí) que para "
              "casos terminados.",
        'en': "It starts a small server in a separate process that re-reads every 5 s what "
              "the solver appends in `RESULTS/`: the `.residuals`, the `.surface` and `.probe` "
              "files of the monitors and probes, the `.massflow` files of the mass-flow test "
              "and the autosaves. It also reads the Slurm log in `LOG/`, tied to its control by "
              "the `Job name` (or `Control file`) line that `run.sh` writes. Each entry of the "
              "page is a **solution**: one case and one order `p`. It works the same for cases "
              "running on nibbler or on flexo (if the folder is visible from here) and for "
              "finished ones."}},
    {'t': 'md', 'x': {
        'es': "**1. Lanzarlo.** Los casos se eligen con uno solo de `cases` (números `case_idx`, "
              "nombres de carpeta, un DataFrame filtrado de `df_state` o `'all'`), `subset` o "
              "`query` (una consulta sobre `df_state`, como `\"state == 'started'\"`). `p` "
              "elige los órdenes: `'all'` (por defecto) sigue todos los controles del caso, así "
              "que en una escalera p2 → p3 se ve el que corre y el que espera; también vale "
              "`'max'`, un número o una lista. Con `fsp=True` sigue los `fsp_p<p>.control` en "
              "vez de los de producción. La llamada vuelve enseguida y el servidor sigue vivo "
              "aunque cierres el notebook.",
        'en': "**1. Start it.** Cases are picked with exactly one of `cases` (`case_idx` "
              "numbers, folder names, a filtered `df_state` DataFrame or `'all'`), `subset` or "
              "`query` (a query on `df_state`, such as `\"state == 'started'\"`). `p` picks the "
              "orders: `'all'` (default) follows every control of the case, so a p2 → p3 "
              "ladder shows the one running and the one waiting; `'max'`, a number or a list "
              "also work. With `fsp=True` it follows the `fsp_p<p>.control` files instead of "
              "the production ones. The call returns at once and the server stays alive even "
              "if you close the notebook."}},
    {'t': 'code', 'ds': 'adp', 'run': False, 'x':
        f"adp = FRODO(root_dir={ADP}, format='HORSES3D')\n"
        "mon = adp.residuals.monitor_cases('all')                      # cada caso, cada p\n"
        "# mon = adp.residuals.monitor_cases(query=\"state == 'started'\", p='max')\n"
        "# mon = adp.residuals.monitor_cases('all', fsp=True)          # las FSP\n"
        "mon            # <HORSES3D monitor http://127.0.0.1:8766/ pid=... running>"},
    {'t': 'md', 'x': {
        'es': "**2. Abrirlo en tu navegador.** El servidor escucha en `127.0.0.1` de nibbler, en "
              "el puerto `8766` (el de CODA es `8765`, así que pueden correr los dos a la vez). "
              "En VS Code, `Ctrl+J`, pestaña **PUERTOS** (*PORTS*). Si `8766` no aparece, "
              "**Añadir puerto** (*Add Port*) con el puerto de `mon.url`, porque un servidor "
              "arrancado desde un notebook no siempre se reenvía solo. Luego `Ctrl+clic` en la "
              "dirección reenviada. Sin VS Code: `ssh -L 8766:127.0.0.1:8766 nibbler`. El "
              "navegador necesita internet, porque carga Plotly.",
        'en': "**2. Open it in your browser.** The server listens on nibbler's `127.0.0.1`, on "
              "port `8766` (CODA's is `8765`, so both can run at once). In VS Code, `Ctrl+J`, "
              "**PORTS** tab. If `8766` is not there, **Add Port** with the port of `mon.url`, "
              "because a server started from a notebook is not always forwarded by itself. Then "
              "`Ctrl+click` the forwarded address. Without VS Code: "
              "`ssh -L 8766:127.0.0.1:8766 nibbler`. The browser needs internet, because it "
              "loads Plotly."}},
    {'t': 'md', 'x': {
        'es': "**3. Leer la página.** Así se veía la producción p2 del ADP tras una hora de "
              "cálculo:",
        'en': "**3. Read the page.** This is the ADP p2 production after an hour of run:"}},
    {'t': 'img', 'src': 'img/horses3d_monitor/solucion.png',
     'alt': {'es': 'Monitor de HORSES3D: vista de una solución',
             'en': 'HORSES3D monitor: one solution'}},
    {'t': 'table',
     'head': [{'es': 'zona', 'en': 'area'}, {'es': 'qué dice', 'en': 'what it says'}],
     'rows': [
        [{'es': '**barra de arriba**', 'en': '**top bar**'},
         {'es': "‹ › o el desplegable cambian de solución; **Tabla** pasa a la vista de todas.",
          'en': "‹ › or the drop-down change solution; **Table** switches to the view of all."}],
        [{'es': '**cabecera**', 'en': '**header**'},
         {'es': "estado, iteración, `t` frente a `final time` (la barra azul), s/iteración, "
                "Δt/iteración, tiempo restante hasta `final time` o `number of time steps`, "
                "tiempo transcurrido, última escritura, job y nodo, autoguardados y **cuándo "
                "llega el próximo** (útil para abrir el caso con LEGOLAS, que carga el último), "
                "desde cuándo hace estadística y la presión del control de gasto.",
          'en': "status, iteration, `t` against `final time` (the blue bar), s/iteration, "
                "Δt/iteration, time left to `final time` or `number of time steps`, elapsed "
                "time, last write, job and node, autosaves and **when the next one is due** "
                "(handy to open the case with LEGOLAS, which loads the latest), when the "
                "statistics start and the pressure of the mass-flow controller."}],
        [{'es': '**chips**', 'en': '**chips**'},
         {'es': "última comprobación del test de estacionariedad del gasto en cada frontera: "
                "p frente a su umbral y el motivo (`ADF no rechazado`, `superado`…). En los "
                "casos estacionarios, también el residuo máximo frente a `convergence "
                "tolerance`.",
          'en': "last check of the mass-flow stationarity test on each boundary: p against "
                "its threshold and the reason (`ADF not rejected`, `pass`…). In steady cases, "
                "also the maximum residual against `convergence tolerance`."}],
        [{'es': '**grupos**', 'en': '**groups**'},
         {'es': "qué series dibujar: **residuos**, **monitores** (uno por panel), **sondas** o "
                "**gasto** (p y desviación relativa de cada comprobación). **x:** alterna "
                "entre la iteración y el tiempo; el gasto usa tiempo físico, en segundos.",
          'en': "which series to draw: **residuals**, **monitors** (one per panel), **probes** "
                "or **mass flow** (p and relative deviation of each check). **x:** toggles "
                "between iteration and time; the mass flow uses physical time, in seconds."}]]},
    {'t': 'md', 'x': {
        'es': "La tecla `t` (o el botón **Tabla**) enseña todas las soluciones a la vez; las "
              "flechas ← → cambian de solución. Un clic en una fila abre esa solución.",
        'en': "The `t` key (or the **Table** button) shows every solution at once; the ← → "
              "arrows change solution. A click on a row opens that solution."}},
    {'t': 'img', 'src': 'img/horses3d_monitor/tabla.png',
     'alt': {'es': 'Monitor de HORSES3D: tabla de soluciones',
             'en': 'HORSES3D monitor: table of solutions'}},
    {'t': 'table',
     'head': [{'es': 'estado', 'en': 'status'}, {'es': 'qué significa', 'en': 'what it means'}],
     'rows': [
        [{'es': '○ sin empezar', 'en': '○ not started'},
         {'es': "ni residuos ni log de Slurm de ese control.",
          'en': "neither residuals nor a Slurm log of that control."}],
        [{'es': '▷ arrancando · ▶ corriendo', 'en': '▷ starting · ▶ running'},
         {'es': "hay log; con filas en el `.residuals`, corriendo.",
          'en': "there is a log; with rows in the `.residuals`, running."}],
        [{'es': '… sin señales', 'en': '… quiet'},
         {'es': "más de 15 min (`stale_after`) sin escribir: ¿colgado, o el nodo se cayó?",
          'en': "more than 15 min (`stale_after`) without writing: hung, or the node died?"}],
        [{'es': '✓ terminado', 'en': '✓ finished'},
         {'es': "el `.hsol` final existe y acaba con la marca 99.",
          'en': "the final `.hsol` exists and ends with the 99 marker."}],
        [{'es': '✗ NaN', 'en': '✗ NaN'},
         {'es': "NaN o infinito en los residuos; el mensaje da la iteración.",
          'en': "NaN or infinity in the residuals; the message gives the iteration."}],
        [{'es': '✗ cancelado · error', 'en': '✗ cancelled · error'},
         {'es': "Slurm lo canceló (el mensaje dice si fue por el límite de tiempo), o "
                "`Solver exit code` no es 0, o el job acabó sin la solución final. La página "
                "enseña el final del `err<job>.log`.",
          'en': "Slurm cancelled it (the message says if it was the time limit), or `Solver "
                "exit code` is not 0, or the job ended without the final solution. The page "
                "shows the end of `err<job>.log`."}]]},
    {'t': 'note', 'x': {
        'es': "Un caso largo pasa de 800 000 iteraciones. El servidor guarda como mucho 4000 "
              "filas por serie (una de cada tantas, y la proporción se dobla cuando hace "
              "falta) y lee como mucho 32 MB por fichero en cada vuelta. Busca NaN en todas "
              "las líneas, también en las que no guarda. Se para solo a los 30 minutos sin la "
              "página abierta (`idle_timeout`); para pararlo antes, `mon.stop()`.",
        'en': "A long run passes 800,000 iterations. The server keeps at most 4000 rows per "
              "series (one every so many, a ratio doubled when needed) and reads at most "
              "32 MB per file on each pass. It looks for NaN in every line, also in the ones "
              "it does not keep. It stops by itself 30 minutes after the page was closed "
              "(`idle_timeout`); to stop it earlier, `mon.stop()`."}},
    {'t': 'md', 'x': {
        'es': "**Sin navegador.** Lo que enseña la página también se puede pedir en JSON "
              "(`/api/summary`). Aquí se arranca con `port=0` (puerto libre), se lee el resumen "
              "y se para en la misma celda.",
        'en': "**Without a browser.** What the page shows can also be requested as JSON "
              "(`/api/summary`). Here it is started with `port=0` (a free port), the summary "
              "is read and it is stopped in the same cell."}},
    {'t': 'flow', 'in': ['RESULTS/<stem>.*  ·  LOG/out<job>.log  (cada interval s)'],
     'op': 'monitor_cases(cases | subset | query, p, fsp, port)',
     'out': ['MonitorHandle: url · pid · alive() · stop()', 'página: /  ·  JSON: /api/summary']},
    {'t': 'code', 'ds': 'adp', 'x':
        "import json, urllib.request\n\n"
        f"adp = FRODO(root_dir={ADP}, format='HORSES3D')\n"
        "mon = adp.residuals.monitor_cases('all', port=0, idle_timeout=60)\n"
        "try:\n"
        "    summary = json.load(urllib.request.urlopen(mon.url + 'api/summary', timeout=30))\n"
        "finally:\n"
        "    mon.stop()\n"
        "for c in summary['cases']:\n"
        "    print(c['label'], c['status'], c['iteration'], c['job_id'])\n"
        "    if c['status'] == 'running':\n"
        "        print(f\"   t {c['time']:.3f} / {c['final_time']}  {c['sec_per_iter']:.3f} s/it\"\n"
        "              f\"  restan {c['eta'] / 3600:.1f} h\")\n"
        "        for m in c['massflow']:\n"
        "            print(f\"   {m['boundary']:12s} p {m['p_value']:.3f}  {m['reason_text']}\")"},
]
