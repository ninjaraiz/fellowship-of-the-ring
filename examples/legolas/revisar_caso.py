"""Revisión de la malla de un caso HORSES3D antes de lanzarlo, con LEGOLAS.

Lee la malla que nombra el propio .control (como el solver) y comprueba:

1. censo: zonas, caras y área;
2. que cada zona con caras tenga su #define boundary (y, si se da, su BoundaryName en
   el parameter.ini de PyHOPE), nodos duplicados y grietas;
3. calidad de las celdas y las peores, con el número que imprime HORSES3D;
4. si hay disco actuador (ActuatorDef/*Disk*.dat), qué estaciones no encontraría el solver
   con ese número de procesos.

Uso:
    python examples/legolas/revisar_caso.py <caso>/file_control_p2.control
    python examples/legolas/revisar_caso.py <control> --ini parameter.ini --nranks 4 --worst 10

Sale con código 1 si hay errores (BC que faltan, estaciones perdidas, celdas invertidas).
"""

import argparse
import glob
import os
import sys

from FotR import LEGOLAS

parser = argparse.ArgumentParser(description='Revisa la malla de un caso HORSES3D.')
parser.add_argument('control', nargs='?',
                    default='/home/m.jaraiz/Documentos/COMAC/wind_turbine_marino2024/model_A/'
                            'outputs/marino_A_tsr_6.0/file_control_p2.control')
parser.add_argument('--ini', default=None, help='parameter.ini de PyHOPE (opcional)')
parser.add_argument('--nranks', type=int, default=1, help='procesos MPI del lanzamiento')
parser.add_argument('--worst', type=int, default=5, help='peores celdas que listar')
args = parser.parse_args()

case = os.path.dirname(os.path.abspath(args.control))
lg = LEGOLAS.from_control(args.control, solution='')       # solo la malla
errors = 0

print('=' * 72, '\n1. Censo\n')
print(lg.census)

print('=' * 72, '\n2. Fronteras, duplicados y grietas\n')
check = lg.census.check(control=args.control, ini=args.ini)
print(lg.census.bcs_report(check['bcs'], issues=False), '\n')
for i in check['issues'] or [{'level': 'ok', 'check': '-', 'message': 'nada que señalar'}]:
    print(f"{i['level']:<8}[{i['check']}] {i['message']}")
errors += sum(i['level'] == 'error' for i in check['issues'])

print('=' * 72, '\n3. Calidad\n')
print(lg.quality)
print(f"\n{args.worst} peores por jacobiano escalado (celda HORSES3D, valor, centroide):")
for w in lg.quality.worst('scaled_jacobian', args.worst):
    print(f"  {w['file_cell'] + 1:>8}  {w['value']:8.3f}  {[round(c, 3) for c in w['centroid']]}")
    errors += w['value'] <= 0

dats = sorted(glob.glob(os.path.join(case, 'ActuatorDef', '*Disk*.dat')))
if dats:
    print('=' * 72, f'\n4. Disco actuador con {args.nranks} procesos\n')
for dat in dats:
    r = lg.locate.horses3d_ad(dat, nranks=args.nranks)
    print(f"{os.path.basename(dat)}: {len(r['found'])} estaciones, "
          f"{int((~r['found']).sum())} no encontradas, {len(r['lost'])} perdidas dentro "
          f"del fluido, |xi| máx {r['max_xi'].max():.4f}")
    errors += len(r['lost'])

print('=' * 72)
print('sin errores' if not errors else f'{errors} errores: revisar antes de lanzar')
sys.exit(1 if errors else 0)
