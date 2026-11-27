KEY = ('sam', 'DictVisualizer', None)

INTRO = {
    'es': "`data_dict` y `sim_metadata` anidan grupos, etapas y variables en varios niveles, y sus "
          "hojas son arrays enormes. `SAM.DictVisualizer` recorre el diccionario y cambia cada "
          "hoja por **una línea con su tipo y su forma**, para ver la estructura y no los datos. "
          "Las tres funciones comparten ese paso; cambia solo cómo se dibuja: árbol, texto "
          "indentado o grafo.",
    'en': "`data_dict` and `sim_metadata` nest groups, stages and variables several levels deep, "
          "and their leaves are huge arrays. `SAM.DictVisualizer` walks the dictionary and "
          "replaces each leaf with **one line giving its type and shape**, so you see the "
          "structure, not the data. The three functions share that step; only the drawing "
          "changes: tree, indented text or graph.",
}

DATASETS = [
    {'id': 'esfera', 'x': {
        'es': "`my_ESPHERE_1` (HORSES3D): esfera a M = 0,3, dos casos; `M_0.3_re_200` terminado "
              "con p2. Se usan su `data_dict` (tras `extract_inputs` y `extract_outputs`), su "
              "`sim_metadata` y su `df_state`.",
        'en': "`my_ESPHERE_1` (HORSES3D): sphere at M = 0.3, two cases; `M_0.3_re_200` finished "
              "with p2. Its `data_dict` (after `extract_inputs` and `extract_outputs`), its "
              "`sim_metadata` and its `df_state` are used."}},
]

ESF = "'/home/m.jaraiz/Documentos/COMAC/my_ESPHERE_1'"

CELLS = [
    {'t': 'md', 'x': {
        'es': "Primero, una base real con la que mirar: la esfera, con la malla y la solución p2 "
              "registradas.",
        'en': "First, a real database to look at: the sphere, with the mesh and the p2 solution "
              "registered."}},
    {'t': 'code', 'ds': 'esfera', 'x':
        "from FotR import FRODO, SAM\n\n"
        f"esfera = FRODO(root_dir={ESF}, format='HORSES3D')\n"
        "esfera.extract_inputs(p=2)\n"
        "esfera.extract_outputs(p=2, cases_idx=[0])\n"
        "grp = esfera.data_dict['CADGroup_g2_my_esphere_v2g2_mesh']\n"
        "print(list(esfera.data_dict), '|', len(grp), 'claves en el grupo')"},

    # ── rich_tree ─────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'rich_tree', 'x': {
        'es': "Dibuja el diccionario como árbol en la consola. Es lo que usa `FRODO.summary_data`.",
        'en': "Draws the dictionary as a tree in the console. It is what `FRODO.summary_data` uses."}},
    {'t': 'md', 'x': {
        'es': "Cada clave es una rama; cada hoja, una línea: `Numpy Array(shape=…, dtype=…)`, "
              "`Torch Tensor(…)`, `DataFrame(…)`… Todo lo demás se pasa a texto con `str()`, "
              "también los números. Usa `rich`; cuando la salida no es una terminal (como aquí) "
              "sale texto plano. El `data_dict` completo de la esfera ocupa más de 100 líneas, así que se "
              "dibuja una parte.",
        'en': "Each key is a branch; each leaf, one line: `Numpy Array(shape=…, dtype=…)`, "
              "`Torch Tensor(…)`, `DataFrame(…)`… Everything else becomes text through `str()`, "
              "numbers too. It uses `rich`; when the output is not a terminal (as here) it comes "
              "out as plain text. The full sphere `data_dict` takes over 100 lines, so only part of it "
              "is drawn."}},
    {'t': 'flow', 'in': ['dict anidado'], 'op': 'rich_tree(d)', 'out': ['árbol en stdout']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "parte = {k: grp[k] for k in ['Coord', 'Conec', 'case_order', 'Vars']}\n"
        "SAM.DictVisualizer.rich_tree({'CADGroup_g2_my_esphere_v2g2_mesh (parte)': parte})"},
    {'t': 'md', 'x': {
        'es': "Las hojas de `Vars` son listas de `HorsesLazyField`: salen con su `repr`. Segundo "
              "ejemplo, con otros tipos de hoja: la tabla de estado (`DataFrame`), una de sus "
              "columnas (`Series`) y un tensor de torch.",
        'en': "The leaves of `Vars` are lists of `HorsesLazyField`: they show their `repr`. "
              "Second example, with other leaf types: the state table (`DataFrame`), one of its "
              "columns (`Series`) and a torch tensor."}},
    {'t': 'code', 'ds': 'esfera', 'x':
        "import torch\n"
        "mezcla = {'df_state': esfera.df_state,\n"
        "          'columna re': esfera.df_state['re'],\n"
        "          'tensor': {'Coord': torch.from_numpy(grp['Coord'])}}\n"
        "SAM.DictVisualizer.rich_tree(mezcla)"},

    # ── pretty_print ──────────────────────────────────────────────────────
    {'t': 'method', 'name': 'pretty_print', 'x': {
        'es': "Escribe el diccionario como texto indentado, con tope de profundidad.",
        'en': "Writes the dictionary as indented text, with a depth limit."}},
    {'t': 'md', 'x': {
        'es': "Usa `pprint` sobre el diccionario simplificado. `depth` corta el anidamiento: lo "
              "que queda por debajo sale como `{...}` o `[...]`. Con `output_file` escribe en un "
              "fichero en vez de imprimir. Ideal para `sim_metadata`, que suele ser enorme.",
        'en': "It runs `pprint` on the simplified dictionary. `depth` cuts the nesting: what lies "
              "below shows as `{...}` or `[...]`. With `output_file` it writes to a file instead of "
              "printing. Ideal for `sim_metadata`, which is usually huge."}},
    {'t': 'flow', 'in': ['dict anidado', 'depth', 'output_file (opcional)'],
     'op': 'pretty_print(d, depth, output_file)', 'out': ['texto en stdout o en fichero']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "SAM.DictVisualizer.pretty_print(esfera.sim_metadata, depth=2)"},
    {'t': 'md', 'x': {
        'es': "Un nivel más abajo, la ficha de una solución con `depth=1`. Los valores salen como "
              "texto: `'True'`, `'2'`.",
        'en': "One level down, the record of one solution with `depth=1`. Values come out as "
              "text: `'True'`, `'2'`."}},
    {'t': 'code', 'ds': 'esfera', 'x':
        "SAM.DictVisualizer.pretty_print(esfera.sim_metadata['M_0.3_re_200']['solutions'][2], depth=1)"},
    {'t': 'md', 'x': {
        'es': "A fichero, sin tope práctico de profundidad (`depth=10`), en una carpeta temporal:",
        'en': "To a file, with no practical depth limit (`depth=10`), in a temporary folder:"}},
    {'t': 'code', 'ds': 'esfera', 'x':
        "import os, tempfile\n"
        "out = os.path.join(tempfile.mkdtemp(), 'sim_metadata.txt')\n"
        "SAM.DictVisualizer.pretty_print(esfera.sim_metadata, depth=10, output_file=out)\n"
        "lines = open(out).read().splitlines()\n"
        "print(len(lines), 'líneas en', os.path.basename(out))\n"
        "print('\\n'.join(lines[:6]))"},

    # ── plot_graph ────────────────────────────────────────────────────────
    {'t': 'method', 'name': 'plot_graph', 'x': {
        'es': "Dibuja el diccionario como grafo dirigido con `networkx`.",
        'en': "Draws the dictionary as a directed graph with `networkx`."}},
    {'t': 'md', 'x': {
        'es': "Cada clave y cada hoja simplificada es un nodo, y cada nivel apunta al siguiente. "
              "La figura es fija (8 × 6) y la disposición de `networkx` es aleatoria: fija la "
              "semilla de numpy para repetirla. Las etiquetas largas se salen del dibujo. Sirve para diccionarios pequeños.",
        'en': "Every key and every simplified leaf is a node, and each level points to the next. "
              "The figure is fixed (8 × 6) and the `networkx` layout is random: set the numpy seed "
              "to repeat it. Long labels spill out of the drawing. It suits small dictionaries."}},
    {'t': 'flow', 'in': ['dict pequeño'], 'op': 'plot_graph(d)', 'out': ['figura matplotlib']},
    {'t': 'code', 'ds': 'esfera', 'x':
        "import numpy as np\n"
        "np.random.seed(0)\n"
        "SAM.DictVisualizer.plot_graph({'grupo': {k: grp[k] for k in ['Coord', 'FlCc', 'Conec', 'g']}})"},
    {'t': 'md', 'x': {
        'es': "**Ojo:** los nodos se identifican por su texto. Si dos ramas tienen la misma clave "
              "o la misma hoja, se funden en un solo nodo y el árbol deja de serlo. Con los dos "
              "casos de la esfera, `M`, `re`, `mesh`, `file`, `g` y los valores `0.3` y `2` son compartidos: "
              "`re` apunta a la vez a `200.0` y a `400.0` y no se sabe de qué caso es cada uno.",
        'en': "**Watch out:** nodes are identified by their text. If two branches share a key or "
              "a leaf, they merge into one node and the tree stops being a tree. With the two "
              "sphere cases, `M`, `re`, `mesh`, `file`, `g` and the values `0.3` and `2` are shared: `re` points "
              "both to `200.0` and to `400.0` and you cannot tell which case each one belongs to."}},
    {'t': 'code', 'ds': 'esfera', 'x':
        "sm = esfera.sim_metadata\n"
        "dos = {c: {k: sm[c][k] for k in ['design_vars', 'mesh']} for c in sm}\n"
        "np.random.seed(0)\n"
        "SAM.DictVisualizer.plot_graph(dos)"},
]
