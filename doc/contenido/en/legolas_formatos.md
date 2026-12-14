# Formats

The four formats of the workflow: ANSA exports `.cgns` and `.msh`, PyHOPE converts them to HOPR's
`*_mesh.h5` (which HORSES3D reads), and HORSES3D writes `.hmesh` with the solution nodes.

| Format | How it is read | Read time |
|---|---|---|
| HOPR `*_mesh.h5` | h5py; HOPR's order is already the canonical one | turbine g4 (38,718 order-4 hexahedra, 2.5 M nodes): 0.6 s |
| CGNS | h5py: a CGNS/HDF5 file is an HDF5 tree, the CGNS library is not needed | turbine g4: 0.9 s |
| Gmsh `.msh` v2.2 | own parser (ASCII and binary, both endiannesses) | turbine g4: 0.6 s |
| Gmsh `.msh` v4 | meshio | sphere v1g2 (2.2 M nodes): 8.8 s |
| `.hmesh` | `solver_tools.horses3d.read_mesh` and merging of coincident nodes | sphere v2g2: 0.5 s |

> [!NOTE]
> The same mesh in `.h5`, `.cgns` and `.msh` (sphere v1g2, turbine g1 and g2) gives the same faces
> per BC and the same areas in all three formats. `FotR/tests/test_legolas_io.py` checks it.

## HOPR

The input format of HORSES3D and FLEXI, written by PyHOPE. Hexahedra already come in tensor order,
LEGOLAS's canonical one, and each element carries its six faces in CGNS order with neighbour and BC.

- `NodeCoords` repeats each node once per element; unique nodes come from `GlobalNodeIDs`.
- An interior zone (`BCType` 100, such as `rotor_cylinder`) has its BC written on **both** touching
  faces; LEGOLAS stores it once.
- `meta['file_cell_index']` gives, for each cell, the file element (from 0). Adding one gives the
  number HORSES3D prints, for example the worst element of an FSP test.

## CGNS

A current `.cgns` is an HDF5 file holding a tree of CGNS nodes, so it is read with h5py.
Unstructured zones, sections of any type or `MIXED`, and `ZoneBC` boundary conditions (by faces or
by vertices) are read. Without `ZoneBC`, each surface section becomes a BC with its name. Tensor
hexahedra (HEXA_8/27/64/125) are reordered to the canonical order; serendipity ones (HEXA_20...)
keep only their corners, with a warning.

> [!WARNING]
> Not read: CGNS/ADF (the old format, which is not HDF5: convert it with `adf2hdf`), structured
> zones and NGON/NFACE polyhedra.

## Gmsh

Version 2.2 is read with an own parser because **ANSA writes the binary as big-endian**. The format
allows it (the integer `1` in the header gives the byte order) and gmsh honours it, but meshio
fails with «Couldn't read file». `meta['byteorder']` reports which it was. Version 4 goes through
meshio.

Physical groups give the names: dimension-3 groups are zones and dimension-2 groups are BCs. A
physical group declared without elements appears as an empty BC. Surfaces outside any physical
group are grouped by geometric entity (`entity_<n>`).

## hmesh

The **solution** nodes HORSES3D used, element by element, with no connectivity or BCs. LEGOLAS
rebuilds connectivity by merging coincident nodes, which only works with Gauss–Lobatto nodes, which
lie on the faces; with Gauss nodes the elements share nothing, and it warns. The order is the
solution's (`p`), not the mesh's geometric order.
