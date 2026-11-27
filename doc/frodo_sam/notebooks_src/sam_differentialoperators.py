KEY = ('sam', 'DifferentialOperators', None)

INTRO = {
    'es': "`SAM.DifferentialOperators` deriva sobre una **nube de puntos sin conectividad**: para "
          "cada punto toma sus vecinos, ajusta un polinomio local por mínimos cuadrados móviles "
          "(MLS) y lee la derivada de los coeficientes. No hace falta malla ni que los puntos "
          "estén ordenados. Los tres métodos (`gradient`, `jacobian`, `divergence`) comparten los "
          "mismos parámetros: `stencil_width` (número de vecinos, 20 por defecto), `radius` (si "
          "se da, sustituye a `stencil_width` por una búsqueda por radio) y `poly_order` (1 o 2).",
    'en': "`SAM.DifferentialOperators` differentiates on a **point cloud with no connectivity**: "
          "for each point it takes its neighbours, fits a local polynomial by moving least "
          "squares (MLS) and reads the derivative from the coefficients. No mesh is needed and "
          "the points need not be ordered. The three methods (`gradient`, `jacobian`, "
          "`divergence`) share the same parameters: `stencil_width` (number of neighbours, 20 by "
          "default), `radius` (if given, replaces `stencil_width` by a radius search) and "
          "`poly_order` (1 or 2).",
}

DATASETS = [
    {'id': 'sint', 'x': {
        'es': "Nube **sintética** de 2000 puntos al azar en [−1, 1]² con campos analíticos, para "
              "comparar con la derivada exacta.",
        'en': "**Synthetic** cloud of 2000 random points in [−1, 1]² with analytic fields, to "
              "compare against the exact derivative."}},
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: `Cp` en el plano lateral `y = 0` (grupo CAD 2 del "
              "`output_1_surface.vtu`) alrededor del perfil, casos `aoa_0.0222_mach_1.0715` y "
              "`aoa_1.5935_mach_0.7492` (misma malla). Se toma un centro de celda por cuadrado de "
              "0,01 × 0,01 en la ventana |x| < 0,6, |z| < 0,4.",
        'en': "`data_TIFON/rans5`: `Cp` on the side plane `y = 0` (CAD group 2 of "
              "`output_1_surface.vtu`) around the aerofoil, cases `aoa_0.0222_mach_1.0715` and "
              "`aoa_1.5935_mach_0.7492` (same mesh). One cell centre per 0.01 × 0.01 square is "
              "taken in the window |x| < 0.6, |z| < 0.4."}},
]

R = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/outputs/'"

CELLS = [
    # ── gradient ─────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'gradient', 'x': {
        'es': "Gradiente de un campo escalar en una nube de puntos.",
        'en': "Gradient of a scalar field on a point cloud."}},
    {'t': 'md', 'x': {
        'es': "Para cada punto: busca sus `stencil_width` vecinos más cercanos (o todos los que "
              "estén a menos de `radius`), monta la base polinómica en las distancias relativas "
              "(1, x, y y, con `poly_order=2`, x², y², xy), pondera cada vecino con "
              "`exp(−(r/h)²)` (`h` = distancia al vecino más lejano) y resuelve el ajuste con una "
              "pseudoinversa. Los coeficientes lineales son el gradiente. `f` puede ser `(N,)` o "
              "`(N, ncasos)`; la salida es siempre `(ndim, N, ncasos)`. Prueba sintética con "
              "`f = sin(πx)·cos(πy)`:",
        'en': "For each point: it finds its `stencil_width` nearest neighbours (or all within "
              "`radius`), builds the polynomial basis on the relative distances (1, x, y and, "
              "with `poly_order=2`, x², y², xy), weights each neighbour by `exp(−(r/h)²)` (`h` = "
              "distance to the farthest neighbour) and solves the fit with a pseudo-inverse. The "
              "linear coefficients are the gradient. `f` can be `(N,)` or `(N, ncases)`; the "
              "output is always `(ndim, N, ncases)`. Synthetic test with `f = sin(πx)·cos(πy)`:"}},
    {'t': 'flow', 'in': ['X (N, ndim)', 'f (N,) o (N, ncasos)'],
     'op': 'gradient(X, f, stencil_width=20, poly_order=2)', 'out': ['grad (ndim, N, ncasos)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "import numpy as np, matplotlib.pyplot as plt\n"
        "from FotR import SAM\n"
        "DO = SAM.DifferentialOperators\n\n"
        "X = np.random.default_rng(0).uniform(-1, 1, (2000, 2))          # sintético\n"
        "x, y = X.T\n"
        "f = np.sin(np.pi * x) * np.cos(np.pi * y)\n"
        "gx, gy = np.pi * np.cos(np.pi * x) * np.cos(np.pi * y), -np.pi * np.sin(np.pi * x) * np.sin(np.pi * y)\n"
        "dentro = (np.abs(X) < 0.9).all(1)                               # lejos del borde de la nube\n\n"
        "print(DO.gradient(X, f).shape)\n"
        "for po in (1, 2):\n"
        "    for sw in (10, 20, 40):\n"
        "        g = DO.gradient(X, f, stencil_width=sw, poly_order=po)\n"
        "        e = np.hypot(g[0, :, 0] - gx, g[1, :, 0] - gy)\n"
        "        print(f'poly_order={po} stencil_width={sw:2d}: error máx {e[dentro].max():.3f} dentro, {e.max():.3f} total')\n"
        "g = DO.gradient(X, f, radius=0.15)\n"
        "print(f'radius=0.15: error máx {np.hypot(g[0, :, 0] - gx, g[1, :, 0] - gy).max():.3f} total')"},
    {'t': 'md', 'x': {
        'es': "Con `poly_order=2` el error es entre 2 y 9 veces menor que con `poly_order=1`. "
              "Más vecinos no es siempre mejor: con grado 2, 10 vecinos dan menos error que 40, "
              "porque el polinomio tiene que cubrir una zona más grande. Cerca del borde de la "
              "nube los vecinos quedan todos a un lado y el error sube (columna «total» frente a "
              "«dentro»). El mapa de la derecha es el error con los valores por defecto:",
        'en': "With `poly_order=2` the error is 2 to 9 times smaller than with "
              "`poly_order=1`. More neighbours is not always better: at degree 2, 10 neighbours "
              "give less error than 40, because the polynomial must cover a larger area. Near the "
              "edge of the cloud all neighbours lie on one side and the error grows (column "
              "'total' against 'dentro', i.e. inside). The right-hand map is the error with the default "
              "values:"}},
    {'t': 'code', 'ds': 'sint', 'x':
        "g = DO.gradient(X, f)\n"
        "fig, ax = plt.subplots(1, 2, figsize=(8, 3.4))\n"
        "s0 = ax[0].scatter(x, y, c=g[0, :, 0], s=4, cmap='RdBu_r')\n"
        "ax[0].set(title='∂f/∂x con MLS', aspect='equal'); fig.colorbar(s0, ax=ax[0])\n"
        "s1 = ax[1].scatter(x, y, c=np.hypot(g[0, :, 0] - gx, g[1, :, 0] - gy), s=4, cmap='magma_r')\n"
        "ax[1].set(title='|error del gradiente|', aspect='equal'); fig.colorbar(s1, ax=ax[1])\n"
        "fig.tight_layout()"},
    {'t': 'md', 'x': {
        'es': "Ahora un campo real: el `Cp` en el plano lateral de dos casos de rans5. Como "
              "comparten malla, los dos `Cp` se pasan juntos como `f` de forma `(N, 2)` y se "
              "deriva una sola vez.",
        'en': "Now a real field: `Cp` on the side plane of two rans5 cases. Since they share the "
              "mesh, both `Cp` are passed together as `f` with shape `(N, 2)` and differentiated "
              "once."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import pyvista as pv\n"
        f"R = {R}\n"
        "cps = []\n"
        "for caso in ('aoa_0.0222_mach_1.0715', 'aoa_1.5935_mach_0.7492'):\n"
        "    m = pv.read(R + caso + '/output_1_surface.vtu')\n"
        "    cps.append(m.cell_data['BoundaryValues_CoefPressure'])\n"
        "c = m.cell_centers().points\n"
        "ok = np.where((m.cell_data['CADGroupID'] == 2) & (c[:, 1] < 0.5)\n"
        "              & (np.abs(c[:, 0]) < 0.6) & (np.abs(c[:, 2]) < 0.4))[0]\n"
        "_, una = np.unique(np.floor(c[ok][:, [0, 2]] / 0.01), axis=0, return_index=True)  # 1 por cuadrado\n"
        "sel = ok[una]\n"
        "Xr = c[sel][:, [0, 2]]\n"
        "Fr = np.c_[cps[0][sel], cps[1][sel]]\n"
        "Gr = DO.gradient(Xr, Fr)\n"
        "print('X', Xr.shape, '| f', Fr.shape, '| grad', Gr.shape)\n\n"
        "fig, ax = plt.subplots(2, 2, figsize=(8, 4.6), sharex=True, sharey=True)\n"
        "for k, nombre in enumerate(['M = 1.07', 'M = 0.75']):\n"
        "    a = ax[0, k].scatter(Xr[:, 0], Xr[:, 1], c=Fr[:, k], s=2, cmap='RdBu_r')\n"
        "    ax[0, k].set(title=f'Cp, {nombre}', aspect='equal'); fig.colorbar(a, ax=ax[0, k])\n"
        "    b = ax[1, k].scatter(Xr[:, 0], Xr[:, 1], s=2, cmap='magma',\n"
        "                         c=np.log10(np.hypot(Gr[0, :, k], Gr[1, :, k]) + 1e-3))\n"
        "    ax[1, k].set(title='log10 |∇Cp|', aspect='equal'); fig.colorbar(b, ax=ax[1, k])\n"
        "fig.tight_layout()"},
    {'t': 'md', 'x': {
        'es': "En el caso supersónico `|∇Cp|` dibuja la onda de choque desprendida delante del "
              "perfil (x ≈ −0,38) y las ondas oblicuas que salen del borde de salida; en el "
              "transónico el gradiente se concentra en el propio perfil.",
        'en': "In the supersonic case `|∇Cp|` draws the detached shock wave ahead of the "
              "aerofoil (x ≈ −0.38) and the oblique waves leaving the trailing edge; in the "
              "transonic case the gradient concentrates on the aerofoil itself."}},

    # ── jacobian ─────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'jacobian', 'x': {
        'es': "Jacobiana de un campo vectorial.",
        'en': "Jacobian of a vector field."}},
    {'t': 'md', 'x': {
        'es': "Llama a `gradient` una vez por componente de `U`, que tiene forma "
              "`(ncomp, N, ncasos)`. La salida `J[i, j]` es `∂U_i/∂x_j`, con forma "
              "`(ncomp, ndim, N, ncasos)`. Cada llamada vuelve a buscar vecinos y a montar los "
              "operadores. Un campo cuadrático, `U = (x·y, x² + y)`, se reproduce exacto con "
              "`poly_order=2`:",
        'en': "It calls `gradient` once per component of `U`, which has shape "
              "`(ncomp, N, ncases)`. The output `J[i, j]` is `∂U_i/∂x_j`, with shape "
              "`(ncomp, ndim, N, ncases)`. Each call searches neighbours and builds the operators "
              "again. A quadratic field, `U = (x·y, x² + y)`, is reproduced exactly with "
              "`poly_order=2`:"}},
    {'t': 'flow', 'in': ['X (N, ndim)', 'U (ncomp, N, ncasos)'], 'op': 'jacobian(X, U)',
     'out': ['J (ncomp, ndim, N, ncasos)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "U = np.stack([x * y, x**2 + y])[:, :, None]                    # sintético, (2, N, 1)\n"
        "J = DO.jacobian(X, U)\n"
        "exacto = {(0, 0): y, (0, 1): x, (1, 0): 2 * x, (1, 1): np.ones_like(x)}\n"
        "print('J', J.shape)\n"
        "for (i, j), v in exacto.items():\n"
        "    print(f'∂U{i}/∂x{j}: error máx {np.abs(J[i, j, :, 0] - v).max():.1e}')"},
    {'t': 'md', 'x': {
        'es': "A diferencia de `gradient`, `jacobian` lee `X.shape` sin convertir antes `X` a "
              "array, así que una lista de coordenadas falla:",
        'en': "Unlike `gradient`, `jacobian` reads `X.shape` without first converting `X` to an "
              "array, so a list of coordinates fails:"}},
    {'t': 'code', 'ds': 'sint', 'x':
        "try:\n"
        "    DO.jacobian(X.tolist(), U)\n"
        "except AttributeError as err:\n"
        "    print('AttributeError:', err)\n"
        "print('gradient con lista:', DO.gradient(X.tolist(), f).shape)"},

    # ── divergence ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'divergence', 'x': {
        'es': "Divergencia de un campo vectorial.",
        'en': "Divergence of a vector field."}},
    {'t': 'md', 'x': {
        'es': "Calcula la jacobiana y suma su diagonal. `U` debe tener tantas componentes como "
              "dimensiones tiene `X`; si no, `ValueError`. Salida `(N, ncasos)`. Con el mismo "
              "campo sintético, `∇·U = y + 1`:",
        'en': "It computes the Jacobian and adds its diagonal. `U` must have as many components "
              "as `X` has dimensions; otherwise `ValueError`. Output `(N, ncases)`. With the same "
              "synthetic field, `∇·U = y + 1`:"}},
    {'t': 'flow', 'in': ['X (N, ndim)', 'U (ndim, N, ncasos)'], 'op': 'divergence(X, U)',
     'out': ['div (N, ncasos)']},
    {'t': 'code', 'ds': 'sint', 'x':
        "div = DO.divergence(X, U)\n"
        "print('div', div.shape, f'| error máx {np.abs(div[:, 0] - (y + 1)).max():.1e}')\n"
        "try:\n"
        "    DO.divergence(X, np.stack([x, y, x])[:, :, None])\n"
        "except ValueError as err:\n"
        "    print('ValueError:', err)"},
    {'t': 'md', 'x': {
        'es': "Con el campo real: la divergencia del gradiente de `Cp` es su laplaciano. Se pasa "
              "`Gr` (forma `(2, N, 2)`) directamente como `U`.",
        'en': "With the real field: the divergence of the `Cp` gradient is its Laplacian. `Gr` "
              "(shape `(2, N, 2)`) is passed directly as `U`."}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "lap = DO.divergence(Xr, Gr)\n"
        "print('laplaciano', lap.shape, '| percentiles 5/50/95 (M = 1.07):',\n"
        "      np.percentile(lap[:, 0], [5, 50, 95]).round(1))\n"
        "fig, ax = plt.subplots(figsize=(7, 3.4))\n"
        "lim = np.percentile(np.abs(lap[:, 0]), 95)\n"
        "s = ax.scatter(Xr[:, 0], Xr[:, 1], c=lap[:, 0], s=2, cmap='RdBu_r', vmin=-lim, vmax=lim)\n"
        "ax.set(title='∇²Cp = divergence(gradient(Cp)), M = 1.07', aspect='equal', xlabel='x', ylabel='z')\n"
        "fig.colorbar(s, ax=ax)"},
    {'t': 'md', 'x': {
        'es': "Cada onda de choque aparece como una pareja de bandas de signo opuesto: el "
              "laplaciano cambia de signo al cruzar el salto de `Cp`. Es una segunda derivada "
              "por MLS encadenada sobre la primera, así que en las zonas suaves es ruidosa.",
        'en': "Each shock wave shows up as a pair of bands of opposite sign: the Laplacian "
              "changes sign across the `Cp` jump. It is an MLS second derivative chained on the "
              "first one, so it is noisy in smooth regions."}},
    {'t': 'note', 'x': {
        'es': "Solo hay `poly_order` 1 y 2; cualquier otro valor da `ValueError` en "
              "`_polynomial_basis`. El coste lo domina el bucle en Python sobre los puntos (≈ 0,1 "
              "ms por punto): para nubes de cientos de miles de puntos conviene submuestrear.",
        'en': "Only `poly_order` 1 and 2 exist; any other value gives `ValueError` in "
              "`_polynomial_basis`. The cost is dominated by the Python loop over points (≈ 0.1 "
              "ms per point): for clouds of hundreds of thousands of points, subsample."}},
]
