KEY = ('sam', 'Gardener', None)

INTRO = {
    'es': "`SAM.Gardener` convierte los arrays de una base (coordenadas, condiciones de vuelo, "
          "campos) en **una sola tabla 2-D** para entrenar un modelo. Cada fila es un par "
          "(punto, caso) y las columnas van siempre en el mismo orden: "
          "`[coordenadas | condiciones | auxiliares | salidas]`. Devuelve la tabla en bruto "
          "(`tensor`) y normalizada min-max (`scaled`), con los `mins`/`maxs` usados. Normalmente "
          "se llega aquí desde `sets.create_jset`; este cuaderno lo llama a mano.",
    'en': "`SAM.Gardener` turns the arrays of a database (coordinates, flight conditions, "
          "fields) into **one single 2-D table** to train a model. Every row is a (point, case) "
          "pair and the columns always come in the same order: "
          "`[coordinates | conditions | auxiliary | outputs]`. It returns the raw table "
          "(`tensor`) and its min-max normalised twin (`scaled`), with the `mins`/`maxs` used. "
          "You usually get here through `sets.create_jset`; this notebook calls it by hand.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`rans5/pylom_format/CADGroup_3_stage_1.h5`: el perfil (8181 puntos) de los 280 "
              "casos TIFON, con `Cp`, `Cf` tangencial e `y+` por punto y caso, y `aoa`, `mach` por "
              "caso. Se lee con `SAM.HDF5reader`.",
        'en': "`rans5/pylom_format/CADGroup_3_stage_1.h5`: the aerofoil (8181 points) of the 280 "
              "TIFON cases, with `Cp`, tangential `Cf` and `y+` per point and case, and `aoa`, "
              "`mach` per case. Read with `SAM.HDF5reader`."}},
]

RANS5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5'"
FIELD = "'DATASET/FIELDS/BoundaryValues_{}/value'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "Primero los datos. El perfil es 2-D: `y` vale 0,5 en todos los puntos, así que "
              "solo se usan `x` y `z`. Los campos tienen forma `(puntos, casos)`.",
        'en': "First the data. The aerofoil is 2-D: `y` is 0.5 at every point, so only `x` and "
              "`z` are used. Fields have shape `(points, cases)`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import numpy as np, torch\n"
        "from FotR import SAM\n\n"
        f"h5 = SAM.HDF5reader({RANS5})\n"
        "xz = h5.load_to_numpy('DATASET/xyz')[:, [0, 2]]\n"
        f"cp = h5.load_to_numpy({FIELD}.format('CoefPressure'))\n"
        f"cf = h5.load_to_numpy({FIELD}.format('CoefSkinFrictionTangential'))\n"
        f"yplus = h5.load_to_numpy({FIELD}.format('YPlusFirstCell'))\n"
        "flcc = np.c_[h5.load_to_numpy('DATASET/VARIABLES/aoa/value'),\n"
        "             h5.load_to_numpy('DATASET/VARIABLES/mach/value')]\n"
        "print('xz', xz.shape, '| flcc (aoa, mach)', flcc.shape, '| cp, cf, y+', cp.shape)"},

    # ── create_final_tensor ───────────────────────────────────────────────
    {'t': 'method', 'name': 'create_final_tensor', 'x': {
        'es': "Monta la tabla `[coords | condiciones | aux | salidas]` y su versión normalizada.",
        'en': "Builds the `[coords | conditions | aux | outputs]` table and its normalised twin."}},
    {'t': 'md', 'x': {
        'es': "Las coordenadas se **repiten** una vez por caso y cada condición se **estira** a "
              "todos los puntos de su caso. Las filas van caso a caso: primero los 8181 puntos "
              "del caso 0, luego los del caso 1… `idx_flcc` elige casos. Aquí, 3 casos y solo "
              "`Cp`: 3 × 8181 filas y 5 columnas (x, z, aoa, mach, Cp).",
        'en': "Coordinates are **repeated** once per case and each condition is **stretched** to "
              "every point of its case. Rows go case by case: first the 8181 points of case 0, "
              "then those of case 1… `idx_flcc` picks cases. Here, 3 cases and only `Cp`: "
              "3 × 8181 rows and 5 columns (x, z, aoa, mach, Cp)."}},
    {'t': 'flow', 'in': ['tensor_ptos (8181, 2)', 'tensor_flcc (280, 2)', 'tensors_out [Cp (8181, 280)]'],
     'op': 'create_final_tensor(idx_flcc=[…])',
     'out': ["'tensor' / 'scaled' (n_ptos·n_casos, 5)", "'mins', 'maxs', 'info'"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "casos = [int(i) for i in np.argsort(flcc[:, 1])[[0, 140, 279]]]   # mach mín., medio, máx.\n"
        "A = SAM.Gardener.create_final_tensor(xz, flcc, [cp], idx_flcc=casos, verbose=True)\n"
        "print(A['info'])\n"
        "torch.set_printoptions(precision=3, sci_mode=False)\n"
        "print('fila 0    ', A['tensor'][0])\n"
        "print('fila 8181 ', A['tensor'][8181], ' <- primer punto del 2.º caso')\n"
        "print('mins', A['mins'])\n"
        "print('maxs', A['maxs'])"},
    {'t': 'md', 'x': {
        'es': "Leyendo la tabla por bloques de 8181 filas se recupera cada caso. En `scaled` "
              "cada columna va de 0 a 1.",
        'en': "Reading the table in blocks of 8181 rows gives each case back. In `scaled` every "
              "column goes from 0 to 1."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import matplotlib.pyplot as plt\n"
        "T, S = A['tensor'].numpy(), A['scaled'].numpy()\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))\n"
        "for k in range(3):\n"
        "    b = slice(k * 8181, (k + 1) * 8181)\n"
        "    ax[0].scatter(T[b, 0], T[b, 4], s=0.5, label=f'filas {b.start}…{b.stop - 1}')\n"
        "    ax[1].scatter(S[b, 0], S[b, 4], s=0.5)\n"
        "ax[0].invert_yaxis(); ax[1].invert_yaxis()\n"
        "ax[0].set(xlabel='x', ylabel='Cp', title=\"'tensor'\")\n"
        "ax[1].set(xlabel='x escalada', ylabel='Cp escalado', title=\"'scaled'\")\n"
        "ax[0].legend(markerscale=8, fontsize=7)\n"
        "fig.tight_layout()"},
    {'t': 'md', 'x': {
        'es': "Segundo ejemplo, con todo: dos salidas apiladas en un array 3-D `(puntos, casos, 2)` "
              "y `y+` como **auxiliar** (entra como columna de entrada, no de salida). `sol` "
              "elige canales de las salidas 3-D: con `sol=1` queda solo `Cf`. `info` cuenta "
              "entradas y salidas.",
        'en': "Second example, with everything: two outputs stacked in a 3-D array "
              "`(points, cases, 2)` and `y+` as **auxiliary** (it goes in as an input column, not "
              "an output). `sol` picks channels of the 3-D outputs: with `sol=1` only `Cf` is "
              "left. `info` counts inputs and outputs."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "out = np.stack([cp, cf], axis=2)\n"
        "for sol in ['all', 1]:\n"
        "    r = SAM.Gardener.create_final_tensor(xz, flcc, [out], tensors_aux=[yplus],\n"
        "                                         sol=sol, idx_flcc=casos)\n"
        "    print(f'sol={sol!r:5}', tuple(r['tensor'].shape), r['info'])"},

    # ── concatenate_sets ──────────────────────────────────────────────────
    {'t': 'method', 'name': 'concatenate_sets', 'x': {
        'es': "Apila varias tablas ya montadas y se queda con la normalización de una de ellas.",
        'en': "Stacks several built tables and keeps the normalisation of one of them."}},
    {'t': 'md', 'x': {
        'es': "`concatenate_sets` **no vuelve a normalizar**: une `tensor` y `scaled` tal cual y "
              "copia `mins`, `maxs` e `info` del conjunto `ref`. Para que `scaled` sea coherente, "
              "el segundo conjunto se monta con `ref=` del primero. Si no, el mismo valor de `Cp` "
              "acaba con dos escalas distintas.",
        'en': "`concatenate_sets` **does not normalise again**: it joins `tensor` and `scaled` as "
              "they are and copies `mins`, `maxs` and `info` from set `ref`. For `scaled` to be "
              "consistent, the second set is built with `ref=` from the first. Otherwise the same "
              "`Cp` value ends up on two different scales."}},
    {'t': 'flow', 'in': ['A  (casos 1-3)', 'B  (otros casos, ref=A)'],
     'op': 'concatenate_sets((A, B), ref=0)', 'out': ['tensor/scaled apilados', 'mins/maxs de A']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "otros = [0, 1, 2]\n"
        "B_propio = SAM.Gardener.create_final_tensor(xz, flcc, [cp], idx_flcc=otros)\n"
        "B_conref = SAM.Gardener.create_final_tensor(xz, flcc, [cp], idx_flcc=otros, ref=A)\n"
        "for nombre, B in [('B sin ref', B_propio), ('B con ref=A', B_conref)]:\n"
        "    AB = SAM.Gardener.concatenate_sets((A, B), ref=0)\n"
        "    cpB = AB['scaled'][len(A['tensor']):, 4]\n"
        "    print(f\"{nombre:12} filas {tuple(AB['tensor'].shape)} | Cp escalado de B en \"\n"
        "          f\"[{cpB.min():.3f}, {cpB.max():.3f}] | mins == A: {torch.equal(AB['mins'], A['mins'])}\")"},
    {'t': 'md', 'x': {
        'es': "Sin `ref`, los casos de B se escalan con su propio mínimo y máximo y ocupan "
              "[0, 1] enteros. Con `ref=A`, caen dentro (o fuera) del rango de A, que es lo que "
              "dicen los `mins`/`maxs` del resultado. `score=True` todavía no está hecho:",
        'en': "Without `ref`, the cases of B are scaled with their own min and max and fill "
              "the whole [0, 1]. With `ref=A`, they land inside (or outside) the range of A, which "
              "is what the `mins`/`maxs` of the result say. `score=True` is not done yet:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    SAM.Gardener.concatenate_sets((A, B_conref), score=True)\n"
        "except NotImplementedError as err:\n"
        "    print('NotImplementedError:', err)"},

    # ── create_final_tensor_scored ────────────────────────────────────────
    {'t': 'method', 'name': 'create_final_tensor_scored', 'x': {
        'es': "Como `create_final_tensor`, más una puntuación por fila que premia los valores raros.",
        'en': "Like `create_final_tensor`, plus a per-row score that rewards rare values."}},
    {'t': 'md', 'x': {
        'es': "Hace un histograma de 100 intervalos de cada salida, convierte la frecuencia de "
              "cada intervalo en un peso con `score_law` (`'inv'` = 1/frecuencia, `'linear'` = "
              "1 − frecuencia/máx., …), lo lleva a [0, 1] y da a cada fila el peso de su "
              "intervalo. Así un muestreador puede dar más peso a los `Cp` poco frecuentes "
              "(picos de succión, ondas de choque). Acepta `torch.Tensor` o `np.ndarray`, sin "
              "auxiliares. `n=20` usa los 20 primeros casos.",
        'en': "It builds a 100-bin histogram of each output, turns the frequency of each bin "
              "into a weight with `score_law` (`'inv'` = 1/frequency, `'linear'` = "
              "1 − frequency/max, …), maps it to [0, 1] and gives each row the weight of its bin. "
              "That way a sampler can weight the rare `Cp` values more (suction peaks, shocks). "
              "It takes `torch.Tensor` or `np.ndarray`, no auxiliaries. `n=20` uses the first 20 "
              "cases."}},
    {'t': 'flow', 'in': ['ptos, flcc (torch)', 'tensor_out (8181, 280[, 1])', "score_law"],
     'op': 'create_final_tensor_scored(n=20)',
     'out': ["'tensor', 'scaled'", "'score' por fila", "'n_vec', 'bin_vec', 'score_per_bin'"]},
    {'t': 'code', 'ds': 'rans5', 'x':
        "P, F, OUT = torch.from_numpy(xz), torch.from_numpy(flcc), torch.from_numpy(cp).unsqueeze(2)\n"
        "sc = {}\n"
        "for law in ['inv', 'linear']:\n"
        "    sc[law] = SAM.Gardener.create_final_tensor_scored(P, F, OUT, score_law=law, n=20)\n"
        "r = sc['inv']\n"
        "print({k: tuple(v.shape) for k, v in r.items() if hasattr(v, 'shape')})\n"
        "print('filas por intervalo: máx.', int(r['n_vec'].max()), '| mín. (no vacíos)',\n"
        "      int(r['n_vec'][r['n_vec'] > 0].min()))"},
    {'t': 'md', 'x': {
        'es': "Izquierda: casi todo el `Cp` está entre −0,5 y 1; por encima quedan muy pocas "
              "filas (escala log). Derecha: el peso de cada intervalo. Con `'inv'` solo sube en "
              "los intervalos casi vacíos; con `'linear'` sube en cuanto la frecuencia baja del "
              "máximo. Los intervalos vacíos reciben peso 1 en las dos leyes, pero no tienen filas.",
        'en': "Left: almost all `Cp` sits between −0.5 and 1; above that there are very few rows "
              "(log scale). Right: the weight of each bin. With `'inv'` it only rises in nearly "
              "empty bins; with `'linear'` it rises as soon as the frequency drops below the "
              "maximum. Empty bins get weight 1 under both laws, but they hold no rows."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "cpv = r['tensor'][:, -1].numpy()\n"
        "edges = np.histogram(cpv, bins=100)[1]\n"
        "mid = 0.5 * (edges[1:] + edges[:-1])\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))\n"
        "ax[0].bar(mid, r['n_vec'][0], width=np.diff(edges), color='grey')\n"
        "ax[0].set(yscale='log', xlabel='Cp', ylabel='filas', title='histograma (n_vec)')\n"
        "for law, s in sc.items():\n"
        "    ax[1].plot(mid, s['score_per_bin'][0], marker='.', label=law)\n"
        "ax[1].set(xlabel='Cp', ylabel='peso', title='score_per_bin')\n"
        "ax[1].legend()\n"
        "fig.tight_layout()"},
    {'t': 'md', 'x': {
        'es': "`sol` elige canales de salida (un entero o una lista) y conserva el eje de canal, "
              "así que la puntuación tiene siempre una columna por canal. Con numpy directamente "
              "y dos canales (`Cp`, `Cf`), quedándose solo con `Cf`:",
        'en': "`sol` picks output channels (an integer or a list) and keeps the channel axis, so "
              "the score always has one column per channel. With numpy directly and two "
              "channels (`Cp`, `Cf`), keeping only `Cf`:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "dos = np.stack([cp, cf], axis=2)                    # (8181, 280, 2), numpy\n"
        "r_cf = SAM.Gardener.create_final_tensor_scored(xz, flcc, dos, score_law='inv', sol=1, n=20)\n"
        "print('tensor', tuple(r_cf['tensor'].shape), '| score', tuple(r_cf['score'].shape))"},

    # ── reduce_dataset_per_frequency ──────────────────────────────────────
    {'t': 'method', 'name': 'reduce_dataset_per_frequency', 'x': {
        'es': "Quita filas de los intervalos más poblados para equilibrar el conjunto.",
        'en': "Removes rows from the most crowded bins to balance the set."}},
    {'t': 'md', 'x': {
        'es': "Parte de un conjunto **con puntuación**. Busca los intervalos de la primera "
              "salida con más de `lim` filas y borra al azar una fracción `reduce_factor` de sus "
              "filas. Después vuelve a normalizar. El borrado usa `torch.randperm`: fija la "
              "semilla si quieres repetirlo.",
        'en': "It starts from a **scored** set. It looks for the bins of the first output with "
              "more than `lim` rows and randomly deletes a `reduce_factor` fraction of their "
              "rows. Then it normalises again. Deletion uses `torch.randperm`: set the seed if you "
              "want to repeat it."}},
    {'t': 'flow', 'in': ['conjunto con score', 'lim, reduce_factor'],
     'op': 'reduce_dataset_per_frequency()', 'out': ['menos filas', 'score / n_vec / bin_vec nuevos']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "torch.manual_seed(0)\n"
        "red = SAM.Gardener.reduce_dataset_per_frequency(r, lim=2000, reduce_factor=0.8)\n"
        "print('intervalos con > 2000 filas:', int((r['n_vec'][0] > 2000).sum()), 'de 100')\n"
        "print('filas:', len(r['tensor']), '->', len(red['tensor']))\n\n"
        "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
        "ax.hist(r['tensor'][:, -1], bins=edges, color='grey', label='original')\n"
        "ax.hist(red['tensor'][:, -1], bins=edges, color='tab:orange', alpha=0.8, label='reducido')\n"
        "ax.axhline(2000, color='k', ls='--', lw=0.8)\n"
        "ax.set(yscale='log', xlabel='Cp', ylabel='filas', title='lim=2000, reduce_factor=0.8')\n"
        "ax.legend()"},
    {'t': 'md', 'x': {
        'es': "Los nuevos `n_vec`, `bin_vec` y `score` se calculan sobre cada salida, que está en "
              "la columna `info['ninputs'] + c` del tensor (aquí la 4, después de x, z, aoa y "
              "mach). La comprobación:",
        'en': "The new `n_vec`, `bin_vec` and `score` are computed on each output, which is "
              "column `info['ninputs'] + c` of the tensor (here 4, after x, z, aoa and mach). "
              "The check:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "T = red['tensor'].numpy()\n"
        "for col, name in [(0, 'x'), (r['info']['ninputs'], 'Cp')]:\n"
        "    same = np.array_equal(red['n_vec'][0].numpy(), np.histogram(T[:, col], bins=100)[0])\n"
        "    print(f'n_vec nuevo == histograma de {name:2}: {same}')"},
    {'t': 'note', 'x': {
        'es': "`plot_path=` guarda `hist_dataset_reduced.png` en esa carpeta: histogramas de la "
              "primera salida y de su puntuación, antes y después. La figura se cierra, no se "
              "muestra.",
        'en': "`plot_path=` saves `hist_dataset_reduced.png` in that folder: histograms of the "
              "first output and its score, before and after. The figure is closed, not shown."}},
]
