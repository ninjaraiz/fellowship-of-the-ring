KEY = ('sam', 'HDF5reader', None)

INTRO = {
    'es': "`SAM.HDF5reader` es la única pieza de SAM que se instancia: guarda la ruta de un `.h5` "
          "y la lista de rutas internas que encontró. Abre el fichero en cada llamada y lo cierra "
          "al terminar, así que no deja nada abierto. Los datos numéricos salen en `float32` "
          "por defecto y los de texto como `str`.",
    'en': "`SAM.HDF5reader` is the only piece of SAM that gets instantiated: it keeps the path of "
          "an `.h5` and the list of internal paths it found. It opens the file on every call and "
          "closes it at the end, so nothing stays open. Numeric data come out as `float32` by "
          "default and text data as `str`.",
}

DATASETS = [
    {'id': 'rans5', 'x': {
        'es': "`rans5/pylom_format/CADGroup_3_stage_1.h5`: el perfil (grupo CAD 3) de los 280 "
              "casos TIFON en formato pyLOM. Todo cuelga de `DATASET/`: coordenadas, tres campos "
              "de superficie y las variables `aoa` y `mach`.",
        'en': "`rans5/pylom_format/CADGroup_3_stage_1.h5`: the aerofoil (CAD group 3) of the 280 "
              "TIFON cases in pyLOM format. Everything hangs from `DATASET/`: coordinates, three "
              "surface fields and the variables `aoa` and `mach`."}},
    {'id': 'turbina', 'x': {
        'es': "`wind_turbine_ansa/sources/Wind_turbine_disk_fluid_cgns_g2_mesh.h5`: malla de "
              "PyHOPE (g = 2) de la turbina con disco. Formato plano: siete datasets en la raíz, "
              "sin grupos.",
        'en': "`wind_turbine_ansa/sources/Wind_turbine_disk_fluid_cgns_g2_mesh.h5`: PyHOPE mesh "
              "(g = 2) of the disk turbine. Flat layout: seven datasets at the root, no groups."}},
]

RANS5 = "'/home/m.jaraiz/Documentos/DATASETS/data_TIFON/rans5/pylom_format/CADGroup_3_stage_1.h5'"
TURB = ("'/home/m.jaraiz/Documentos/COMAC/wind_turbine_ansa/sources/"
        "Wind_turbine_disk_fluid_cgns_g2_mesh.h5'")

CELLS = [
    # ── constructor ───────────────────────────────────────────────────────
    {'t': 'method', 'name': 'HDF5reader', 'x': {
        'es': "Abre el `.h5`, lo recorre y guarda las rutas internas en `labels`.",
        'en': "Opens the `.h5`, walks it and keeps the internal paths in `labels`."}},
    {'t': 'md', 'x': {
        'es': "Comprueba que el fichero existe, lo recorre y guarda en `labels` la ruta de **cada "
              "dataset**, también los de la raíz (los grupos no). Con `verbose=True` imprime "
              "cada ruta (grupos incluidos) y sus atributos.",
        'en': "It checks the file exists, walks it and keeps in `labels` the path of **every "
              "dataset**, root ones included (not groups). With `verbose=True` it prints every "
              "path (groups included) and its attributes."}},
    {'t': 'flow', 'in': ['fichero.h5'], 'op': 'SAM.HDF5reader(file_path, verbose)',
     'out': ['reader.file_path', 'reader.labels  (un dataset por ruta)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "from FotR import SAM\n\n"
        f"h5 = SAM.HDF5reader({RANS5})\n"
        "print(len(h5.labels), 'rutas')\n"
        "print([l for l in h5.labels if l.endswith('/value')])"},
    {'t': 'md', 'x': {
        'es': "En la malla de PyHOPE todo está en la raíz: `labels` tiene sus siete datasets. "
              "`verbose=True` los imprime (la raíz en sí no se visita, por eso no salen sus "
              "atributos `Ngeo`, `nElems`…).",
        'en': "In the PyHOPE mesh everything is at the root: `labels` holds its seven datasets. "
              "`verbose=True` prints them (the root itself is not visited, so its attributes "
              "`Ngeo`, `nElems`… do not show)."}},
    {'t': 'code', 'ds': 'turbina', 'x':
        f"malla = SAM.HDF5reader({TURB}, verbose=True)\n"
        "print('labels =', malla.labels)"},
    {'t': 'md', 'x': {
        'es': "Si el fichero no existe, el constructor lo dice antes de abrir nada:",
        'en': "If the file does not exist, the constructor says so before opening anything:"}},
    {'t': 'code', 'ds': 'rans5', 'x':
        "try:\n"
        "    SAM.HDF5reader('/no/existe.h5')\n"
        "except FileNotFoundError as err:\n"
        "    print('FileNotFoundError:', err)"},

    # ── print_keys ────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'print_keys', 'x': {
        'es': "Imprime la ruta de cada dataset del fichero.",
        'en': "Prints the path of every dataset in the file."}},
    {'t': 'md', 'x': {
        'es': "Imprime lo mismo que hay en `labels`: solo datasets, también los de la raíz. Es la "
              "forma rápida de saber qué clave pasar a `load_to_numpy`.",
        'en': "It prints what `labels` holds: only datasets, root ones too. It is the quick way "
              "to know which key to pass to `load_to_numpy`."}},
    {'t': 'flow', 'in': ['reader'], 'op': 'print_keys()', 'out': ['una línea por dataset']},
    {'t': 'code', 'ds': 'rans5', 'x': "h5.print_keys()"},
    {'t': 'code', 'ds': 'turbina', 'x': "malla.print_keys()"},

    # ── load_to_numpy ─────────────────────────────────────────────────────
    {'t': 'method', 'name': 'load_to_numpy', 'x': {
        'es': "Carga un dataset entero como array de numpy (`float32` por defecto).",
        'en': "Loads a whole dataset as a numpy array (`float32` by default)."}},
    {'t': 'md', 'x': {
        'es': "La clave es la ruta completa dentro del fichero. Los datos numéricos se pasan a "
              "`dtype` (`float32` por defecto, aunque el fichero guarde `float64` o enteros; "
              "`dtype=None` conserva el tipo del fichero). `show_data=True` imprime la forma.",
        'en': "The key is the full path inside the file. Numeric data are cast to `dtype` "
              "(`float32` by default, even if the file stores `float64` or integers; "
              "`dtype=None` keeps the file's type). `show_data=True` prints the shape."}},
    {'t': 'flow', 'in': ["'DATASET/xyz'"], 'op': 'load_to_numpy(key, show_data)',
     'out': ['np.ndarray (dtype, o str si es texto)']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "import h5py, numpy as np\n\n"
        "xyz = h5.load_to_numpy('DATASET/xyz', show_data=True)\n"
        "aoa = h5.load_to_numpy('DATASET/VARIABLES/aoa/value')\n"
        "mach = h5.load_to_numpy('DATASET/VARIABLES/mach/value')\n"
        "print(xyz.dtype, '| y constante:', np.unique(xyz[:, 1]))\n"
        "print(f'aoa {aoa.min():.2f}…{aoa.max():.2f} | mach {mach.min():.2f}…{mach.max():.2f}')\n\n"
        f"with h5py.File({RANS5}) as f:\n"
        "    orig = f['DATASET/xyz'][:]\n"
        "print('en el fichero:', orig.dtype, '| error máx. por float32:', np.abs(xyz - orig).max())"},
    {'t': 'md', 'x': {
        'es': "La malla de PyHOPE: coordenadas de nodos, `ElemInfo` (enteros; con `dtype=None` "
              "siguen siendo enteros) y `BCNames`, de texto, que sale como `str` sin los espacios "
              "de relleno.",
        'en': "The PyHOPE mesh: node coordinates, `ElemInfo` (integers; with `dtype=None` they "
              "stay integers) and `BCNames`, a text dataset, which comes out as `str` without the "
              "padding spaces."}},
    {'t': 'code', 'ds': 'turbina', 'x':
        "nodes = malla.load_to_numpy('NodeCoords', show_data=True)\n"
        "info = malla.load_to_numpy('ElemInfo', show_data=True, dtype=None)\n"
        "print('ElemInfo dtype:', info.dtype, '| primera fila:', info[0])\n"
        "print('BCNames:', malla.load_to_numpy('BCNames').tolist())"},
    {'t': 'md', 'x': {
        'es': "Los nodos de la malla de la turbina en una franja fina alrededor de x = 4 (plano "
              "y–z), dentro de la zona refinada: se ve el bloque en O alrededor del rotor.",
        'en': "The turbine mesh nodes in a thin slab around x = 4 (y–z plane), inside the "
              "refined zone: the O-type block around the rotor shows."}},
    {'t': 'code', 'ds': 'turbina', 'x':
        "import matplotlib.pyplot as plt\n"
        "cut = np.abs(nodes[:, 0] - 4.0) < 0.05\n"
        "fig, ax = plt.subplots(figsize=(7, 3.8))\n"
        "ax.scatter(nodes[cut, 1], nodes[cut, 2], s=0.3, c='k')\n"
        "ax.set(aspect='equal', xlabel='y', ylabel='z',\n"
        "       title=f'NodeCoords con |x - 4| < 0.05 ({cut.sum()} nodos)')"},

    # ── load_to_tensor ────────────────────────────────────────────────────
    {'t': 'method', 'name': 'load_to_tensor', 'x': {
        'es': "Igual que `load_to_numpy`, pero devuelve un `torch.Tensor` `float32`.",
        'en': "Same as `load_to_numpy`, but returns a `float32` `torch.Tensor`."}},
    {'t': 'md', 'x': {
        'es': "Sirve para pasar directamente a `SAM.Gardener` o a un modelo. Aquí, el `Cp` de los "
              "280 casos: una columna por caso.",
        'en': "Handy to pass straight to `SAM.Gardener` or to a model. Here, the `Cp` of the 280 "
              "cases: one column per case."}},
    {'t': 'flow', 'in': ["'DATASET/FIELDS/…/value'"], 'op': 'load_to_tensor(key, show_data)',
     'out': ['torch.Tensor float32']},
    {'t': 'code', 'ds': 'rans5', 'x':
        "cp = h5.load_to_tensor('DATASET/FIELDS/BoundaryValues_CoefPressure/value', show_data=True)\n"
        "print(type(cp).__name__, cp.dtype)\n\n"
        "fig, ax = plt.subplots(figsize=(7, 3.5))\n"
        "for i in np.argsort(mach)[[0, 140, 279]]:\n"
        "    ax.scatter(xyz[:, 0], cp[:, i], s=1, label=f'mach {mach[i]:.2f}, aoa {aoa[i]:.2f}')\n"
        "ax.invert_yaxis()\n"
        "ax.set(xlabel='x', ylabel='Cp', title='Cp sobre el perfil (3 de los 280 casos)')\n"
        "ax.legend(markerscale=6, fontsize=8)"},
    {'t': 'md', 'x': {
        'es': "Con la malla: la primera columna de `ElemInfo` es el tipo de elemento de PyHOPE. "
              "Los 38718 elementos de esta malla son del mismo tipo (208, hexaedro curvo).",
        'en': "With the mesh: the first column of `ElemInfo` is the PyHOPE element type. The "
              "38718 elements of this mesh share one type (208, curved hexahedron)."}},
    {'t': 'code', 'ds': 'turbina', 'x':
        "import torch\n"
        "elem = malla.load_to_tensor('ElemInfo')\n"
        "tipos, n = torch.unique(elem[:, 0], return_counts=True)\n"
        "print(elem.shape, elem.dtype, '| tipos:', tipos.tolist(), '| elementos:', n.tolist())"},
    {'t': 'md', 'x': {
        'es': "Un dataset de texto no se convierte en tensor; el error lo dice y remite a "
              "`load_to_numpy`:",
        'en': "A text dataset does not become a tensor; the error says so and points to "
              "`load_to_numpy`:"}},
    {'t': 'code', 'ds': 'turbina', 'x':
        "try:\n"
        "    malla.load_to_tensor('BCNames')\n"
        "except TypeError as err:\n"
        "    print('TypeError:', err)"},
]
