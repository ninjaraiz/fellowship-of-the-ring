"""Validación de Mariño et al. (2024): turbina NTNU con disco actuador, dos campañas.

Réplica del caso de *Modelling Wind Turbines via Actuator Lines in High-Order h/p
Solvers* (§3, sin torre ni góndola) con el disco actuador de la PR #121 de horses3d-gpu.
Las dos campañas comparten `.control` y malla; solo cambia el modelo del disco:

* A (`pressure`): Δp uniforme, fijado al C_T experimental de 0,9. Corre en nibbler (GPU).
  p2 va de t = 0 a 30 con estadísticas desde 20; cada orden siguiente avanza 10 (5 de
  transitorio y 5 de estadísticas).
* B (`bladeElement`): la pala del tutorial (30 secciones, polares S826). Corre en nibbler
  con una GPU y arranca del autoguardado de A en t = 15, cuando la estela ya es
  estacionaria. (En Flexo los volcados escritos desde varios nodos sobre NFS salían con
  registros a cero.)

GANDALF guarda una campaña por raíz, así que cada modelo tiene la suya (`model_A`,
`model_B`). Las claves dentro de `#define statistics` se cambian por orden con
`'#define statistics: starting time'`.

Uso:
    python examples/horses3d/marino2024_casos.py              # C_T de A, plan y estado (no escribe)
    python examples/horses3d/marino2024_casos.py --generate   # crea las carpetas que falten
    python examples/horses3d/marino2024_casos.py --submit A   # lanza A (desde nibbler)
    python examples/horses3d/marino2024_casos.py --submit B   # lanza B (desde nibbler)

`--generate` nunca toca casos que ya existen (`overwrite=False`); `RESULTS/` y `LOG/` no se
tocan nunca. `--submit` encadena p2 → p5 con `afterok` y se salta los órdenes terminados.
"""

import argparse
import math
import os
import shutil

import pandas as pd

from FotR import FRODO, GANDALF

BASE = '/home/m.jaraiz/Documentos/COMAC/wind_turbine_marino2024'
SOURCES = os.path.join(BASE, 'sources')
MESH = ('/home/m.jaraiz/Documentos/COMAC/wind_turbine_ansa/sources/'
        'Wind_turbine_disk_fluid_cgns_g2_mesh.h5')
UTILS = '/home/m.jaraiz/Documentos/utils_H3d'
MODELS = {'A': 'pressure', 'B': 'bladeElement'}
TSR = [6.0]

STATS = '#define statistics: starting time'
RESTART_B = 'RESTART/adA_g2p2_0000215483.hsol'          # A en t = 15
P_VALUES = {
    'A': {3: {'final time': 40.0, STATS: 35.0},
          4: {'final time': 50.0, STATS: 45.0},
          5: {'final time': 60.0, STATS: 55.0}},
    'B': {2: {'restart': True, 'restart file name': f'"{RESTART_B}"',
              'final time': 27.0, STATS: 22.0},
          3: {'final time': 37.0, STATS: 32.0},
          4: {'final time': 47.0, STATS: 42.0},
          5: {'final time': 57.0, STATS: 52.0}},
}

LAUNCH = {
    'A': dict(repo='~/repos/horses3d-gpu-ad', arch='GPU', node='n001', ngpu=2,
              cpus_per_gpu=4),
    'B': dict(repo='~/repos/horses3d-gpu-ad', arch='GPU', node='n001', ngpu=1,
              cpus_per_gpu=4),
}


def root(name):
    return os.path.join(BASE, f'model_{name}')


def case_dir(name, tsr=6.0):
    return os.path.join(root(name), 'outputs', f'marino_{name}_tsr_{tsr:.1f}')


def thrust_model_A(M=0.02934, T_ref=288.889, p_ref=101325.0, gamma=1.4, R_gas=287.15):
    """Empuje y C_T del Δp de A, como los calcula el módulo: Δp·r_i·Δr_i·Δθ por anillo."""
    U = M * math.sqrt(gamma * R_gas * T_ref)
    rho = p_ref / (R_gas * T_ref)
    lines = open(os.path.join(SOURCES, 'A', 'ActuatorDef', 'Act_ActuatorDiskDef.dat')).read().splitlines()
    after = lambda title: lines[next(i for i, l in enumerate(lines) if l.startswith(title)) + 1]
    R, hub = float(after('# Radius')), float(after('# Hub radius'))
    first = next(i for i, l in enumerate(lines) if l.startswith('# Disk 1')) + 1
    rows = [list(map(float, l.split())) for l in lines[first:] if l and not l.startswith('#')]
    stations = [s for s in rows if len(s) == 3]
    r = [hub] + [s[0] for s in stations]
    area = 2 * math.pi * sum(r[i] * (r[i] - r[i - 1]) for i in range(1, len(r)))
    thrust = -stations[0][1] * area
    ct = thrust / (0.5 * rho * U ** 2 * math.pi * R ** 2)
    print(f'A: U = {U:.4f} m/s, {len(stations)} estaciones, Δp = {stations[0][1]} Pa '
          f'→ empuje {thrust:.3f} N, C_T = {ct:.4f}')


def generate(name):
    gdf = GANDALF(root_dir=root(name), ring='horses3d')
    gdf.define_cases(method='external', external_dataframe=pd.DataFrame({'tsr': TSR}))
    print(gdf.generate_folders(
        control_template=os.path.join(SOURCES, 'wind_turbine_marino.control'),
        mesh_path=MESH,
        tag=f'ad{name}',
        folder_fmt=f'marino_{name}_tsr_{{tsr:.1f}}',
        p_levels=[2, 3, 4, 5],
        control_values={'actuator disk model': f'"{MODELS[name]}"'},
        p_values=P_VALUES[name],
        extra_dirs=[os.path.join(SOURCES, name, 'ActuatorDef')],
        run_script=os.path.join(UTILS, 'run.sh'),
        fsp=False,
        overwrite=False,
    ))
    if name == 'B':                           # B arranca de A: se copia, no se mueve
        target = os.path.join(case_dir('B'), RESTART_B)
        source = os.path.join(case_dir('A'), 'RESULTS', os.path.basename(RESTART_B))
        if not os.path.exists(target):
            if not os.path.exists(source):
                raise FileNotFoundError(f'B necesita el autoguardado de A: {source}')
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copy2(source, target)
        print('reinicio de B:', target)


def submit(name, dry_run):
    gdf = GANDALF(root_dir=root(name), ring='horses3d')     # recupera la campaña del JSON
    kw = dict(LAUNCH[name])
    out = gdf.submit_cases([2, 3, 4, 5], kw.pop('repo'), **kw, dry_run=dry_run)
    cols = ['folder', 'p', 'status', 'job_id', 'depends_on', 'message']
    print(f'campaña {name}' + (' (plan)' if dry_run else ''))
    print(out[cols].to_string(index=False))


def state():
    for name in MODELS:
        if not os.path.isdir(os.path.join(root(name), 'outputs')):
            continue
        db = FRODO(root_dir=root(name), format='HORSES3D')
        print(f'\n{name}:', db.df_state[['case', 'p_available', 'p_finished', 'state']]
              .to_string(index=False))
        for p in range(2, 6):
            ct = os.path.join(case_dir(name), 'RESULTS',
                              f'ad{name}_g2p{p}_Actuator_Disk_CP_CT_disk_001.dat')
            if os.path.exists(ct):
                last = pd.read_csv(ct, sep=r'\s+').iloc[-1]
                print(f'  p{p}:', ', '.join(f'{k} = {v:.4g}' for k, v in last.items()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Casos de la validación de Mariño (2024).')
    parser.add_argument('--generate', action='store_true', help='crea las carpetas que falten')
    parser.add_argument('--submit', choices=sorted(MODELS), help='lanza esa campaña')
    args = parser.parse_args()

    thrust_model_A()
    if args.generate:
        for name in MODELS:
            generate(name)
    if args.submit:
        submit(args.submit, dry_run=False)
    else:
        for name in MODELS:
            if os.path.exists(os.path.join(root(name), 'metadata', 'cases_metadata.json')):
                submit(name, dry_run=True)
    state()
