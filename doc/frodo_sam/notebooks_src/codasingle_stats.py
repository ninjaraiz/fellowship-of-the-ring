KEY = ('formats', 'CODA_SINGLE', 'stats')

INTRO = {
    'es': "Los stats de CODA_SINGLE responden a la pregunta para la que existe el formato: "
          "**¿la solución depende todavía de la malla, y cuánto?** Se hace en dos pasos: "
          "reducir cada malla a un número (`compute_stats`, sobre `sets.reduce_cases`) y "
          "pasar esa tabla por Richardson para obtener el orden observado, el valor "
          "extrapolado a malla infinita y el índice GCI de Roache (`richardson`).",
    'en': "CODA_SINGLE stats answer the question the format exists for: **does the solution "
          "still depend on the mesh, and by how much?** It takes two steps: reduce each mesh to "
          "a number (`compute_stats`, on top of `sets.reduce_cases`) and run that table through "
          "Richardson to get the observed order, the value extrapolated to an infinite mesh and "
          "Roache's GCI (`richardson`).",
}

DATASETS = [
    {'id': 'sub', 'x': {
        'es': "`GCI/aoa_3.303_m_0.541`: perfil TIFON subsónico (M = 0,54, α = 3,3°), 11 mallas "
              "`f0.75` … `f10`.",
        'en': "`GCI/aoa_3.303_m_0.541`: subsonic TIFON aerofoil (M = 0.54, α = 3.3°), 11 meshes "
              "`f0.75` … `f10`."}},
    {'id': 'sup', 'x': {
        'es': "`GCI/aoa_0.022_m_1.386`: mismo perfil y mallas, supersónico (M = 1,39, α ≈ 0°).",
        'en': "`GCI/aoa_0.022_m_1.386`: same aerofoil and meshes, supersonic (M = 1.39, α ≈ 0°)."}},
]

GCI = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/GCI'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "Punto de partida: las dos bases con la pared (grupo 3) y las variables de la "
              "etapa 1 extraídas.",
        'en': "Starting point: both databases with the wall (group 3) and the stage-1 variables "
              "extracted."}},
    {'t': 'code', 'ds': 'sub', 'x':
        "import warnings\n"
        "import numpy as np\n"
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        "from FotR import FRODO\n\n"
        f"GCI = {GCI}\n"
        "CP = 'BoundaryValues_CoefPressure'\n"
        "CF = 'BoundaryValues_CoefSkinFrictionTangential'\n"
        "warnings.simplefilter('ignore')\n"
        "dbs = {}\n"
        "for name, root in (('sub', 'aoa_3.303_m_0.541'), ('sup', 'aoa_0.022_m_1.386')):\n"
        "    db = FRODO(root_dir=f'{GCI}/{root}', format='CODA_SINGLE')\n"
        "    db.extract_inputs(id_groups=(3,))\n"
        "    db.extract_outputs(stage=1, id_groups=(3,), var_name_excluded=['GlobalNumber', 'CADGroupID'])\n"
        "    dbs[name] = db\n"
        "sub, sup = dbs['sub'], dbs['sup']\n"
        "print(type(sub.stats).__name__)"},

    # ── compute_stats ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'compute_stats', 'x': {
        'es': "Estadísticos de cada variable, una fila por malla.",
        'en': "Statistics of every variable, one row per mesh."}},
    {'t': 'md', 'x': {
        'es': "Llama a `sets.reduce_cases` una vez por reducción y une las columnas "
              "`<variable>_<reducción>`. Así mallas de distinto tamaño quedan lado a lado en una "
              "tabla. La tabla se guarda también en "
              "`db.stats_results['CADGroup_<id>_stage_<s>']`.",
        'en': "Calls `sets.reduce_cases` once per reduction and joins the "
              "`<variable>_<reduction>` columns. So meshes of different sizes sit side by side "
              "in one table. The table is also stored in "
              "`db.stats_results['CADGroup_<id>_stage_<s>']`."}},
    {'t': 'flow', 'in': ["Vars['1'][var] por caso", "reductions = ('mean', 'min', 'max')"],
     'op': 'compute_stats(id_group, stage, variables, reductions)',
     'out': ['DataFrame: case · n_points · design vars · <var>_<red>', 'db.stats_results[…]']},
    {'t': 'code', 'ds': 'sub', 'x':
        "st = sub.stats.compute_stats(id_group='3', stage=1, variables=[CP, CF],\n"
        "                             reductions=('mean', 'min', 'max'))\n"
        "show = st[['case', 'n_points', f'{CP}_min', f'{CP}_max', f'{CF}_mean']]\n"
        "show.columns = ['case', 'n_points', 'Cp_min', 'Cp_max', 'CfTan_mean']\n"
        "print(show.round(5).to_string(index=False))\n"
        "print(list(sub.stats_results))"},
    {'t': 'md', 'x': {
        'es': "`Cp_min` (el pico de succión) es lo que más se mueve con la malla: −1,41 en `f10` "
              "y entre −2,0 y −2,6 en el resto, sin un orden limpio. Un extremo puntual es una "
              "mala magnitud para un GCI; una integral lo es mucho mejor.",
        'en': "`Cp_min` (the suction peak) moves the most with the mesh: −1.41 on `f10` and "
              "between −2.0 and −2.6 on the rest, with no clean order. A pointwise extreme "
              "is a poor quantity for a GCI; an integral is much better."}},

    # ── representative_size ───────────────────────────────────────────────
    {'t': 'method', 'name': 'representative_size', 'x': {
        'es': "Tamaño de celda representativo `h` a partir del número de celdas.",
        'en': "Representative cell size `h` from the cell count."}},
    {'t': 'md', 'x': {
        'es': "`h = N^(-1/dim)`. En el GCI solo entran cocientes `h_gruesa / h_fina`, así que "
              "la constante (área o volumen) se cancela. `dim` es la dimensión topológica de lo "
              "que se cuenta. Aquí la pared es una tira de **una celda de ancho** (pestaña "
              "reader): sus celdas se reparten a lo largo de una curva, luego `N ∝ 1/h` y "
              "`dim = 1`. Con el valor por defecto (`dim = 2`) los cocientes saldrían en raíz "
              "cuadrada.",
        'en': "`h = N^(-1/dim)`. Only ratios `h_coarse / h_fine` enter the GCI, so the constant "
              "(area or volume) cancels. `dim` is the topological dimension of what is counted. "
              "Here the wall is a strip **one cell wide** (reader tab): its cells are spread "
              "along a curve, so `N ∝ 1/h` and `dim = 1`. With the default (`dim = 2`) the "
              "ratios would come out square-rooted."}},
    {'t': 'flow', 'in': ['n_points = [8181, 6499, 1029]', 'dim'], 'op': 'representative_size(n_points, dim)',
     'out': ['h  (solo importan los cocientes)']},
    {'t': 'code', 'ds': 'sub', 'x':
        "from FotR.characters.stats.coda_single import CODASingleStats\n"
        "N = [8181, 6499, 1029]\n"
        "for dim in (1, 2):\n"
        "    h = CODASingleStats.representative_size(N, dim=dim)\n"
        "    print(f'dim={dim}: h =', h.round(6), '| h(f10)/h(f0.75) =', round(h[2] / h[0], 3))\n"
        "try:\n"
        "    CODASingleStats.representative_size([100, 0])\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},

    # ── richardson ────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'richardson', 'x': {
        'es': "Orden observado, extrapolación de Richardson y GCI sobre tríos de mallas.",
        'en': "Observed order, Richardson extrapolation and GCI over mesh triplets."}},
    {'t': 'md', 'x': {
        'es': "Ordena las mallas de fina a gruesa por `h` y, para cada trío (1 fina, 2 media, "
              "3 gruesa), calcula `r21 = h2/h1`, `r32 = h3/h2`, el orden `p` (punto fijo), el "
              "valor extrapolado `f_ext = (r21^p·f1 − f2)/(r21^p − 1)` y "
              "`GCI_21 = 1,25·|(f1 − f2)/f1|/(r21^p − 1)`. `asymptotic_ratio ≈ 1` indica que el "
              "trío está en el rango asintótico. Si `p` no se puede resolver (dos mallas "
              "iguales, `r = 1`, oscilación) devuelve `NaN` con `converged = False`, nunca un "
              "número inventado. `triplets='consecutive'` usa vecinas; `'all'`, las C(n, 3) "
              "combinaciones.",
        'en': "Sorts the meshes fine to coarse by `h` and, for each triplet (1 fine, 2 medium, "
              "3 coarse), computes `r21 = h2/h1`, `r32 = h3/h2`, the order `p` (fixed point), "
              "the extrapolated value `f_ext = (r21^p·f1 − f2)/(r21^p − 1)` and "
              "`GCI_21 = 1.25·|(f1 − f2)/f1|/(r21^p − 1)`. `asymptotic_ratio ≈ 1` means the "
              "triplet is in the asymptotic range. If `p` cannot be solved (two equal meshes, "
              "`r = 1`, oscillation) it returns `NaN` with `converged = False`, never a made-up "
              "number. `triplets='consecutive'` uses neighbours; `'all'`, all C(n, 3) "
              "combinations."}},
    {'t': 'flow', 'in': ['tabla: una fila por malla', "value_col = 'CoefDrag_mean_stage1'", "n_points + dim  |  h_col"],
     'op': "richardson(table, value_col, size_col, dim, triplets)",
     'out': ['una fila por trío: fine · medium · coarse', 'r21 · r32 · p · f_extrapolated · GCI_21 · asymptotic_ratio · converged']},
    {'t': 'md', 'x': {
        'es': "La magnitud será el coeficiente de resistencia `CoefDrag`, media de las últimas "
              "1000 iteraciones de la etapa 1 (`residuals.get_df_metrics`, que lee los monitores "
              "de pared), unido al número de celdas de `compute_stats`:",
        'en': "The quantity is the drag coefficient `CoefDrag`, averaged over the last 1000 "
              "iterations of stage 1 (`residuals.get_df_metrics`, which reads the wall "
              "monitors), joined to the cell count from `compute_stats`:"}},
    {'t': 'code', 'ds': 'sub', 'x':
        "CD = 'CoefDrag_mean_stage1'\n"
        "tables = {}\n"
        "for name, db in dbs.items():\n"
        "    m = db.residuals.get_df_metrics(var_metrics=['CoefDrag'], iter_var=1000, save=False)\n"
        "    n = db.sets.reduce_cases(CP, stage=1, id_group='3')[['case', 'n_points']]\n"
        "    tables[name] = m.rename(columns={'folder': 'case'})[['case', 'mesh', CD]].merge(n, on='case')\n"
        "print(tables['sub'].round(5).to_string(index=False))"},
    {'t': 'code', 'ds': 'sub', 'x':
        "COLS = ['fine', 'medium', 'coarse', 'r21', 'r32', 'p', 'f_extrapolated', 'GCI_21',\n"
        "        'asymptotic_ratio', 'converged']\n"
        "gci = sub.stats.richardson(tables['sub'], CD, size_col='n_points', dim=1)\n"
        "print(gci[COLS].round(4).to_string(index=False))"},
    {'t': 'md', 'x': {
        'es': "Dos lecciones reales. Primera: `f0.95` y `f1` tienen el mismo número de celdas, "
              "así que en cualquier trío con las dos `r = 1` y sale `NaN`. Segunda: las vecinas "
              "finas se refinan solo un 5 % (`r ≈ 1,05`) y dan órdenes de 10–15, sin sentido "
              "físico para un esquema de segundo orden: el ruido iterativo pesa más que el "
              "refinado. Por eso conviene quitar `f0.95`, quedarse con las mallas que convergieron "
              "(`residuals.update_converged_state`, umbral 1e-4) y buscar entre **todas** las "
              "combinaciones tríos con `r ≥ 1,3` y `0,5 ≤ p ≤ 4`, ordenados por cercanía de "
              "`asymptotic_ratio` a 1:",
        'en': "Two real lessons. First: `f0.95` and `f1` have the same cell count, so any "
              "triplet with both has `r = 1` and gives `NaN`. Second: fine neighbours are only "
              "5 % apart (`r ≈ 1.05`) and give orders of 10–15, physically meaningless for a "
              "second-order scheme: iterative noise outweighs refinement. So it pays to drop "
              "`f0.95`, keep the meshes that converged (`residuals.update_converged_state`, "
              "threshold 1e-4) and search **all** combinations for triplets with `r ≥ 1.3` and "
              "`0.5 ≤ p ≤ 4`, sorted by how close `asymptotic_ratio` is to 1:"}},
    {'t': 'code', 'ds': 'sub', 'x':
        "best, fams = {}, {}\n"
        "for name, db in dbs.items():\n"
        "    db.residuals.update_converged_state(threshold=1e-4)\n"
        "    conv = set(db.df_state.loc[db.df_state['Converged'] == 1, 'folder'])\n"
        "    fam = fams[name] = tables[name][tables[name]['case'].isin(conv - {'f0.95'})]\n"
        "    print(f'{name}: fuera', sorted(set(tables[name][\'case\']) - set(fam[\'case\'])))\n"
        "    allt = db.stats.richardson(fam, CD, size_col='n_points', dim=1, triplets='all')\n"
        "    ok = allt[allt['converged'] & (allt['r21'] >= 1.3) & (allt['r32'] >= 1.3)\n"
        "              & allt['p'].between(0.5, 4)].copy()\n"
        "    ok['|AR-1|'] = (ok['asymptotic_ratio'] - 1).abs()\n"
        "    ok = ok.sort_values('|AR-1|')\n"
        "    best[name] = ok.iloc[0]\n"
        "    print(f'{name}: {len(allt)} tríos, {int(allt.converged.sum())} con p resuelto, {len(ok)} útiles')\n"
        "    print(ok[COLS[:8] + ['|AR-1|']].head(3).round(4).to_string(index=False))"},
    {'t': 'md', 'x': {
        'es': "En subsónico el mejor trío (`f1`/`f1.5`/`f3`) da `p ≈ 0,84` y un GCI del 40 %: "
              "la resistencia sigue bajando al refinar y la familia no está en rango "
              "asintótico. En supersónico, sin `f3` ni `f6`, quedan 4 tríos útiles; el mejor "
              "(`f0.9`/`f2`/`f10`) da `p ≈ 1,2` y GCI ≈ 15 %. Sin el filtro de convergencia, el "
              "mejor trío supersónico era `f1.5`/`f3`/`f6`, con `p ≈ 3,4` y un `f_ext` por "
              "encima de lo que dan las mallas finas: las mallas no convergidas engañan.",
        'en': "In subsonic flow the best triplet (`f1`/`f1.5`/`f3`) gives `p ≈ 0.84` and a 40 % "
              "GCI: drag keeps falling with refinement and the family is not in the asymptotic "
              "range. In supersonic flow, without `f3` and `f6`, 4 usable triplets remain; the "
              "best (`f0.9`/`f2`/`f10`) gives `p ≈ 1.2` and GCI ≈ 15 %. Without the "
              "convergence filter, the best supersonic triplet was `f1.5`/`f3`/`f6`, with "
              "`p ≈ 3.4` and an `f_ext` above what the fine meshes give: unconverged meshes "
              "mislead."}},
    {'t': 'md', 'x': {
        'es': "La figura junta las dos condiciones: `CoefDrag` frente a `h` (con `dim = 1`), el "
              "trío elegido en cada una, la curva de Richardson `f_ext + (f1 − f_ext)·(h/h1)^p` "
              "que pasa por él, el valor extrapolado en `h = 0` (estrella) y la banda GCI sobre "
              "la malla fina del trío. Las cruces son las mallas que quedaron fuera.",
        'en': "The figure puts both conditions together: `CoefDrag` against `h` (with "
              "`dim = 1`), the triplet chosen in each, the Richardson curve "
              "`f_ext + (f1 − f_ext)·(h/h1)^p` through it, the extrapolated value at `h = 0` "
              "(star) and the GCI band on the triplet's fine mesh. Crosses are the meshes left out."}},
    {'t': 'code', 'ds': 'sup', 'x':
        "fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.4))\n"
        "for ax, (name, db) in zip(axes, dbs.items()):\n"
        "    t = tables[name]\n"
        "    h = db.stats.representative_size(t['n_points'], dim=1) * 1e3\n"
        "    b = best[name]\n"
        "    trio = t['case'].isin([b['fine'], b['medium'], b['coarse']])\n"
        "    used = t['case'].isin(fams[name]['case'])\n"
        "    ax.plot(h[used], t.loc[used, CD], 'o', color='0.6', ms=4, label='mallas')\n"
        "    ax.plot(h[~used], t.loc[~used, CD], 'x', color='0.4', ms=5, label='fuera')\n"
        "    ax.plot(h[trio], t.loc[trio, CD], 'o', color='C0', ms=6, label='trío')\n"
        "    hh = np.linspace(0, h.max() * 1.02, 100)\n"
        "    f1, fe = b['f1'], b['f_extrapolated']\n"
        "    ax.plot(hh, fe + (f1 - fe) * (hh / (b['h1'] * 1e3)) ** b['p'], 'C0--', lw=1,\n"
        "            label=f\"Richardson, p = {b['p']:.2f}\")\n"
        "    ax.plot(0, fe, '*', color='C3', ms=11, label=f'f_ext = {fe:.4f}')\n"
        "    ax.errorbar(b['h1'] * 1e3, f1, yerr=b['GCI_21'] * abs(f1), color='C3', capsize=4,\n"
        "                label=f\"GCI_21 = {100 * b['GCI_21']:.1f} %\")\n"
        "    ax.set(title=f\"{name}: M = {db.df_state['mach'].iloc[0]:.2f}\", xlabel='h = N$^{-1}$ (×10³)')\n"
        "    ax.legend(fontsize=7)\n"
        "axes[0].set_ylabel('CoefDrag (media etapa 1)')"},
    {'t': 'md', 'x': {
        'es': "`richardson` necesita al menos tres mallas con valor; con menos lo dice:",
        'en': "`richardson` needs at least three meshes with a value; with fewer it says so:"}},
    {'t': 'code', 'ds': 'sub', 'x':
        "try:\n"
        "    sub.stats.richardson(tables['sub'].head(2), CD)\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'note', 'x': {
        'es': "El criterio de elección del trío (cercanía de `asymptotic_ratio` a 1) es de este "
              "cuaderno, no de la librería: `richardson` solo calcula. El estudio completo, con "
              "una puntuación de tríos de varios términos, está en "
              "`examples/TIFON_database_CODA/coda_single_GCI_en.ipynb`.",
        'en': "The triplet choice criterion (`asymptotic_ratio` close to 1) belongs to this "
              "notebook, not to the library: `richardson` only computes. The full study, with a "
              "multi-term triplet score, is in "
              "`examples/TIFON_database_CODA/coda_single_GCI_en.ipynb`."}},
]
