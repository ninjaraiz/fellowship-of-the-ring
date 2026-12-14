# Formatos

Los cuatro formatos del flujo de trabajo: ANSA exporta `.cgns` y `.msh`, PyHOPE los convierte al
`*_mesh.h5` de HOPR (el que lee HORSES3D), y HORSES3D escribe `.hmesh` con los nodos de solución.

| Formato | Cómo se lee | Tiempo de lectura |
|---|---|---|
| HOPR `*_mesh.h5` | h5py; el orden de HOPR ya es el canónico | turbina g4 (38 718 hexaedros de orden 4, 2,5 M nodos): 0,6 s |
| CGNS | h5py: un CGNS/HDF5 es un árbol HDF5, no hace falta la librería CGNS | turbina g4: 0,9 s |
| Gmsh `.msh` v2.2 | intérprete propio (ASCII y binario, las dos endianidades) | turbina g4: 0,6 s |
| Gmsh `.msh` v4 | meshio | esfera v1g2 (2,2 M nodos): 8,8 s |
| `.hmesh` | `solver_tools.horses3d.read_mesh` y fusión de nodos coincidentes | esfera v2g2: 0,5 s |

> [!NOTE]
> La misma malla en `.h5`, `.cgns` y `.msh` (esfera v1g2, turbina g1 y g2) da las mismas caras por
> BC y las mismas áreas en los tres formatos. Lo comprueba `FotR/tests/test_legolas_io.py`.

## HOPR

El formato de entrada de HORSES3D y FLEXI, el que escribe PyHOPE. Los hexaedros ya vienen en orden
tensorial, el canónico de LEGOLAS, y cada elemento trae sus seis caras en orden CGNS con el vecino
y la BC.

- `NodeCoords` repite cada nodo una vez por elemento; los nodos únicos salen de `GlobalNodeIDs`.
- Una zona interior (`BCType` 100, como `rotor_cylinder`) lleva la BC escrita en **las dos** caras
  que se tocan; LEGOLAS la guarda una sola vez.
- `meta['file_cell_index']` da, para cada celda, el elemento del fichero (desde 0). Sumando uno
  sale el número que imprime HORSES3D, por ejemplo el peor elemento de una prueba FSP.

## CGNS

Un `.cgns` actual es un fichero HDF5 con un árbol de nodos CGNS, así que se lee con h5py. Se leen
las zonas no estructuradas, las secciones de cualquier tipo o `MIXED` y las BC de `ZoneBC` (por
caras o por vértices). Si no hay `ZoneBC`, cada sección de superficie se convierte en una BC con su
nombre. Los hexaedros tensoriales (HEXA_8/27/64/125) se reordenan al orden canónico; los
serendípitos (HEXA_20...) solo conservan las esquinas, y lo avisan.

> [!WARNING]
> No se leen CGNS/ADF (el formato antiguo, que no es HDF5: se convierte con `adf2hdf`), zonas
> estructuradas ni poliedros NGON/NFACE.

## Gmsh

La versión 2.2 se lee con un intérprete propio porque **ANSA escribe el binario en big-endian**. El
formato lo permite (el entero `1` de la cabecera indica el orden de bytes) y gmsh lo respeta, pero
meshio falla con «Couldn't read file». `meta['byteorder']` indica cuál era. La versión 4 pasa por
meshio.

Los grupos físicos dan los nombres: los de dimensión 3 son zonas y los de dimensión 2, BC. Un grupo
físico declarado sin elementos aparece como BC vacía. Las superficies sin grupo físico se agrupan
por entidad geométrica (`entity_<n>`).

## hmesh

Los nodos de **solución** que usó HORSES3D, elemento a elemento, sin conectividad ni BC. LEGOLAS
reconstruye la conectividad fusionando los nodos que coinciden, lo que solo funciona con nodos de
Gauss–Lobatto, que caen sobre las caras; con nodos de Gauss los elementos no comparten nada, y lo
avisa. El orden es el de la solución (`p`), no el geométrico de la malla.
