KEY = ('sam', 'Weapons', None)

INTRO = {
    'es': "`SAM.Weapons` trabaja con arrays sueltos de puntos y valores, sin saber de qué base "
          "vienen. Tiene tres trabajos públicos: **ordenar** una nube de puntos de superficie "
          "(cuatro métodos), **derivar** (a lo largo de la superficie, por diferencias finitas y "
          "por Green-Gauss sobre triángulos) y **agrupar** con una mezcla de gaussianas (`GMM`). "
          "Los núcleos de interpolación `_interpolate_*` son privados y se usan desde `sets`.",
    'en': "`SAM.Weapons` works on loose arrays of points and values, with no knowledge of the "
          "database they came from. It has three public jobs: **ordering** a surface point cloud "
          "(four methods), **differentiating** (along the surface, by finite differences and by "
          "Green-Gauss on triangles) and **clustering** with a Gaussian mixture (`GMM`). The "
          "`_interpolate_*` kernels are private and are used from `sets`.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: perfil 2D extruido una celda en `y`, resuelto con CODA. Se lee "
              "el `output_1_surface.vtu` de dos casos (`aoa_0.0222_mach_1.0715`, supersónico, y "
              "`aoa_1.5935_mach_0.7492`, transónico) con pyvista. El grupo CAD 3 es el perfil: "
              "8181 celdas; se usan sus centros en el plano (x, z) y el `Cp` de cada celda. Los dos casos comparten malla: mismos puntos, distinto `Cp`.",
        'en': "`data_TIFON/rans5`: 2D aerofoil extruded one cell in `y`, solved with CODA. The "
              "`output_1_surface.vtu` of two cases (`aoa_0.0222_mach_1.0715`, supersonic, and "
              "`aoa_1.5935_mach_0.7492`, transonic) is read with pyvista. CAD group 3 is the "
              "aerofoil: 8181 cells; their centres in the (x, z) plane and the `Cp` of each cell "
              "are used. Both cases share the mesh: same points, different `Cp`."}},
    {'id': 'sint', 'x': {
        'es': "Datos **sintéticos** creados en la propia celda (funciones analíticas como "
              "`sin(x)` o `2x + 3y`), para comparar con la derivada exacta.",
        'en': "**Synthetic** data built in the cell itself (analytic functions such as `sin(x)` "
              "or `2x + 3y`), to compare against the exact derivative."}},
]

R = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/outputs/'"

CELLS = [
    # ── loading ──────────────────────────────────────────────────────────
    {'t': 'md', 'x': {
        'es': "Primero, los datos. Una función corta lee la superficie, se queda con el grupo CAD 3 "
              "(el perfil) y devuelve los centros de celda en (x, z) y su `Cp`. Los puntos llegan "
              "**en el orden del fichero**, que no sigue el contorno: entre dos puntos seguidos "
              "hay saltos de hasta 0,14 (el perfil mide 0,35 de cuerda).",
        'en': "Data first. A short function reads the surface, keeps CAD group 3 (the aerofoil) "
              "and returns the cell centres in (x, z) and their `Cp`. The points arrive **in file "
              "order**, which does not follow the contour: between two consecutive points there "
              "are jumps of up to 0.14 (the chord is 0.35)."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import numpy as np, pyvista as pv, matplotlib.pyplot as plt\n"
        "from FotR import SAM\n\n"
        f"R = {R}\n"
        "def perfil(caso):\n"
        "    m = pv.read(R + caso + '/output_1_surface.vtu')\n"
        "    s = m.extract_cells(np.where(m.cell_data['CADGroupID'] == 3)[0])\n"
        "    return s.cell_centers().points[:, [0, 2]], s.cell_data['BoundaryValues_CoefPressure']\n\n"
        "def saltos(p):  # longitud de la polilínea y mayor salto entre puntos seguidos\n"
        "    d = np.linalg.norm(np.diff(p, axis=0), axis=1)\n"
        "    return f'longitud {d.sum():8.3f} | mayor salto {d.max():.4f}'\n\n"
        "def dibuja(ax, p, titulo):  # polilínea en el orden dado, color = posición en la secuencia\n"
        "    ax.plot(p[:, 0], p[:, 1], 'k-', lw=0.3)\n"
        "    ax.scatter(p[:, 0], p[:, 1], c=np.arange(len(p)), s=2, cmap='viridis')\n"
        "    ax.set(title=titulo, xlabel='x', ylabel='z')\n\n"
        "xz1, cp1 = perfil('aoa_0.0222_mach_1.0715')\n"
        "xz2, cp2 = perfil('aoa_1.5935_mach_0.7492')\n"
        "print('caso 1:', xz1.shape, '| caso 2:', xz2.shape)\n"
        "print('orden del fichero:', saltos(xz1))"},

    # ── sort_by_centroid ─────────────────────────────────────────────────
    {'t': 'method', 'name': 'sort_by_centroid', 'x': {
        'es': "Ordena por ángulo polar alrededor del centroide.",
        'en': "Sorts by polar angle around the centroid."}},
    {'t': 'md', 'x': {
        'es': "Resta el centroide, busca el plano principal con una SVD (PCA) y ordena los puntos "
              "por su ángulo `arctan2` en ese plano. Es exacto para curvas **cerradas y "
              "estrelladas** respecto al centroide, como este perfil. Si la nube es casi una "
              "recta, cae a `lexsort`. Devuelve los puntos ordenados y el índice (`int32`) para "
              "reordenar cualquier campo.",
        'en': "It subtracts the centroid, finds the principal plane with an SVD (PCA) and sorts "
              "the points by their `arctan2` angle in that plane. It is exact for **closed, "
              "star-shaped** curves around the centroid, like this aerofoil. If the cloud is almost "
              "a straight line it falls back to `lexsort`. It returns the sorted points and the "
              "index (`int32`) to reorder any field."}},
    {'t': 'flow', 'in': ['points (N, D)'], 'op': 'sort_by_centroid(points)',
     'out': ['sorted_points (N, D)', 'order (N,) int32']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "p1, o1 = SAM.Weapons.sort_by_centroid(xz1)\n"
        "cp1s = cp1[o1]                      # el mismo índice reordena el campo\n"
        "print('sort_by_centroid: ', saltos(p1), '|', o1.dtype)\n\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3))\n"
        "dibuja(ax[0], xz1, 'orden del fichero')\n"
        "dibuja(ax[1], p1, 'sort_by_centroid')\n"
        "fig.tight_layout()"},
    {'t': 'md', 'x': {
        'es': "La longitud de la polilínea pasa de 3,08 a 0,69, que es dos veces la cuerda: el "
              "recorrido da una sola vuelta al perfil. (Los ejes no están a escala: el perfil "
              "tiene un 4 % de espesor.) El color muestra que la secuencia empieza en el borde de "
              "ataque (ángulo −π) y gira en un solo sentido.",
        'en': "The polyline length drops from 3.08 to 0.69, twice the chord: the path goes round "
              "the aerofoil once. (Axes are not to scale: the aerofoil is 4 % thick.) The colour "
              "shows that the sequence starts at the leading edge (angle −π) and turns one way."}},

    # ── sort_lexsort ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'sort_lexsort', 'x': {
        'es': "Orden lexicográfico por columnas.",
        'en': "Lexicographic order by columns."}},
    {'t': 'md', 'x': {
        'es': "Ordena por una columna y desempata con las siguientes. La docstring dice que la "
              "clave principal es la **última** columna, pero el código pasa las columnas "
              "invertidas a `np.lexsort`, así que la clave principal es la **primera**. Un "
              "ejemplo sintético de cuatro puntos lo deja claro:",
        'en': "It sorts by one column and breaks ties with the next ones. The docstring says the "
              "primary key is the **last** column, but the code passes the columns reversed to "
              "`np.lexsort`, so the primary key is the **first** one. A four-point synthetic "
              "example makes it clear:"}},
    {'t': 'flow', 'in': ['points (N, D)'], 'op': 'sort_lexsort(points)',
     'out': ['sorted_points (N, D)', 'order (N,)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "pts = np.array([[2, 0], [1, 1], [1, 0], [0, 2]])   # sintético\n"
        "ordenados, idx = SAM.Weapons.sort_lexsort(pts)\n"
        "print(ordenados.tolist(), idx.tolist())"},
    {'t': 'md', 'x': {
        'es': "Ordenado por la primera columna (0, 1, 1, 2) y, en el empate, por la segunda. En "
              "una curva cerrada esto mezcla extradós e intradós: el recorrido salta de una cara "
              "a otra en cada paso. Sirve para curvas abiertas monótonas en `x`, no para un perfil.",
        'en': "Sorted by the first column (0, 1, 1, 2) and, on the tie, by the second. On a "
              "closed curve this mixes upper and lower surfaces: the path jumps from one side to "
              "the other at every step. It suits open curves monotonic in `x`, not an aerofoil."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "pl, ol = SAM.Weapons.sort_lexsort(xz1)\n"
        "print('sort_lexsort:', saltos(pl))\n"
        "fig, ax = plt.subplots(figsize=(7, 2.6))\n"
        "dibuja(ax, pl[(pl[:, 0] > 0) & (pl[:, 0] < 0.02)], 'sort_lexsort, zoom 0 < x < 0.02')"},

    # ── sort_closed_curve_by_kdtree ──────────────────────────────────────
    {'t': 'method', 'name': 'sort_closed_curve_by_kdtree', 'x': {
        'es': "Encadena vecinos más cercanos siguiendo la tangente.",
        'en': "Chains nearest neighbours following the tangent."}},
    {'t': 'md', 'x': {
        'es': "Empieza en el punto más aislado (o en `start_index`) y en cada paso elige, entre "
              "sus `k` vecinos no visitados, el que menos se desvía de la dirección suavizada "
              "(`alpha` pondera la dirección anterior). Prohíbe volver hacia atrás; si no queda "
              "candidato, salta al punto libre más cercano. No necesita que la curva sea "
              "estrellada, pero puede **dejarse puntos atrás**.",
        'en': "It starts at the most isolated point (or at `start_index`) and at each step picks, "
              "among its `k` unvisited neighbours, the one that deviates least from the smoothed "
              "direction (`alpha` weights the previous direction). Going backwards is forbidden; "
              "if no candidate is left it jumps to the nearest free point. The curve need not be "
              "star-shaped, but it can **leave points behind**."}},
    {'t': 'flow', 'in': ['points (N, D)', 'k, start_index, alpha'],
     'op': 'sort_closed_curve_by_kdtree(points, k=10, alpha=0.7)',
     'out': ['ordered_points (N, D)', 'order (N,)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "le = int(np.argmin(xz1[:, 0]))                       # punto del borde de ataque\n"
        "for kw in [dict(), dict(k=12, alpha=0.8), dict(start_index=le)]:\n"
        "    pk, ok = SAM.Weapons.sort_closed_curve_by_kdtree(xz1, **kw)\n"
        "    d = np.linalg.norm(np.diff(pk, axis=0), axis=1)\n"
        "    j = np.where(d > 0.01)[0]\n"
        "    print(f'{str(kw):22s}', saltos(pk), '| saltos > 0.01 en', j.tolist())\n\n"
        "fig, ax = plt.subplots(figsize=(7, 2.8))\n"
        "dibuja(ax, pk, 'sort_closed_curve_by_kdtree(start_index=le)')\n"
        "ax.plot(pk[j[0]:j[0] + 2, 0], pk[j[0]:j[0] + 2, 1], 'r-', lw=2, label='salto')\n"
        "ax.legend()"},
    {'t': 'md', 'x': {
        'es': "Con las tres configuraciones la cadena recorre casi todo el contorno, llega a un "
              "borde con entre 12 y 59 de los 8181 puntos sin visitar y cruza de vuelta (la línea roja, de longitud "
              "≈ 0,33) para recogerlos. Para este perfil `sort_by_centroid` da un resultado "
              "limpio y es más rápido.",
        'en': "With all three settings the chain walks almost the whole contour, reaches one edge "
              "with between 12 and 59 of the 8181 points unvisited and crosses back (the red line, length ≈ 0.33) to collect "
              "them. For this aerofoil `sort_by_centroid` gives a clean result and is faster."}},

    # ── sort_points_by_hull_projection ───────────────────────────────────
    {'t': 'method', 'name': 'sort_points_by_hull_projection', 'x': {
        'es': "Proyecta sobre la envolvente cóncava y ordena por abscisa curvilínea.",
        'en': "Projects onto the concave hull and sorts by curvilinear abscissa."}},
    {'t': 'md', 'x': {
        'es': "Triangula (Delaunay), quita los triángulos con circunradio ≥ `alpha` y se queda con "
              "el borde: la envolvente cóncava. Luego proyecta cada punto sobre ese borde y ordena "
              "por la distancia recorrida. Solo 2D. La proyección es un doble bucle en Python "
              "(puntos × segmentos de la envolvente), así que el coste crece como N²: aquí se usa "
              "uno de cada 40 puntos.",
        'en': "It triangulates (Delaunay), removes triangles with circumradius ≥ `alpha` and keeps "
              "the border: the concave hull. Then it projects every point onto that border and "
              "sorts by distance travelled. 2D only. The projection is a double Python loop "
              "(points × hull segments), so the cost grows as N²: one point in 40 is used here."}},
    {'t': 'flow', 'in': ['points (N, 2)', 'alpha'], 'op': 'sort_points_by_hull_projection(points, alpha=1.5)',
     'out': ['ordered_points (N, 2)', 'order (N,)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import time\n"
        "sub = xz1[::40]\n"
        "t0 = time.time()\n"
        "ph, oh = SAM.Weapons.sort_points_by_hull_projection(sub, alpha=1.5)\n"
        "print(len(sub), f'puntos en {time.time() - t0:.1f} s |', saltos(ph))\n"
        "fig, ax = plt.subplots(figsize=(7, 2.6))\n"
        "dibuja(ax, ph, 'sort_points_by_hull_projection (1 de cada 40 puntos)')"},

    # ── surface_derivative ───────────────────────────────────────────────
    {'t': 'method', 'name': 'surface_derivative', 'x': {
        'es': "Primera o segunda derivada respecto a la longitud de arco.",
        'en': "First or second derivative with respect to arc length."}},
    {'t': 'md', 'x': {
        'es': "Necesita los puntos **ya ordenados**. Calcula la longitud de arco `s` acumulando "
              "distancias y deriva `f` respecto a `s`. Con `stencil_width=1` usa `np.gradient` "
              "(diferencias centradas); con `stencil_width > 1` ajusta un polinomio local de grado "
              "`poly_order` a los `2·stencil_width + 1` puntos vecinos y deriva el polinomio, lo "
              "que filtra ruido. Acepta numpy o torch y devuelve el mismo tipo. Primero, una "
              "comprobación sintética en una circunferencia de radio 2 con `f = sin θ`, cuya "
              "derivada exacta es `cos θ / 2`:",
        'en': "It needs the points **already ordered**. It builds the arc length `s` by summing "
              "distances and differentiates `f` with respect to `s`. With `stencil_width=1` it "
              "uses `np.gradient` (central differences); with `stencil_width > 1` it fits a local "
              "polynomial of degree `poly_order` to the `2·stencil_width + 1` neighbours and "
              "differentiates the polynomial, which filters noise. It accepts numpy or torch and "
              "returns the same type. First a synthetic check on a circle of radius 2 with "
              "`f = sin θ`, whose exact derivative is `cos θ / 2`:"}},
    {'t': 'flow', 'in': ['X ordenados (N, D)', 'f (N,) o (N, ncases)'],
     'op': 'surface_derivative(X, f, order=1, stencil_width=1)',
     'out': ['df/ds  (misma forma y tipo que f)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "th = np.sort(np.random.default_rng(0).uniform(0, 2 * np.pi, 200))   # sintético\n"
        "circ = 2 * np.c_[np.cos(th), np.sin(th)]\n"
        "f = np.sin(th)\n"
        "ruido = 1e-3 * np.random.default_rng(1).standard_normal(200)        # sintético\n"
        "for sw in (1, 3, 5):\n"
        "    e = [np.abs(SAM.Weapons.surface_derivative(circ, ff, stencil_width=sw) - np.cos(th) / 2).max()\n"
        "         for ff in (f, f + ruido)]\n"
        "    print(f'stencil_width={sw}: error máx {e[0]:.1e} sin ruido | {e[1]:.1e} con ruido 1e-3')"},
    {'t': 'md', 'x': {
        'es': "Sin ruido gana `stencil_width=1`: el polinomio de grado 2 sobre más puntos añade "
              "sesgo. Con un ruido de 1e-3 el ajuste local gana, porque las diferencias "
              "centradas amplifican el ruido al dividir por pasos pequeños.",
        'en': "Without noise `stencil_width=1` wins: the degree-2 polynomial over more points "
              "adds bias. With 1e-3 noise the local fit wins, because central differences "
              "amplify noise when dividing by small steps."}},
    {'t': 'md', 'x': {
        'es': "Ahora el `Cp` real del caso supersónico, ya ordenado con `sort_by_centroid`. Se "
              "dibuja el extradós (z > 0): diferencias centradas frente a un ajuste local de 11 "
              "puntos. En los bordes de ataque y de salida las celdas son diminutas y la derivada "
              "se dispara; se recorta el eje vertical. Como `sort_by_centroid` gira de −π a π, "
              "en el extradós `s` avanza del borde de salida al de ataque.",
        'en': "Now the real `Cp` of the supersonic case, already sorted with `sort_by_centroid`. "
              "The upper surface (z > 0) is drawn: central differences against an 11-point local "
              "fit. At the leading and trailing edges cells are tiny and the derivative shoots "
              "up; the vertical axis is clipped. Since `sort_by_centroid` turns from −π to π, on "
              "the upper surface `s` runs from the trailing edge to the leading edge."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "d1 = SAM.Weapons.surface_derivative(p1, cp1s)\n"
        "d5 = SAM.Weapons.surface_derivative(p1, cp1s, stencil_width=5, poly_order=2)\n"
        "up = p1[:, 1] > 0\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3))\n"
        "ax[0].plot(p1[up, 0], cp1s[up], 'k.', ms=1)\n"
        "ax[0].set(xlabel='x', ylabel='Cp', title='Cp, extradós'); ax[0].invert_yaxis()\n"
        "ax[1].plot(p1[up, 0], d1[up], lw=0.6, label='stencil_width=1')\n"
        "ax[1].plot(p1[up, 0], d5[up], lw=0.8, label='stencil_width=5')\n"
        "ax[1].set(xlabel='x', ylabel='dCp/ds', ylim=(-15, 15), title='dCp/ds'); ax[1].legend(fontsize=7)\n"
        "fig.tight_layout()\n"
        "print('máx |dCp/ds|:', round(np.abs(d1).max()), '(sw=1) vs', round(np.abs(d5).max()), '(sw=5)')"},
    {'t': 'md', 'x': {
        'es': "Segundo ejemplo: entrada torch y segunda derivada (`order=2`) en el caso "
              "transónico. La salida es también un tensor `float64`.",
        'en': "Second example: torch input and second derivative (`order=2`) on the transonic "
              "case. The output is a `float64` tensor too."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import torch\n"
        "p2, o2 = SAM.Weapons.sort_by_centroid(xz2)\n"
        "cp2s = cp2[o2]\n"
        "d2 = SAM.Weapons.surface_derivative(torch.from_numpy(p2), torch.from_numpy(cp2s),\n"
        "                                    order=2, stencil_width=5, poly_order=3)\n"
        "print(type(d2).__name__, d2.dtype, tuple(d2.shape))\n"
        "print('mediana de |d2Cp/ds2| en el extradós:', float(d2[p2[:, 1] > 0].abs().median()))"},

    # ── finite_diff_derivative ───────────────────────────────────────────
    {'t': 'method', 'name': 'finite_diff_derivative', 'x': {
        'es': "Derivada de orden `n` respecto a cada columna de `X`, por diferencias finitas.",
        'en': "Order-`n` derivative with respect to each column of `X`, by finite differences."}},
    {'t': 'md', 'x': {
        'es': "Trata **cada columna de `X` como una coordenada 1D independiente** y deriva `f` "
              "respecto a ella con una diferencia centrada `(f[i+1] − f[i−1]) / (x[i+1] − x[i−1])` "
              "y fórmulas laterales de tres puntos en los extremos; `order=2` aplica la primera "
              "derivada dos veces. Solo torch. Con espaciado irregular la fórmula centrada es de "
              "**primer** orden (la docstring dice segundo, cierto solo con espaciado uniforme). "
              "Prueba sintética: `sin x` en `N` puntos al azar en [0, 2π].",
        'en': "It treats **each column of `X` as an independent 1D coordinate** and "
              "differentiates `f` with a central difference `(f[i+1] − f[i−1]) / (x[i+1] − "
              "x[i−1])` and three-point one-sided formulas at the ends; `order=2` applies the "
              "first derivative twice. Torch only. With irregular spacing the central formula is "
              "**first** order (the docstring says second, true only for uniform spacing). "
              "Synthetic test: `sin x` at `N` random points in [0, 2π]."}},
    {'t': 'flow', 'in': ['X (N, D) torch', 'f (N,) torch'], 'op': 'finite_diff_derivative(X, f, order=1)',
     'out': ['df/dX_d  (N, D), una columna por coordenada']},
    {'t': 'code', 'ds': 'sint', 'x':
        "rng = np.random.default_rng(0)\n"
        "malla = {}\n"
        "for N in (40, 80, 160):\n"
        "    x = np.sort(rng.uniform(0, 2 * np.pi, N))                     # sintético\n"
        "    X, F = torch.tensor(x)[:, None], torch.tensor(np.sin(x))\n"
        "    malla[N] = (x, X, F)\n"
        "    e1 = np.abs(SAM.Weapons.finite_diff_derivative(X, F)[:, 0].numpy() - np.cos(x)).max()\n"
        "    e2 = np.abs(SAM.Weapons.finite_diff_derivative(X, F, order=2)[:, 0].numpy() + np.sin(x)).max()\n"
        "    print(f'N={N:3d}: error máx 1ª {e1:.1e} | 2ª {e2:.1e}')\n\n"
        "x = np.linspace(0, 1, 11)                                         # dos columnas: x y 2x\n"
        "print(SAM.Weapons.finite_diff_derivative(torch.tensor(np.c_[x, 2 * x]), torch.tensor(x**2))[:3])"},
    {'t': 'md', 'x': {
        'es': "La primera derivada mejora como 1/N (primer orden). La segunda, aplicando dos veces "
              "una fórmula irregular, no converge. La última salida muestra que con dos columnas "
              "`(x, 2x)` devuelve `d(x²)/dx = 2x` y `d(x²)/d(2x) = x`: una derivada por columna, "
              "no un gradiente.",
        'en': "The first derivative improves as 1/N (first order). The second one, applying an "
              "irregular formula twice, does not converge. The last output shows that with two "
              "columns `(x, 2x)` it returns `d(x²)/dx = 2x` and `d(x²)/d(2x) = x`: one derivative "
              "per column, not a gradient."}},

    # ── finite_diff_derivative_Fornberg ──────────────────────────────────
    {'t': 'method', 'name': 'finite_diff_derivative_Fornberg', 'x': {
        'es': "Diferencias finitas de alto orden con pesos de Fornberg.",
        'en': "High-order finite differences with Fornberg weights."}},
    {'t': 'md', 'x': {
        'es': "Igual que el anterior (una derivada por columna de `X`, solo torch), pero en cada "
              "punto calcula los pesos exactos de Fornberg para `2·stencil_width + 1` nodos "
              "irregulares; cerca de los extremos desplaza la plantilla hacia dentro. Con "
              "`stencil_width=2` (5 puntos) y los mismos datos sintéticos:",
        'en': "Same as the previous one (one derivative per column of `X`, torch only), but at "
              "each point it computes the exact Fornberg weights for `2·stencil_width + 1` "
              "irregular nodes; near the ends it shifts the stencil inwards. With "
              "`stencil_width=2` (5 points) and the same synthetic data:"}},
    {'t': 'flow', 'in': ['X (N, D) torch', 'f (N,) torch', 'stencil_width'],
     'op': 'finite_diff_derivative_Fornberg(X, f, order=1, stencil_width=2)',
     'out': ['df/dX_d  (N, D)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "for N, (x, X, F) in malla.items():\n"
        "    e1 = np.abs(SAM.Weapons.finite_diff_derivative_Fornberg(X, F)[:, 0].numpy() - np.cos(x)).max()\n"
        "    e2 = np.abs(SAM.Weapons.finite_diff_derivative_Fornberg(X, F, order=2)[:, 0].numpy() + np.sin(x)).max()\n"
        "    print(f'N={N:3d}: error máx 1ª {e1:.1e} | 2ª {e2:.1e}')"},
    {'t': 'md', 'x': {
        'es': "En la primera derivada el error es entre 1500 y 17 000 veces menor, y el de la "
              "segunda baja con `N`. Aplicado al `Cp` real del extradós (caso supersónico), "
              "ordenado por `x`, que es la coordenada 1D natural ahí, y comparado con "
              "`surface_derivative` (`stencil_width=5`, con el signo cambiado porque allí `s` va "
              "hacia `x` decreciente). Se amplía 0 < x < 0,05:",
        'en': "For the first derivative the error is 1500 to 17 000 times smaller, and for the "
              "second it decreases with `N`. Applied to the real upper-surface `Cp` (supersonic "
              "case), sorted by `x`, the natural 1D coordinate there, and compared with "
              "`surface_derivative` (`stencil_width=5`, sign flipped because there `s` runs "
              "towards decreasing `x`). Zoom on 0 < x < 0.05:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "m = (p1[:, 1] > 0) & (p1[:, 0] > -0.16)\n"
        "s = np.argsort(p1[m, 0])\n"
        "xu, cpu = torch.tensor(p1[m, 0][s])[:, None], torch.tensor(cp1s[m][s])\n"
        "fd = SAM.Weapons.finite_diff_derivative(xu, cpu)[:, 0]\n"
        "fb = SAM.Weapons.finite_diff_derivative_Fornberg(xu, cpu, stencil_width=3)[:, 0]\n"
        "z = (xu[:, 0] > 0) & (xu[:, 0] < 0.05)\n"
        "zs = (p1[:, 1] > 0) & (p1[:, 0] > 0) & (p1[:, 0] < 0.05)\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "ax.plot(xu[z, 0], fd[z], lw=0.6, label='finite_diff_derivative')\n"
        "ax.plot(xu[z, 0], fb[z], lw=0.6, label='Fornberg, 7 puntos')\n"
        "ax.plot(p1[zs, 0], -d5[zs], 'k', lw=1.2, label='−surface_derivative (sw=5)')\n"
        "ax.set(xlabel='x', ylabel='dCp/dx', title='extradós, caso supersónico')\n"
        "ax.legend(fontsize=7, ncol=3)\n"
        "print(len(xu), 'puntos | desviación típica en el zoom: fd', round(float(fd[z].std()), 2),\n"
        "      '| Fornberg', round(float(fb[z].std()), 2), '| sw=5', round(float(d5[zs].std()), 2))"},
    {'t': 'md', 'x': {
        'es': "El `Cp` en centros de celda tiene un ruido de punto a punto, y con pasos de ~1e-4 "
              "ninguno de los dos esquemas lo filtra: Fornberg es más preciso, no más suave. Para "
              "datos de CFD con ruido, `surface_derivative` con `stencil_width > 1`.",
        'en': "Cell-centred `Cp` has point-to-point noise, and with steps of ~1e-4 neither "
              "scheme filters it: Fornberg is more accurate, not smoother. For noisy CFD data, "
              "`surface_derivative` with `stencil_width > 1`."}},

    # ── build_element_neighbors ──────────────────────────────────────────
    {'t': 'method', 'name': 'build_element_neighbors', 'x': {
        'es': "Tabla de vecinos por cara de una malla de triángulos.",
        'en': "Face-neighbour table of a triangle mesh."}},
    {'t': 'md', 'x': {
        'es': "Para cada triángulo `e` y cada arista `f` (0: v0–v1, 1: v1–v2, 2: v2–v0) guarda el "
              "triángulo que comparte esa arista, o `-1` si la arista es de borde. Es la entrada "
              "que necesita `compute_3dgrad_greengauss`. Ejemplo sintético: un cuadrado partido "
              "en dos triángulos.",
        'en': "For each triangle `e` and each edge `f` (0: v0–v1, 1: v1–v2, 2: v2–v0) it stores "
              "the triangle sharing that edge, or `-1` if the edge is on the boundary. It is the "
              "input `compute_3dgrad_greengauss` needs. Synthetic example: a square split into "
              "two triangles."}},
    {'t': 'flow', 'in': ['connectivity (Ne, 3)'], 'op': 'build_element_neighbors(connectivity)',
     'out': ['neighbors (Ne, 3), -1 = borde']},
    {'t': 'code', 'ds': 'sint', 'x':
        "conn = torch.tensor([[0, 1, 2], [0, 2, 3]])     # sintético: cuadrado 0-1-2-3\n"
        "print(SAM.Weapons.build_element_neighbors(conn))"},
    {'t': 'md', 'x': {
        'es': "Con la superficie real del perfil: sus 8181 cuadriláteros se triangulan (16 362 "
              "triángulos). La banda extruida es cerrada alrededor del perfil, así que solo "
              "deberían quedar de borde las aristas de `y = 0` y `y = 1`: una por triángulo.",
        'en': "With the real aerofoil surface: its 8181 quadrilaterals are triangulated (16 362 "
              "triangles). The extruded strip is closed around the aerofoil, so only the edges at "
              "`y = 0` and `y = 1` should be on the boundary: one per triangle."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "m = pv.read(R + 'aoa_0.0222_mach_1.0715/output_1_surface.vtu')\n"
        "tri = m.extract_cells(np.where(m.cell_data['CADGroupID'] == 3)[0]).extract_surface().triangulate()\n"
        "conn = torch.tensor(tri.faces.reshape(-1, 4)[:, 1:])\n"
        "nb = SAM.Weapons.build_element_neighbors(conn)\n"
        "print(tuple(nb.shape), '| aristas de borde:', int((nb == -1).sum()))"},

    # ── compute_3dgrad_greengauss ────────────────────────────────────────
    {'t': 'method', 'name': 'compute_3dgrad_greengauss', 'x': {
        'es': "Gradiente de Green-Gauss de un campo en centros de triángulo.",
        'en': "Green-Gauss gradient of a field at triangle centres."}},
    {'t': 'md', 'x': {
        'es': "Para cada triángulo suma, por arista, el valor medio con el vecino por la normal de "
              "la arista y divide por el área. `tensor_out` tiene forma `(Ne, Ncasos, Nvars)` y "
              "`var_index` elige la variable. Comprobación sintética: un plano triangulado con "
              "`f = 2x + 3y` en los centros, cuyo gradiente exacto es (2, 3, 0) en todas partes. "
              "Se mira solo el interior (triángulos sin arista de borde) y tres resoluciones.",
        'en': "For each triangle it adds, over its edges, the mean value with the neighbour times "
              "the edge normal and divides by the area. `tensor_out` has shape `(Ne, Ncases, "
              "Nvars)` and `var_index` picks the variable. Synthetic check: a triangulated plane "
              "with `f = 2x + 3y` at the centres, whose exact gradient is (2, 3, 0) everywhere. "
              "Only the interior (triangles with no boundary edge) is checked, at three "
              "resolutions."}},
    {'t': 'flow', 'in': ['nodes (Nv, 3)', 'connectivity (Ne, 3)', 'neighbors (Ne, 3)',
                         'tensor_out (Ne, Nc, Nvars)'],
     'op': 'compute_3dgrad_greengauss(..., var_index=0)', 'out': ['grad (Ne, Nc, 3)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "for n in (10, 20, 40):\n"
        "    pl = pv.Plane(i_size=1, j_size=1, i_resolution=n, j_resolution=n).triangulate()  # sintético\n"
        "    nodes = torch.tensor(pl.points)\n"
        "    conn = torch.tensor(pl.faces.reshape(-1, 4)[:, 1:])\n"
        "    nb = SAM.Weapons.build_element_neighbors(conn)\n"
        "    c = pl.cell_centers().points\n"
        "    f = torch.tensor(2 * c[:, 0] + 3 * c[:, 1])[:, None, None]\n"
        "    g = SAM.Weapons.compute_3dgrad_greengauss(nodes, conn, nb, f)\n"
        "    g_in = g[(nb >= 0).all(1), 0]\n"
        "    print(f'h = 1/{n}: media del gradiente {g_in.mean(0).numpy().round(3)}  (exacto [2. 3. 0.])')"},
    {'t': 'md', 'x': {
        'es': "En el interior sale (2, 3, 0) en las tres resoluciones: para un campo lineal en una "
              "malla regular, la media de los dos centros vecinos es el valor en el punto medio de "
              "la arista, y la suma es exacta. En los triángulos de borde se usa el propio valor "
              "en la arista exterior y el resultado es solo aproximado. La normal de cada arista "
              "es la exterior y está en el plano del triángulo, así que en una superficie curva "
              "el gradiente queda tangente a ella.",
        'en': "Inside it gives (2, 3, 0) at the three resolutions: for a linear field on a regular "
              "mesh, the mean of the two neighbouring centres is the value at the edge midpoint, "
              "and the sum is exact. Boundary triangles use their own value on the outer edge and "
              "the result is only approximate. Each edge normal is the outward one and lies in "
              "the plane of the triangle, so on a curved surface the gradient stays tangent to it."}},
    {'t': 'md', 'x': {
        'es': "Con datos reales: el gradiente de `Cp` sobre la superficie triangulada del perfil "
              "(caso supersónico). El gradiente es perpendicular a la normal de cada triángulo. "
              "En el borde de ataque las celdas son diminutas y `dCp/dx` llega a miles, así que la "
              "figura recorta el eje al intervalo 1–99 %. Como la banda tiene una sola celda de "
              "ancho, todos los triángulos tocan el borde `y = 0` o `y = 1`: la componente y es "
              "la aproximada de borde. Se ve la tendencia (`dCp/dx` negativo a lo largo de la "
              "cuerda y positivo cerca del borde de salida), con bastante dispersión de una celda "
              "a otra.",
        'en': "With real data: the `Cp` gradient on the triangulated aerofoil surface (supersonic "
              "case). The gradient is perpendicular to the normal of each triangle. At the leading "
              "edge cells are tiny and `dCp/dx` reaches thousands, so the plot clips the axis to "
              "the 1–99 % range. Since the strip is one cell wide, every triangle touches the "
              "`y = 0` or `y = 1` boundary: the y component is the approximate boundary one. The "
              "trend shows (`dCp/dx` negative along the chord and positive near the trailing "
              "edge), with a fair scatter from one cell to the next."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "conn_p = torch.tensor(tri.faces.reshape(-1, 4)[:, 1:])          # el perfil de antes\n"
        "nb_p = SAM.Weapons.build_element_neighbors(conn_p)\n"
        "cp_tri = torch.tensor(np.asarray(tri.cell_data['BoundaryValues_CoefPressure']))[:, None, None]\n"
        "g = SAM.Weapons.compute_3dgrad_greengauss(torch.tensor(tri.points), conn_p, nb_p, cp_tri)[:, 0].numpy()\n"
        "n = tri.compute_normals(cell_normals=True, point_normals=False).cell_data['Normals']\n"
        "print('max |grad · n| / max |grad| =', f'{np.abs((g * n).sum(1)).max() / np.abs(g).max():.1e}')\n"
        "ct = tri.cell_centers().points\n"
        "fig, ax = plt.subplots(figsize=(7, 3))\n"
        "ax.scatter(ct[:, 0], g[:, 0], s=1, c=np.sign(ct[:, 2]), cmap='coolwarm')\n"
        "lo, hi = np.percentile(g[:, 0], [1, 99])\n"
        "ax.set(xlabel='x', ylabel='dCp/dx', ylim=(lo - 0.2 * (hi - lo), hi + 0.2 * (hi - lo)),\n"
        "       title='Green-Gauss sobre el perfil (rojo: extradós, azul: intradós)')"},

    # ── GMM ──────────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'GMM', 'x': {
        'es': "Agrupa con una mezcla de gaussianas, con estudio BIC/AIC opcional.",
        'en': "Clusters with a Gaussian mixture, with an optional BIC/AIC study."}},
    {'t': 'md', 'x': {
        'es': "Recibe un DataFrame y una lista de `features`. Si hay `groupby`, agrupa cada grupo "
              "por separado (aquí, cada caso `aoa`/`mach`). Estandariza las features, ajusta un "
              "`GaussianMixture` de `nclusters` componentes y añade la columna `clusters_GMM`. "
              "Con `BIC_study=True` antes barre `n_components_range` y guarda el mejor `n` según "
              "BIC y AIC. **Siempre escribe en `folder_to_save`** (por defecto `./GMM_study/`): "
              "el DataFrame completo y, con `save_pictures`, una figura por grupo. Como features, "
              "las del ejemplo del repositorio: `log10|dCp/ds|` y `log10|d²Cp/ds²|`.",
        'en': "It takes a DataFrame and a list of `features`. With `groupby` it clusters each "
              "group separately (here, each `aoa`/`mach` case). It standardises the features, "
              "fits a `GaussianMixture` with `nclusters` components and adds the column "
              "`clusters_GMM`. With `BIC_study=True` it first sweeps `n_components_range` and "
              "stores the best `n` by BIC and AIC. **It always writes to `folder_to_save`** "
              "(default `./GMM_study/`): the full DataFrame and, with `save_pictures`, one figure "
              "per group. As features, those of the repository example: `log10|dCp/ds|` and "
              "`log10|d²Cp/ds²|`."}},
    {'t': 'flow', 'in': ['df_data', 'features', 'groupby'],
     'op': 'GMM(df_data, features=[...], nclusters=2, BIC_study=True)',
     'out': ["df + 'clusters_GMM' (+ BIC_best_n…)", 'df_metrics (BIC/AIC por n)',
             'folder_to_save/*.csv, pictures_case/*.png']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import os, tempfile, pandas as pd\n"
        "filas = []\n"
        "for (aoa, mach), p, c in [((0.0222, 1.0715), p1, cp1s), ((1.5935, 0.7492), p2, cp2s)]:\n"
        "    d1 = SAM.Weapons.surface_derivative(p, c, stencil_width=5)\n"
        "    d2 = SAM.Weapons.surface_derivative(p, c, order=2, stencil_width=5)\n"
        "    filas.append(pd.DataFrame({'x': p[:, 0], 'z': p[:, 1], 'cp': c, 'aoa': aoa, 'mach': mach,\n"
        "                               'dcp_ds_log': np.log10(np.abs(d1) + 1e-8),\n"
        "                               'dcp2_ds_log': np.log10(np.abs(d2) + 1e-8)}))\n"
        "df = pd.concat(filas, ignore_index=True)\n\n"
        "out = tempfile.mkdtemp()\n"
        "df_gmm, df_met = SAM.Weapons.GMM(df, BIC_study=True, groupby=['aoa', 'mach'], nclusters=2,\n"
        "                                 features=['dcp_ds_log', 'dcp2_ds_log'], folder_to_save=out,\n"
        "                                 n_components_range=range(1, 5), plot_global_analysis=False,\n"
        "                                 return_metrics_table=True)\n"
        "print(df_met.round(0).to_string(index=False))\n"
        "print(df_gmm.groupby(['mach', 'clusters_GMM']).size().unstack())\n"
        "print(sorted(os.listdir(out)), os.listdir(os.path.join(out, 'pictures_case')))"},
    {'t': 'md', 'x': {
        'es': "El BIC baja hasta 4 componentes en los dos casos, pero la agrupación final usa los "
              "`nclusters=2` pedidos (el mejor `n` queda en las columnas `BIC_best_n` y "
              "`AIC_best_n`). Para ver qué ha separado, `log10|dCp/ds|` a lo largo del perfil, con "
              "el grupo 1 en rojo:",
        'en': "BIC keeps dropping up to 4 components in both cases, but the final clustering uses "
              "the requested `nclusters=2` (the best `n` is left in the columns `BIC_best_n` and "
              "`AIC_best_n`). To see what was separated, `log10|dCp/ds|` along the aerofoil, with "
              "cluster 1 in red:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)\n"
        "for a, (mach, g) in zip(ax, df_gmm.groupby('mach')):\n"
        "    for k, col in [(0, '0.7'), (1, 'r')]:\n"
        "        gk = g[g.clusters_GMM == k]\n"
        "        a.plot(gk.x, gk.dcp_ds_log, '.', ms=1.5, color=col, label=f'grupo {k}')\n"
        "    a.set(title=f'M = {mach}', xlabel='x')\n"
        "ax[0].set_ylabel('log10|dCp/ds|'); ax[0].legend(markerscale=6, fontsize=7)\n"
        "fig.tight_layout()\n"
        "print(df_gmm.groupby(['mach', 'clusters_GMM'])[['dcp_ds_log', 'dcp2_ds_log']].agg(['mean', 'std']).round(2))"},
    {'t': 'md', 'x': {
        'es': "Las medias de los dos grupos son parecidas; lo que cambia es la dispersión (≈ 3 "
              "veces mayor en el grupo 1). Con covarianza `diag`, el grupo 0 es el núcleo de "
              "valores típicos y el grupo 1 recoge los extremos: los bordes de ataque y de salida "
              "(derivadas grandes) y los puntos donde `dCp/ds` pasa por cero (log muy negativo).",
        'en': "The means of both clusters are similar; what changes is the spread (≈ 3 times "
              "larger in cluster 1). With `diag` covariance, cluster 0 is the core of typical "
              "values and cluster 1 gathers the extremes: the leading and trailing edges (large "
              "derivatives) and the points where `dCp/ds` crosses zero (very negative log)."}},
    {'t': 'md', 'x': {
        'es': "Y la figura que `GMM` guarda para cada grupo (curva BIC y nube coloreada por grupo), "
              "leída tal cual del disco:",
        'en': "And the figure `GMM` saves for each group (BIC curve and cloud coloured by "
              "cluster), read as is from disk:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "png = sorted(os.listdir(os.path.join(out, 'pictures_case')))[0]\n"
        "fig, ax = plt.subplots(figsize=(8, 3.6))\n"
        "ax.imshow(plt.imread(os.path.join(out, 'pictures_case', png))); ax.axis('off')"},
    {'t': 'md', 'x': {
        'es': "Dos detalles de esa figura: la nube de la derecha está en las features "
              "**estandarizadas** (media 0, desviación 1) aunque los ejes llevan su nombre, y el "
              "eje de componentes se rotula con decimales (1.00, 2.00…).",
        'en': "Two details of that figure: the right-hand cloud is in the **standardised** "
              "features (mean 0, std 1) although the axes carry their names, and the components "
              "axis is labelled with decimals (1.00, 2.00…)."}},
    {'t': 'note', 'x': {
        'es': "Los núcleos de interpolación (`_interpolate_idw`, `_interpolate_idw_tree`, "
              "`_interpolate_griddata`, `_interpolate_pyvista`) son privados: se usan a través de "
              "`sets.interpolate_msh2msh` y `sets.interpolate_vol2surf`.",
        'en': "The interpolation kernels (`_interpolate_idw`, `_interpolate_idw_tree`, "
              "`_interpolate_griddata`, `_interpolate_pyvista`) are private: they are used through "
              "`sets.interpolate_msh2msh` and `sets.interpolate_vol2surf`."}},
]
