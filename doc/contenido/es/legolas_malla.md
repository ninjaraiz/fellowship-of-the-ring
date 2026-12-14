# Malla neutra

`Mesh` guarda `points` (los nodos únicos), `blocks` (una `CellBlock` por tipo y orden de
elemento), `boundaries` (una `Boundary` por nombre), `zones` y `meta`. El índice global de una
celda recorre los bloques en orden; `mesh.locate_cell` lo convierte en (bloque, índice local).

Una `Boundary` **no tiene celdas de superficie**: guarda pares (elemento, cara local). Los nodos de
la cara salen siempre del elemento de volumen, así que todos los formatos acaban con la misma
disposición de caras.

## Orden canónico de nodos

| Elemento | Orden | Disposición |
|---|---|---|
| hexaedro | 1 a 4 | tensorial, i más rápido: el nodo (i, j, k) está en i + (N+1) j + (N+1)² k. **También el lineal**: sus 8 esquinas no están en orden VTK (para eso, `ordering.hex_corners`) |
| tetraedro, pirámide, prisma | solo 1 | orden VTK (coincide con CGNS) |

Es el orden de HOPR y de HORSES3D; con él la interpolación y los jacobianos son productos
tensoriales.

## Caras de un hexaedro

| Cara | Plano | Nodos |
|---|---|---|
| 0 | ζ = 0 | k = 0 |
| 1 | η = 0 | j = 0 |
| 2 | ξ = 1 | i = N |
| 3 | η = 1 | j = N |
| 4 | ξ = 0 | i = 0 |
| 5 | ζ = 1 | k = N |

Es el orden de caras de CGNS y el de `SideInfo` en HOPR. `ordering.hex_face_grid(N, cara)` da los
nodos de una cara como rejilla (N+1)×(N+1) orientada hacia fuera.

## Tablas de permutación

Las tablas se midieron. gmsh 4.13.1 malló un cubo unidad con un solo elemento de orden 1 a 4 y lo
escribió en `.msh` v2.2, `.msh` v4.1 y `.cgns`; redondeando las coordenadas de cada nodo a la
rejilla 1/N sale su índice tensorial. Esos ficheros están en `FotR/tests/data/legolas/` y los
tests repiten la medida. Las de VTK (hexaedro y cuadrilátero Lagrange, tipos 72 y 70) se midieron
igual con `GetParametricCoords` de VTK 9.5; un test las compara con VTK cuando está instalado.

> [!WARNING]
> meshio entrega el `hexahedron27` en orden VTK, pero el `hexahedron64` y el `hexahedron125` en el
> orden nativo de gmsh. Por eso hay una tabla para meshio y otra para gmsh.

## Control del orden

Al leer, `io.read` toma 2000 hexaedros de alto orden al azar y comprueba que, a lo largo de cada
línea de la rejilla, los nodos avanzan siempre en el mismo sentido (`ordering.tensor_monotonic`).
Una permutación equivocada manda algún nodo hacia atrás, y el lector lo anota en
`meta['warnings']`. Para corregirla, [Conversión](#legolas/conversion).
