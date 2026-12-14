# Neutral mesh

`Mesh` holds `points` (unique nodes), `blocks` (one `CellBlock` per element type and order),
`boundaries` (one `Boundary` per name), `zones` and `meta`. A cell's global index runs through the
blocks in order; `mesh.locate_cell` turns it into (block, local index).

A `Boundary` **has no surface cells**: it stores (element, local face) pairs. Face nodes always
come from the volume element, so every format ends up with the same face layout.

## Canonical node order

| Element | Order | Layout |
|---|---|---|
| hexahedron | 1 to 4 | tensor, i fastest: node (i, j, k) is at i + (N+1) j + (N+1)² k. **Also the linear one**: its 8 corners are not in VTK order (for that, `ordering.hex_corners`) |
| tetrahedron, pyramid, prism | 1 only | VTK order (same as CGNS) |

It is the order of HOPR and HORSES3D; with it, interpolation and Jacobians are tensor products.

## Hexahedron faces

| Face | Plane | Nodes |
|---|---|---|
| 0 | ζ = 0 | k = 0 |
| 1 | η = 0 | j = 0 |
| 2 | ξ = 1 | i = N |
| 3 | η = 1 | j = N |
| 4 | ξ = 0 | i = 0 |
| 5 | ζ = 1 | k = N |

It is the CGNS face order and HOPR's `SideInfo` order. `ordering.hex_face_grid(N, face)` gives a
face's nodes as an outward-oriented (N+1)×(N+1) grid.

## Permutation tables

The tables were measured. gmsh 4.13.1 meshed a unit cube with a single element of order 1 to 4 and
wrote it as `.msh` v2.2, `.msh` v4.1 and `.cgns`; rounding each node's coordinates to the 1/N grid
gives its tensor index. Those files are in `FotR/tests/data/legolas/` and the tests repeat the
measurement. The VTK ones (Lagrange hexahedron and quadrilateral, types 72 and 70) were measured
the same way with VTK 9.5's `GetParametricCoords`; a test compares them with VTK when it is
installed.

> [!WARNING]
> meshio delivers `hexahedron27` in VTK order, but `hexahedron64` and `hexahedron125` in gmsh's
> native order. That is why there is one table for meshio and another for gmsh.

## Order check

On reading, `io.read` takes 2000 random high-order hexahedra and checks that, along every grid
line, the nodes always advance in the same direction (`ordering.tensor_monotonic`). A wrong
permutation sends some node backwards, and the reader records it in `meta['warnings']`. To fix it,
see [Conversion](#legolas/conversion).
