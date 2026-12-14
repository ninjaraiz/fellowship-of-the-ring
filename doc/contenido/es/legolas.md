# LEGOLAS

LEGOLAS (*Lightweight Exploratory Graphics Of Loaded Aerodynamic Simulations*) lee una malla CFD,
la pasa a un formato neutro (`Mesh`) y deja que cada herramienta trabaje sobre él sin saber de qué
fichero vino: censo y validación de condiciones de contorno, calidad, resolución para LES,
conversión, localización de puntos, soluciones de HORSES3D y un visor web.

*Ve el nodo fuera de sitio antes que el solver.*

```text
LEGOLAS(ruta | Mesh)
 ├─ mesh         Mesh: points, blocks, boundaries, zones, meta
 ├─ census       LEGOLAS.Census       censo y validación de BC
 ├─ viewer       LEGOLAS.Viewer       visor web (three.js)
 ├─ quality      LEGOLAS.Quality      jacobianos, oblicuidad...
 ├─ resolution   LEGOLAS.Resolution   Δ, primera celda, y⁺ (LES)
 ├─ convert      LEGOLAS.Convert      VTU, orden de nodos, .msh
 ├─ locate       LEGOLAS.Locate       punto → celda, sondas, disco actuador
 └─ solution     LEGOLAS.Solution     soluciones .hsol de HORSES3D

io.read(ruta) ──► hopr · cgns · gmsh · hmesh ──► Mesh canónica
```

> [!NOTE]
> Para importar y leer solo hacen falta numpy y h5py. meshio se carga solo para `.msh` v4 y scipy
> solo para `.hmesh`; torch, pandas, pyvista y VTK no se cargan nunca (un test lo comprueba).

## Construir

```python
from FotR import LEGOLAS

lg = LEGOLAS('MESH/Wind_turbine_disk_fluid_cgns_g2_mesh.h5')   # formato por extensión y contenido
lg = LEGOLAS('malla.cgns', fmt='cgns')                         # o explícito
lg = LEGOLAS(mesh)                                             # una Mesh ya construida
lg = LEGOLAS.from_control('outputs/caso/file_control_p3.control')   # malla y solución de un caso

lg.mesh            # la malla neutra
print(lg.census)   # el censo como tabla
```

Cada herramienta es una clase anidada (`LEGOLAS.Census`, `LEGOLAS.Quality`...) y cada instancia
lleva la suya en minúscula (`lg.census`). La clase vive en su propio módulo y se cuelga de
LEGOLAS como atributo, así que `LEGOLAS.Census is Census` e
`isinstance(lg.census, LEGOLAS.Census)` funcionan.

## Los avisos no son excepciones

Un lector solo lanza una excepción si no puede leer el fichero. Lo que puede leer a medias lo lee,
y anota el problema en `lg.mesh.meta['warnings']`, que también sale al final de
`print(lg.census)`. Ahí aparecen el orden de nodos sospechoso, las BC que no encajan con ninguna
cara y los elementos de los que solo se guardan las esquinas: conviene mirarlo siempre.

## Relación con GANDALF y FRODO

[GANDALF](#gandalf/rings/horses3d) copia la malla `MESH/*.h5` en cada caso de HORSES3D, y
[FRODO](#frodo/horses3d) lee de ese fichero solo las coordenadas. LEGOLAS lo lee entero
(elementos, caras y condiciones de contorno): es el mismo fichero que lee HORSES3D, así que lo que
LEGOLAS cuenta es lo que el solver va a ver. `LEGOLAS.from_control(control)` toma la malla y, si
se pide, la solución del propio `.control`, igual que el solver.
