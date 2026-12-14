"""Walkthrough of the TIFON rans5 database (page #recorrido), Figures 1-4 of its paper.

The code of every cell is a dedented triple-quoted string; @DATA stands for the
data folder, shown as DATASETS in the documentation.
"""
import textwrap

KEY = ('casos', 'rans5', None)
DATA = '/home/m.jaraiz/Documentos/DATASETS/data_TIFON'

INTRO = {}   # recorrido.md already presents the walkthrough


def code(ds, x):
    return {'t': 'code', 'ds': ds, 'x': textwrap.dedent(x).strip('\n').replace('@DATA', DATA)}


DATASETS = [
    {'id': 'malla', 'x': {
        'es': "`data_TIFON/GCI/meshes/mesh_f22_v8_f0.75.msh`: la malla gmsh v2.2 de la base, 2D "
              "extruida una capa en y.",
        'en': "`data_TIFON/GCI/meshes/mesh_f22_v8_f0.75.msh`: the gmsh v2.2 mesh of the database, "
              "2D extruded one layer in y."}},
    {'id': 'rans5', 'x': {
        'es': "`data_TIFON/rans5`: 280 soluciones RANS estacionarias de CODA en (`aoa`, `mach`), dos "
              "stages; `propuestas_INTA/candidates_top100_stage0.csv`, los 100 candidatos elegidos.",
        'en': "`data_TIFON/rans5`: 280 steady CODA RANS solutions in (`aoa`, `mach`), two stages; "
              "`propuestas_INTA/candidates_top100_stage0.csv`, the 100 selected candidates."}},
    {'id': 'superficie', 'x': {
        'es': "`data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5`: la pared del perfil en formato "
              "pyLOM, 8181 puntos × 280 casos.",
        'en': "`data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5`: the airfoil wall in pyLOM "
              "format, 8181 points × 280 cases."}},
]

CELLS = [
    # ── 1. Malla ──────────────────────────────────────────────────────────
    {'t': 'h', 'x': {'es': "1. Malla: LEGOLAS", 'en': "1. Mesh: LEGOLAS"}},
    {'t': 'md', 'x': {
        'es': "`read_msh22` lee el `.msh` sin meshio: puntos, bloques de elementos `(tipo, "
              "conectividad, grupo físico, …)` y los nombres de los grupos. La malla es 2D extruida "
              "una capa, así que el plano y = 0 son los triángulos y cuadriláteros de "
              "`SymmetryPlane` con todos sus nodos en y = 0; la pared y el campo lejano son los "
              "cuadriláteros de la extrusión.",
        'en': "`read_msh22` reads the `.msh` without meshio: points, element blocks `(type, "
              "connectivity, physical group, …)` and the group names. The mesh is 2D extruded one "
              "layer, so the plane y = 0 is the triangles and quads of `SymmetryPlane` with all "
              "their nodes at y = 0; the wall and the far field are the quads of the extrusion."}},
    {'t': 'flow', 'in': ['mesh_f22_v8_f0.75.msh'], 'op': 'read_msh22(path)',
     'out': ["msh['points']", "msh['elements']", "msh['names']"]},
    code('malla', """
        import numpy as np
        from FotR.characters.legolas.io.gmsh import read_msh22

        msh = read_msh22('@DATA/GCI/meshes/mesh_f22_v8_f0.75.msh')
        X = msh['points']
        P = X[:, [0, 2]]                                  # plano (x, z)
        grupo = {nombre: tag for (dim, tag), nombre in msh['names'].items() if dim == 2}
        print(grupo)

        TRI, QUAD = 2, 3                                  # tipos de elemento de gmsh
        def celdas(tipo, nombre):
            return np.concatenate([conn[phys == grupo[nombre]]
                                   for t, conn, phys, _ in msh['elements'] if t == tipo])

        plano = np.isclose(X[:, 1], 0.0)
        tri, quad = celdas(TRI, 'SymmetryPlane'), celdas(QUAD, 'SymmetryPlane')
        tri, quad = tri[plano[tri].all(1)], quad[plano[quad].all(1)]
        pared, lejano = celdas(QUAD, 'Airfoil'), celdas(QUAD, 'FarField')
        print(f'plano y=0: {len(tri)} triángulos, {len(quad)} cuadriláteros | '
              f'pared {len(pared)} | campo lejano {len(lejano)}')
        """),
    {'t': 'md', 'x': {
        'es': "El contorno del perfil sale de recorrer las aristas de la pared que caen en y = 0. "
              "Con él, el espesor máximo y, con los nodos del campo lejano, el tamaño del dominio "
              "en cuerdas (c = 0,3425 m):",
        'en': "The airfoil contour comes from walking the wall edges that lie at y = 0. With it, "
              "the maximum thickness and, with the far-field nodes, the domain size in chords "
              "(c = 0.3425 m):"}},
    code('malla', """
        CUERDA = 0.3425
        vecinos = {}
        for q in pared:
            a, b = sorted(n for n in q if plano[n])
            vecinos.setdefault(a, []).append(b)
            vecinos.setdefault(b, []).append(a)
        lazo = [min(vecinos, key=lambda n: P[n, 0])]
        previo, actual = None, lazo[0]
        while True:
            sig = next(n for n in vecinos[actual] if n != previo)
            if sig == lazo[0]:
                break
            lazo.append(sig)
            previo, actual = actual, sig
        W = P[lazo]
        xba, xbs = W[:, 0].min(), W[:, 0].max()          # bordes de ataque y de salida

        xs = np.linspace(xba, xbs, 2001)
        ext, inf = W[W[:, 1] >= 0], W[W[:, 1] < 0]
        esp = (np.interp(xs, *ext[np.argsort(ext[:, 0])].T)
               - np.interp(xs, *inf[np.argsort(inf[:, 0])].T))
        tc = esp.max() / CUERDA
        print(f'contorno: {len(W)} nodos | t/c = {tc:.4f} en x = {xs[esp.argmax()]:.4f} m')

        F = np.unique(P[lejano].reshape(-1, 2), axis=0)
        cx = 0.5 * (F[:, 0].max() + F[:, 0].min())
        R = np.linalg.norm(F - [cx, 0.0], axis=1)
        arriba, abajo = (xba - cx + R.mean()) / CUERDA, (cx + R.mean() - xbs) / CUERDA
        print(f'campo lejano: R = {R.mean():.4f} m ({R.min():.4f}–{R.max():.4f}) | '
              f'aguas arriba {arriba:.2f} c, aguas abajo {abajo:.2f} c')
        """),
    code('malla', """
        import matplotlib.pyplot as plt
        from matplotlib.collections import PolyCollection

        def ventana(x_ref, x0, x1, h=1.4e-3):
            \"\"\"Celdas del plano y = 0 que tocan la ventana, en mm desde x_ref.\"\"\"
            polis = []
            for c in (tri, quad):
                pts = P[c]
                x, z = pts[..., 0], pts[..., 1]
                dentro = ((x > x0) & (x < x1) & (np.abs(z) < h)).any(1)
                polis += [(p - [x_ref, 0.0]) * 1e3 for p in pts[dentro]]
            return polis

        fig = plt.figure(figsize=(9, 5.4))
        a0 = fig.add_subplot(2, 1, 1)
        a0.fill((W[:, 0] - xba) / CUERDA, W[:, 1] / CUERDA, fc='C0', alpha=.3, ec='C0', lw=1)
        a0.set(aspect='equal', xlabel='x/c', ylabel='z/c', title=f'perfil, t/c = {tc:.3f}')
        BORDES = (('borde de ataque', xba, xba - 1.2e-3, xba + 3.2e-3),
                  ('borde de salida', xbs, xbs - 3.2e-3, xbs + 1.2e-3))
        for k, (nombre, xr, x0, x1) in enumerate(BORDES):
            a = fig.add_subplot(2, 2, 3 + k)
            a.add_collection(PolyCollection(ventana(xr, x0, x1), facecolors='none',
                                            edgecolors='C0', linewidths=.3))
            a.fill((W[:, 0] - xr) * 1e3, W[:, 1] * 1e3, fc='0.82', zorder=3)
            a.set(xlim=((x0 - xr) * 1e3, (x1 - xr) * 1e3), ylim=(-1.4, 1.4), aspect='equal',
                  xlabel='x − x_borde (mm)', ylabel='z (mm)', title=nombre)
        fig.tight_layout()
        """),

    # ── 2. Muestreo ───────────────────────────────────────────────────────
    {'t': 'h', 'x': {'es': "2. Muestreo: GANDALF", 'en': "2. Sampling: GANDALF"}},
    {'t': 'md', 'x': {
        'es': "Los casos de rans5 son tres conjuntos: dos tandas Halton que definió GANDALF y los "
              "100 candidatos elegidos después. `define_cases(method='Halton', seed=42)` es "
              "determinista, así que basta con volver a pedir las dos tandas (en una carpeta "
              "temporal) para saber de cuál viene cada caso:",
        'en': "The cases of rans5 are three sets: two Halton batches defined by GANDALF and the "
              "100 candidates selected afterwards. `define_cases(method='Halton', seed=42)` is "
              "deterministic, so asking for both batches again (in a temporary folder) is enough to "
              "know where every case comes from:"}},
    {'t': 'flow', 'in': ["bounds = {'AoA': (0, 5), 'Mach': (0.3, 1.5)}", 'n_samples = 100 · seed = 42'],
     'op': "define_cases(method='Halton')", 'out': ["g.df_cases[['AoA', 'Mach']]"]},
    code('rans5', """
        import tempfile
        import pandas as pd
        from FotR import GANDALF

        R5 = '@DATA/rans5'
        casos = pd.read_csv(f'{R5}/metadata/df_cases.csv')
        AM = casos[['aoa', 'mach']].values

        def halton(limites, n):
            with tempfile.TemporaryDirectory() as tmp:
                g = GANDALF(tmp, eq_type='rans', num_stages=2, version='flowsimulator2024')
                g.define_cases(method='Halton', bounds=limites, n_samples=n,
                               peak_ranges=None, seed=42)
                return g.df_cases[['AoA', 'Mach']].values

        def esta_en(A):
            return np.min(np.abs(AM[:, None, :] - A[None]).max(-1), axis=1) < 1e-6

        conjunto = np.full(len(casos), -1)
        conjunto[esta_en(halton({'AoA': (0.0, 5.0), 'Mach': (0.3, 1.5)}, 100))] = 0
        conjunto[esta_en(halton({'AoA': (0.0, 5.0), 'Mach': (0.8, 1.1)}, 80))] = 1
        cand = pd.read_csv('@DATA/propuestas_INTA/candidates_top100_stage0.csv')
        conjunto[esta_en(cand[['aoa', 'mach']].values)] = 2
        print('casos por conjunto:', np.bincount(conjunto[conjunto >= 0]).tolist(),
              '| sin conjunto:', int((conjunto < 0).sum()))
        print(f"Re/M = {(casos['re'] / casos['mach']).mean():.4e}  (altitud fija)")
        """),
    code('rans5', """
        NOMBRES = ('Halton, M 0.3–1.5', 'Halton, M 0.8–1.1', 'candidatos')
        MARCAS = ('o', '^', 's')
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.2),
                                     gridspec_kw={'width_ratios': [3, 2]})
        for k in range(3):
            m = conjunto == k
            a1.plot(casos['mach'][m], casos['aoa'][m], MARCAS[k], ms=5, color=f'C{k}',
                    mfc='none' if k == 0 else None, label=f'{NOMBRES[k]} ({m.sum()})')
        a1.axvspan(0.8, 1.1, color='0.92', zorder=0)
        a1.set(xlabel='M', ylabel='α (°)', title='rans5 en el plano (M, α)')
        fig.legend(*a1.get_legend_handles_labels(), loc='lower center', ncols=3,
                   fontsize=8, frameon=False)
        bins = np.arange(0.3, 1.5001, 0.1)
        a2.hist([casos['mach'][conjunto == k] for k in range(3)], bins=bins, stacked=True,
                color=['C0', 'C1', 'C2'], edgecolor='white')
        for barras, trama in zip(a2.containers, (None, '///', '...')):  # trama y color
            for b in barras:
                b.set_hatch(trama)
        a2.set(xlabel='M', ylabel='casos', title='marginal en M')
        fig.tight_layout(rect=(0, 0.07, 1, 1))
        """),
    {'t': 'md', 'x': {
        'es': "La segunda tanda densifica la banda transónica (gris), donde el Cp cambia más con M; "
              "los candidatos caen sobre todo en subsónico y con α alto.",
        'en': "The second batch densifies the transonic band (grey), where Cp changes most with M; "
              "the candidates fall mostly in the subsonic range and at high α."}},

    # ── 3. Convergencia ───────────────────────────────────────────────────
    {'t': 'h', 'x': {'es': "3. Convergencia: FRODO (CODA)", 'en': "3. Convergence: FRODO (CODA)"}},
    {'t': 'md', 'x': {
        'es': "Para la base entera, la reducción de residuo de cada caso respecto a corriente libre: "
              "el residuo final del stage 1 entre el primero del stage 0, el mayor de momento y "
              "energía. No es la columna `_norm` de la librería, que divide por el `r0` de cada "
              "stage; la diferencia, de 2600 a 10 000 veces en los casos lanzados de un tirón, está "
              "en [Dos normalizaciones del residuo](#frodo/coda/residuals:dos-normalizaciones-del-residuo).",
        'en': "For the whole database, the residual reduction of every case from free stream: the "
              "final residual of stage 1 over the first of stage 0, the larger of momentum and "
              "energy. It is not the library's `_norm` column, which divides by the `r0` of each "
              "stage; the difference, 2600 to 10,000 times in the cases run in one go, is in "
              "[Two residual normalisations](#frodo/coda/residuals:two-residual-normalisations)."}},
    code('rans5', """
        from FotR import FRODO

        rans5 = FRODO(root_dir=R5, format='CODA')
        RES = ['MomentumResidual', 'EnergyStagnationDensityResidual']
        red, iters = [], []
        for folder in rans5.sim_metadata:
            df = rans5.residuals.get_df_residuals_from_case(case_name=folder, stage=[0, 1])
            s0, s1 = df[df['stage'] == 0], df[df['stage'] == 1]
            red.append(max(s1[c].iloc[-1] / s0[c].iloc[0] for c in RES))
            iters.append(len(s1) - 1)
        red, iters = np.array(red), np.array(iters)
        print(f'{len(red)} casos | reducción: mediana {np.median(red):.1e}, '
              f'p90 {np.quantile(red, .9):.1e}, máx. {red.max():.1e} | '
              f'≤ 1e-5: {(red <= 1e-5).sum()}')
        print(f'iteraciones del stage 1: media {iters.mean():.0f}, '
              f'{iters.min()}–{iters.max()}')
        """),
    {'t': 'md', 'x': {
        'es': "Un caso transónico, el del Cp del paso 4 (se relanzó, así que el `r0` de su stage 1 es "
              "el de corriente libre). Los criterios de parada no se escriben a mano: `CodaLog` los "
              "lee del log de Slurm, junto con la iteración en que CODA anunció `Cauchy convergence "
              "achieved`. Cauchy es `max |x_i − x_k|` sobre el valor actual y las `samples` muestras "
              "anteriores, por debajo de la tolerancia de cada coeficiente; calculado sobre el "
              "monitor de integrales tiene que dar la misma iteración:",
        'en': "One transonic case, the one of the Cp of step 4 (it was relaunched, so the `r0` of its "
              "stage 1 is the free-stream one). The stop criteria are not typed in by hand: "
              "`CodaLog` reads them from the Slurm log, together with the iteration at which CODA "
              "announced `Cauchy convergence achieved`. Cauchy is `max |x_i − x_k|` over the "
              "current value and the `samples` values before it, below the tolerance of each "
              "coefficient; computed on the integrals monitor it has to give the same iteration:"}},
    {'t': 'flow', 'in': ['<job>-<id>-out.txt', 'output_1__monitors_wall_boundary_integrals.dat'],
     'op': 'CodaLog.criteria · CodaLog.events',
     'out': ['umbrales de parada', 'iteración de Cauchy (CODA y recalculada)']},
    code('rans5', """
        from FotR.characters.sam import SAM
        from FotR.solver_tools.coda_log import CodaLog, find_logs

        CASO = 'aoa_3.3034_mach_0.8603'
        ruta = rans5.sim_metadata[CASO]['path']
        log = CodaLog(find_logs(ruta)[-1])
        log.update()
        crit = log.criteria[1]
        print('residuo:', crit['residual']['variables'], '≤', crit['residual']['threshold'])
        cau = crit['cauchy']
        print('Cauchy:', dict(zip(cau['variables'], cau['thresholds'])),
              '| samples', cau['samples'])

        df = rans5.residuals.get_df_residuals_from_case(case_name=CASO, stage=[0, 1])
        s0, s1 = df[df['stage'] == 0], df[df['stage'] == 1]
        r = np.max([s1[c].values / s0[c].iloc[0] for c in RES], axis=0)
        it_res = int(np.argmax(r <= crit['residual']['threshold']))

        monitor = f'{ruta}/output_1__monitors_wall_boundary_integrals.dat'
        integ = SAM.Backpack.get_df_from_csv([monitor])
        dentro = np.ones(len(integ), bool)
        for c, tol in zip(cau['variables'], cau['thresholds']):
            ventana = pd.Series(integ[c].values).rolling(cau['samples'] + 1)
            dentro &= ventana.apply(lambda w: np.abs(w - w[-1]).max(), raw=True).values <= tol
        it_cau = int(np.argmax(dentro))
        print(f'residuo ≤ umbral en la iteración {it_res}; Cauchy recalculado en {it_cau}; '
              f"CODA: {log.events[1]['cauchy']['first_iteration']}; última {len(s1) - 1}")
        """),
    code('rans5', """
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
        a1.hist(np.log10(red), bins=np.arange(-10, -4.75, 0.25), edgecolor='white')
        a1.axvline(-5, color='0.3', ls='--', lw=1)
        a1.set(xlabel='log10 reducción respecto a corriente libre', ylabel='casos',
               title=f'rans5: {len(red)} casos')
        it = s1['Iteration'].values
        for c, ls, txt in zip(RES, ('-', '--'), ('momento', 'energía')):
            a2.semilogy(it, s1[c].values / s0[c].iloc[0], ls, color='C0', lw=1,
                        label=f'residuo de {txt}')
        for c, col, ls in zip(cau['variables'], ('C1', 'C2', 'C3'), ('-', '-.', ':')):
            x = integ[c].values
            a2.semilogy(it[:-1], np.abs(x - x[-1])[:-1], ls, color=col, lw=1,
                        label=f'|{c} − final|')
        for i, txt in ((it_res, 'residuo'), (it_cau, 'Cauchy')):
            a2.axvline(i, color='0.3', ls=':', lw=1)
            a2.text(i, 2e-10, f' {txt}', fontsize=8, rotation=90, va='bottom')
        a2.set(xlabel='iteración del stage 1', title=CASO, ylim=(1e-10, 10))
        a2.legend(fontsize=7, loc='upper right')
        fig.tight_layout()
        """),
    {'t': 'md', 'x': {
        'es': "Los 280 casos bajan de 1e-5 respecto a corriente libre. En el caso transónico el "
              "residuo cruza el umbral mucho antes de que se estabilicen los coeficientes: lo que "
              "para el cálculo es Cauchy, en la misma iteración que dice CODA.",
        'en': "All 280 cases drop below 1e-5 from free stream. In the transonic case the residual "
              "crosses the threshold well before the coefficients settle: what stops the run is "
              "Cauchy, at the same iteration CODA reports."}},

    # ── 4. Cp ─────────────────────────────────────────────────────────────
    {'t': 'h', 'x': {'es': "4. Cp en la pared: FRODO (PYLOM)", 'en': "4. Wall Cp: FRODO (PYLOM)"}},
    {'t': 'md', 'x': {
        'es': "El fichero de superficie que se publica con la base, leído con el reader de PYLOM. "
              "Aquí los puntos vienen ordenados por x; extradós e intradós se separan por el lado "
              "de la cuerda en que cae cada punto. Para cada régimen, el caso más cercano a (M, α) "
              "y el Cp crítico (M local = 1, isentrópico):",
        'en': "The surface file published with the database, read with the PYLOM reader. Here the "
              "points come sorted by x; upper and lower surfaces are told apart by the side of the "
              "chord each point lies on. For every regime, the case closest to (M, α) and the "
              "critical Cp (local M = 1, isentropic):"}},
    code('superficie', """
        from FotR.characters.readers.pylom import PYLOMReader

        sup = PYLOMReader(root_dir=f'{R5}/pylom_format', file='CADGroup_3_stage_1.h5')
        sup.parse_simulation_dirs()
        sup.extract_inputs(keys_inputs={'ptos': 'xyz', 'aoa': 'aoa', 'mach': 'mach'})
        sup.extract_outputs({'cp': 'BoundaryValues_CoefPressure'})
        xyz, cp = sup.data_dict['inputs']['ptos'], sup.data_dict['outputs']['cp']
        aoa, mach = (sup.data_dict['inputs'][k].ravel() for k in ('aoa', 'mach'))
        x, z = xyz[:, 0], xyz[:, 2]
        xc = (x - x.min()) / CUERDA
        iba, ibs = x.argmin(), x.argmax()
        extrados = z >= np.interp(x, [x[iba], x[ibs]], [z[iba], z[ibs]])

        GAMMA = 1.4
        def cp_critico(m):
            \"\"\"Cp con M local = 1 (isentrópico).\"\"\"
            base = (2 + (GAMMA - 1) * m**2) / (GAMMA + 1)
            return 2 / (GAMMA * m**2) * (base ** (GAMMA / (GAMMA - 1)) - 1)

        REGIMEN = {'subsónico': (0.54, 3.3), 'transónico': (0.86, 3.3),
                   'supersónico': (1.39, 0.02)}               # (M, α)
        elegido = {}
        lejos = xc > 1e-3                                     # fuera del pico del borde
        for nombre, (m0, a0) in REGIMEN.items():
            k = int(np.argmin(np.abs(mach - m0) + np.abs(aoa - a0)))
            elegido[nombre] = k
            print(f'{nombre:12s} M = {mach[k]:.4f}, α = {aoa[k]:.4f}° | '
                  f'Cp* = {cp_critico(mach[k]):+.3f} | '
                  f'Cp mín. extradós {cp[extrados & lejos, k].min():+.3f}')
        """),
    code('superficie', """
        fig, ejes = plt.subplots(1, 3, figsize=(10, 3.4), sharey=True)
        for a, (nombre, k) in zip(ejes, elegido.items()):
            for m, ls, txt in ((extrados, '-', 'extradós'), (~extrados, '--', 'intradós')):
                o = np.argsort(xc[m])
                a.plot(xc[m][o], cp[m, k][o], ls, color='C0', lw=1.2, label=txt)
            a.axhline(cp_critico(mach[k]), color='C1', ls=':', lw=1.2, label='Cp*')
            a.set(xlabel='x/c', title=f'{nombre}: M {mach[k]:.2f}, α {aoa[k]:.2f}°')
        ejes[0].set_ylabel('Cp')
        ejes[0].invert_yaxis()
        ejes[0].legend(fontsize=8)
        fig.tight_layout()
        """),
    {'t': 'md', 'x': {
        'es': "En subsónico, fuera del pico del borde de ataque, el Cp no llega a Cp*: no hay flujo "
              "supersónico local. En transónico el extradós queda por debajo de Cp* (flujo local "
              "supersónico) desde el borde de ataque hasta x/c ≈ 0,7 y se recomprime entre 0,55 y "
              "0,75: una bolsa supersónica. En supersónico Cp* es positivo y, salvo en el borde de "
              "ataque, todo el perfil está por encima de M = 1; con α ≈ 0 extradós e intradós se "
              "superponen.",
        'en': "In the subsonic case, away from the leading-edge peak, Cp does not reach Cp*: there "
              "is no local supersonic flow. In the transonic case the upper surface stays below Cp* "
              "(locally supersonic flow) from the leading edge to x/c ≈ 0.7 and recompresses "
              "between 0.55 and 0.75: a supersonic pocket. In the supersonic case Cp* is positive "
              "and, except at the leading edge, the whole airfoil is above M = 1; with α ≈ 0 the "
              "upper and lower surfaces overlap."}},
]
