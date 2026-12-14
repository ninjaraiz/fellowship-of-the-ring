# Census

Tamaños, tipos de elemento, zonas y, sobre todo, condiciones de contorno.

| Campo | Qué es |
|---|---|
| `cells` | elementos por tipo y orden geométrico |
| `boundaries` | por BC: tipo declarado, número de caras, área (siguiendo los nodos de alto orden) e `interior_faces` |
| `interior_faces` | caras de esa BC con celda a los dos lados: una zona interior (en HOPR, `BCType` 100), no una frontera |
| `exterior_faces` | caras con una sola celda: la frontera real del dominio |
| `unassigned_faces` | caras exteriores que no están en ninguna BC. Deberían ser 0: el solver no sabrá qué hacer con ellas |
| `nonmanifold_faces` | caras compartidas por más de dos celdas: malla rota |
| `orphan_nodes` | nodos que no usa ninguna celda. Con HEXA_20 son los nodos de arista, porque solo se guardan las esquinas |

> [!NOTE]
> Las áreas delatan un orden de nodos equivocado: las caras de alto orden se retuercen y el área
> crece. Con la turbina g4 en `.msh` de ANSA, el área de `inlet` sale 8,86 en lugar de 4,88.

## Comprobaciones

Cada comprobación devuelve sus números y una lista `issues` con nivel `error` (HORSES3D o PyHOPE se
paran, o la malla está rota), `warning` (error probable) o `info`. `check()` las junta, errores
primero, y `check_report()` las imprime.

```python
lg.census.check_bcs(control='wind_turbine.control', ini='parameter.ini')
lg.census.watertight()
lg.census.duplicates()
lg.census.compare('Wind_turbine_disk_fluid_g4.cgns')
print(lg.census.check_report(control=..., ini=...))
```

| Comprobación | Qué mira |
|---|---|
| `check_bcs` | las zonas de la malla frente a los `#define boundary` del `.control` (varias zonas por bloque, unidas con `__`) y los `BoundaryName`/`BoundaryType` del `parameter.ini`, sin distinguir mayúsculas (HOPR escribe `sidea` y ANSA `sideA`) |
| `watertight` | la piel del dominio: caras exteriores sin BC, caras compartidas por más de dos celdas, aristas de la piel con una sola cara (agujeros) o con más de dos, caras en dos BC, BC medio interiores |
| `duplicates` | nodos distintos en la misma posición. Separa los de alto orden (inofensivos), las **grietas** (dos caras exteriores superpuestas: el dominio está cortado) y las **celdas colapsadas** |
| `compare` | dos mallas celda a celda, emparejadas por el centroide de sus esquinas (independiente de la numeración de cada fichero), y BC a BC: caras y áreas |

## Reglas de check_bcs

| Regla | Nivel | Motivo |
|---|---|---|
| zona con caras y sin `type` en el control | error | HORSES3D se para. **También las interiores**: piden un `type` aunque no se aplique (vale `FreeSlipWall`) |
| zona sin caras (como `fluid` en la esfera) | info | HORSES3D no crea la zona |
| zona interior con tipo distinto de 100 en el ini | error | PyHOPE se para con «internal face with multiple BCs» |
| tipo 100 en una zona de la piel | error | 100 es solo para caras con celda a cada lado |
| zona del `.cgns`/`.msh` sin `BoundaryName` | error | PyHOPE la necesita; con un `.h5` ya convertido baja a warning |
| nombre en un fichero que no está en la malla | warning | inofensivo para el solver, pero suele indicar que el fichero es de otra malla |

> [!NOTE]
> Caso real: el `wind_turbine.control` y el `parameter.ini` de la turbina son de la malla con el
> disco **hueco** (`empty`), con la que pasan limpios. Contra la malla **rellena** (`fluid`),
> `check_bcs` da el mismo error que PyHOPE: `disk_side` es interior y lleva tipo 5 en lugar de 100.
> Además avisa de que `disk_upstream` y `disk_downstream` no existen en esa malla.

En la misma turbina, el `.cgns` g2 tiene 2980 nodos de alto orden repetidos, en 1948 grupos, y
ninguna grieta: son los que PyHOPE fusiona (322 297 nodos frente a 319 317 del `.h5`). Las mallas
g1, g2 y g4, en `.h5` y `.cgns`, comparten esquinas hasta 1,6·10⁻¹⁴, y el área curva de
`rotor_cylinder` cambia un 0,03 % de g2 a g4.
