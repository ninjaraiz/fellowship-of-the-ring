# LEGOLAS

LEGOLAS (*Lightweight Exploratory Graphics Of Loaded Aerodynamic Simulations*) reads a CFD mesh,
converts it to a neutral format (`Mesh`) and lets each tool work on it without knowing which file
it came from: census and boundary-condition validation, quality, LES resolution, conversion,
point location, HORSES3D solutions and a web viewer.

*Spots the misplaced node before the solver does.*

```text
LEGOLAS(path | Mesh)
 ├─ mesh         Mesh: points, blocks, boundaries, zones, meta
 ├─ census       LEGOLAS.Census       census and BC validation
 ├─ viewer       LEGOLAS.Viewer       web viewer (three.js)
 ├─ quality      LEGOLAS.Quality      Jacobians, skewness...
 ├─ resolution   LEGOLAS.Resolution   Δ, first cell, y⁺ (LES)
 ├─ convert      LEGOLAS.Convert      VTU, node order, .msh
 ├─ locate       LEGOLAS.Locate       point → cell, probes, actuator disk
 └─ solution     LEGOLAS.Solution     HORSES3D .hsol solutions

io.read(path) ──► hopr · cgns · gmsh · hmesh ──► canonical Mesh
```

> [!NOTE]
> Importing and reading only need numpy and h5py. meshio is loaded only for `.msh` v4 and scipy
> only for `.hmesh`; torch, pandas, pyvista and VTK are never loaded (a test checks it).

## Building

```python
from FotR import LEGOLAS

lg = LEGOLAS('MESH/Wind_turbine_disk_fluid_cgns_g2_mesh.h5')   # format from extension and content
lg = LEGOLAS('mesh.cgns', fmt='cgns')                          # or explicit
lg = LEGOLAS(mesh)                                             # an existing Mesh
lg = LEGOLAS.from_control('outputs/case/file_control_p3.control')   # mesh and solution of a case

lg.mesh            # the neutral mesh
print(lg.census)   # the census as a table
```

Each tool is a nested class (`LEGOLAS.Census`, `LEGOLAS.Quality`...) and each instance carries its
own in lower case (`lg.census`). The class lives in its own module and is attached to LEGOLAS as
an attribute, so `LEGOLAS.Census is Census` and `isinstance(lg.census, LEGOLAS.Census)` both work.

## Warnings are not exceptions

A reader only raises if it cannot read the file. Whatever it can read partially, it reads, and it
records the problem in `lg.mesh.meta['warnings']`, which is also printed at the end of
`print(lg.census)`. Suspicious node order, BCs that match no face and elements stored by their
corners only all show up there: always check it.

## Relation to GANDALF and FRODO

[GANDALF](#gandalf/rings/horses3d) copies the `MESH/*.h5` mesh into each HORSES3D case, and
[FRODO](#frodo/horses3d) reads only the coordinates from that file. LEGOLAS reads all of it
(elements, faces and boundary conditions): it is the same file HORSES3D reads, so what LEGOLAS
counts is what the solver will see. `LEGOLAS.from_control(control)` takes the mesh and, on request,
the solution from the `.control` itself, as the solver does.
