# Conversión

ANSA, gmsh, VTK y PyHOPE numeran los nodos de alto orden cada uno a su manera. `lg.convert`
detecta y corrige el orden, y escribe a VTK y a gmsh.

```python
lg = LEGOLAS('Wind_turbine_disk_empty_g4.msh')   # g4 de ANSA, con su orden propio
lg.convert.fix_order()                            # deduce la permutación y la deshace
lg.convert.write_msh('g4_gmsh.msh')               # gmsh 2.2 en orden de gmsh: PyHOPE lo lee
lg.convert.to_vtu('g4.vtu', mode='lagrange', quality=True)   # volumen curvo para ParaView
lg.convert.to_vtm('g4')                           # volumen y una pieza por frontera
```

| Método | Qué hace |
|---|---|
| `detect_order` | para cada bloque de hexaedros de alto orden: cuántas celdas fallan el control de orden tensorial y qué permutación se deduce de la geometría. Cada nodo se sitúa en el cubo de referencia invirtiendo el mapeo trilineal de las esquinas (que son correctas: la topología ya cuadraba), y gana la posición más votada en 400 celdas |
| `fix_order` | aplica la permutación solo si hay celdas mal, el voto alcanza el 90 % y después no falla ninguna. Cambia la malla en sitio y descarta lo calculado (censo, calidad, resolución) |
| `to_vtu` | el volumen en VTK XML: celdas Lagrange (tipo 72, que ParaView dibuja curvas) o cada elemento partido en N³ hexaedros lineales. Campos por celda (`fields`, `quality=True`) y por nodo (`point_fields`) |
| `to_vtm` | multibloque: `volume.vtu` y un `.vtu` por frontera (cuadriláteros Lagrange o lineales) |
| `write_msh` | gmsh 2.2 binario en orden nativo de gmsh, con zonas y fronteras como grupos físicos (también las vacías y las interiores, que PyHOPE necesita) |

> [!NOTE]
> El caso que lo motivó: PyHOPE rechazaba el `Wind_turbine_disk_empty_g4.msh` de ANSA
> («Connectivity check failed»). `fix_order` encuentra la permutación con un acuerdo del 100 % y
> deja 0 celdas mal; tras `write_msh`, gmsh lo lee y **PyHOPE genera un `.h5` idéntico, conjunto a
> conjunto, al que genera desde el `.cgns`**.

> [!WARNING]
> Desde VTK 9.1 cambió el orden de dos aristas del hexaedro Lagrange, y al leer un `.vtu` que
> declara una versión anterior a la 2.2, VTK las vuelve a intercambiar por compatibilidad. LEGOLAS
> escribe `version="2.2"`; con otra versión, ParaView deforma las celdas.
