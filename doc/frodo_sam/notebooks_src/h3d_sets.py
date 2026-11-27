KEY = ('formats', 'HORSES3D', 'sets')

INTRO = {
    'es': "Los sets de HORSES3D sacan las soluciones fuera de FotR. De momento hacen una sola "
          "cosa: pasarlas a Tecplot con `horses2plt`, el postprocesador del propio solver.",
    'en': "HORSES3D sets take the solutions out of FotR. For now they do one thing: export them "
          "to Tecplot with `horses2plt`, the solver's own post-processor.",
}

DATASETS = [
    {'id': 'marino', 'x': {
        'es': "`wind_turbine_marino2024/model_A`: un caso, p2 → p5 terminados, con autoguardados y "
              "estadísticas.",
        'en': "`wind_turbine_marino2024/model_A`: one case, p2 → p5 finished, with autosaves and "
              "statistics."}},
]

MAR = "'/home/m.jaraiz/Documentos/COMAC/wind_turbine_marino2024/model_A'"

CELLS = [
    {'t': 'method', 'name': 'to_tecplot', 'x': {
        'es': "Convierte finales, estadísticas y autoguardados a `.tec` con `horses2plt`.",
        'en': "Converts finals, statistics and autosaves to `.tec` with `horses2plt`."}},
    {'t': 'md', 'x': {
        'es': "Por cada caso y orden `p` elige los ficheros **completos**, les busca el `.hmesh` "
              "del mismo orden, los enlaza en `POST/tec/p<p>/` con un control por fichero y lanza "
              "`horses2plt` (un proceso por fichero, en paralelo) con `sbatch` o en local. El "
              "`.tec` aparece junto al enlace: `RESULTS/` no se toca. Con `dry_run=True` (por "
              "defecto) solo dice lo que haría.",
        'en': "For every case and order `p` it picks the **complete** files, finds the `.hmesh` "
              "of the same order, links them into `POST/tec/p<p>/` with one control per file and "
              "runs `horses2plt` (one process per file, in parallel) with `sbatch` or locally. The "
              "`.tec` appears next to the link: `RESULTS/` is not touched. With `dry_run=True` "
              "(default) it only says what it would do."}},
    {'t': 'flow',
     'in': ['RESULTS/<stem>.hsol · .stats.hsol · _<iter>.hsol', 'MESH/<stem>_<iter>.hmesh  (mismo p)'],
     'op': 'to_tecplot(binary, script, …)',
     'out': ['POST/tec/p<p>/  enlaces + .horses2plt', 'horses2plt_batch.slurm → .tec',
             'tabla: estado por fichero']},
    {'t': 'code', 'ds': 'marino', 'x':
        "from FotR import FRODO\n\n"
        f"marino = FRODO(root_dir={MAR}, format='HORSES3D')\n"
        "BIN = '/home/m.jaraiz/repos/horses3d/Solver/bin/horses2plt'\n"
        "SCRIPT = '/home/m.jaraiz/Documentos/utils_H3d/POST/horses2plt_batch.slurm'\n\n"
        "plan = marino.to_tecplot(BIN, SCRIPT)          # simulacro: no escribe nada\n"
        "print(plan.groupby(['p', 'kind', 'status']).size().unstack(fill_value=0))\n"
        "print(plan[plan.status == 'planned'].iloc[0][['hsol', 'hmesh', 'tec', 'tec_mb']].to_dict())"},
    {'t': 'md', 'x': {
        'es': "`skipped` son los de p2 que ya se convirtieron: no se repiten salvo con "
              "`overwrite=True`. El control que escribe para cada fichero es corto a propósito "
              "(`horses2plt` corta las líneas a 132 caracteres) y, como la campaña usa nodos de "
              "Gauss, pide puntos equiespaciados del mismo orden para que no queden huecos entre "
              "elementos:",
        'en': "`skipped` are the p2 files already converted: they are not repeated unless "
              "`overwrite=True`. The control written for each file is short on purpose "
              "(`horses2plt` cuts lines at 132 characters) and, since the campaign uses Gauss "
              "nodes, it asks for equispaced points of the same order so that no gaps are left "
              "between elements:"}},
    {'t': 'code', 'ds': 'marino', 'x':
        "case = marino.sim_metadata['marino_A_tsr_6.0']['path']\n"
        "print(open(case + '/POST/tec/p2/adA_g2p2.horses2plt').read())"},
    {'t': 'md', 'x': {
        'es': "Y el resultado: la velocidad media `umean` del `.tec` de estadísticas de p2, en el "
              "plano horizontal a la altura del buje. Se ve el déficit de la estela detrás del disco "
              "(x = 3,66 m).",
        'en': "And the result: the mean velocity `umean` of the p2 statistics `.tec`, on the "
              "horizontal plane at hub height. The wake deficit behind the disk (x = 3.66 m) shows."}},
    {'t': 'code', 'ds': 'marino', 'x':
        "import pandas as pd\nimport matplotlib.pyplot as plt\n\n"
        "tec = pd.read_csv(case + '/POST/tec/p2/adA_g2p2.stats.tec', sep=r'\\s+', skiprows=3,\n"
        "                  nrows=1045386, header=None, usecols=[0, 1, 2, 3]).to_numpy()\n"
        "hub = abs(tec[:, 2] - 0.817) < 0.02\n"
        "fig, ax = plt.subplots(figsize=(8, 2.6))\n"
        "sc = ax.scatter(tec[hub, 0], tec[hub, 1], c=tec[hub, 3], s=1, cmap='viridis')\n"
        "fig.colorbar(sc, label='umean [m/s]')\n"
        "ax.set(aspect='equal', xlabel='x [m]', ylabel='y [m]', title='p2, altura del buje')"},

    {'t': 'method', 'name': 'create_jset', 'x': {
        'es': "Tensor de entrenamiento: todavía no existe para HORSES3D.",
        'en': "Training tensor: not there yet for HORSES3D."}},
    {'t': 'md', 'x': {
        'es': "Es obligatorio en todas las clases Sets, pero en HORSES3D aún no se ha decidido qué "
              "tensor construir: la prioridad es ver y validar los datos. Avisa en lugar de "
              "devolver algo a medias.",
        'en': "It is mandatory in every Sets class, but for HORSES3D the tensor to build has not "
              "been decided yet: the priority is looking at and validating the data. It says so "
              "instead of returning something half-done."}},
    {'t': 'code', 'ds': 'marino', 'x':
        "try:\n    marino.create_jset()\nexcept NotImplementedError as err:\n    print(err)"},
]
