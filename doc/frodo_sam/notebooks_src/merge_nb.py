"""Merge the notebook fragments of notebooks_src/out/ into doc/frodo_sam/notebooks.json."""
import glob, json, os, sys

FORMATS = ['CODA', 'CODA_SINGLE', 'HORSES3D', 'NUMPY', 'NUMPYFILE', 'PYLOM']
PIECES = ['reader', 'sets', 'stats', 'residuals']
SAM = ['Gardener', 'HDF5reader', 'Backpack', 'Weapons', 'DifferentialOperators', 'DictVisualizer']


def merge(doc):
    frags = [json.load(open(f)) for f in glob.glob(os.path.join(doc, 'notebooks_src', 'out', '*.json'))]
    rank = lambda lst, x: lst.index(x) if x in lst else len(lst)
    data = {'formats': {}, 'sam': {}, 'casos': {}}
    for f in sorted(frags, key=lambda f: (f['key'][0],
                                          rank(FORMATS + SAM, f['key'][1]),
                                          rank(PIECES, f['key'][2]))):
        kind, name, piece = f['key']
        if piece is None:
            data[kind][name] = f['entry']
        else:
            data[kind].setdefault(name, {})[piece] = f['entry']
    path = os.path.join(doc, 'notebooks.json')
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, 'w') as fh:
        fh.write(json.dumps(data, indent=2, ensure_ascii=False))
    os.replace(tmp, path)


if __name__ == '__main__':
    merge(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
