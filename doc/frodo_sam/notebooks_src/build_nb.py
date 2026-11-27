"""Run the code cells of one documentation notebook and store the real outputs.

Usage: python doc/frodo_sam/notebooks_src/build_nb.py doc/frodo_sam/notebooks_src/<cells>.py <repo>
(writes the cells and their real outputs into doc/frodo_sam/notebooks.json)
The cells module defines KEY = ('formats'|'sam', name, piece|None), INTRO, DATASETS, CELLS.
"""
import contextlib, importlib.util, io, json, os, sys, traceback

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

spec = importlib.util.spec_from_file_location('cells', sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
repo = sys.argv[2]
doc = os.path.join(repo, 'doc', 'frodo_sam')
kind, name, piece = mod.KEY
img_dir = os.path.join(doc, 'img', name if piece is None else f"{name}_{piece}")
os.makedirs(img_dir, exist_ok=True)

ns = {}
out_cells, n_code, n_img = [], 0, 0
MAX_LINES = getattr(mod, 'MAX_LINES', 30)
for cell in mod.CELLS:
    out_cells.append({k: v for k, v in cell.items() if k != 'run'})
    if cell['t'] != 'code' or not cell.get('run', True):
        continue
    n_code += 1
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        try:
            exec(compile(cell['x'], f'<cell {n_code}>', 'exec'), ns)
        except Exception:
            print(''.join(traceback.format_exc().splitlines(True)[-1:]).strip())
    text = buf.getvalue().rstrip()
    lines = text.splitlines()
    if len(lines) > MAX_LINES:
        lines = lines[:MAX_LINES - 3] + ['…'] + lines[-2:]
    if text:
        out_cells.append({'t': 'out', 'x': '\n'.join(lines)})
    for num in plt.get_fignums():
        fig = plt.figure(num)
        n_img += 1
        fname = f"{n_img:02d}.png"
        fig.savefig(os.path.join(img_dir, fname), dpi=80, bbox_inches='tight')
        out_cells.append({'t': 'img', 'src': os.path.relpath(os.path.join(img_dir, fname), doc)})
    plt.close('all')

path = os.path.join(doc, 'notebooks.json')
data = json.load(open(path)) if os.path.exists(path) else {'formats': {}, 'sam': {}}
entry = {'intro': mod.INTRO, 'datasets': mod.DATASETS, 'cells': out_cells}
if piece is None:
    data[kind][name] = entry
else:
    data[kind].setdefault(name, {})[piece] = entry
with open(path, 'w') as fh:
    fh.write(json.dumps(data, indent=2, ensure_ascii=False))
print(f"{name}/{piece}: {len(out_cells)} cells, {n_code} code, {n_img} figures")
