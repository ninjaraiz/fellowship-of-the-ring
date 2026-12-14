# Localizar

En qué celda cae un punto, con caras curvas, y qué haría el disco actuador de HORSES3D con las
mismas estaciones.

```python
lg.locate.points([[3.66, 1.355, 0.817]])          # celda y coordenadas de referencia
lg.locate.horses3d_ad('ActuatorDef/Act_ActuatorDiskDef.dat', nranks=4)
read_actuator_points('Act_ActuatorDiskDef.dat')    # estaciones como las coloca HORSES3D
```

| Método | Qué hace |
|---|---|
| `points` | búsqueda exacta: celdas candidatas por sus centroides (árbol k-d) y sus cajas, y Newton sobre el mapeo curvo de cada hexaedro (Lagrange por sus nodos, cualquier orden); en tetraedros, coordenadas baricéntricas. Devuelve la celda, ξ ∈ [−1, 1]³, el elemento del fichero y, si el punto queda fuera, la distancia |
| `horses3d_ad` | reproduce `FindActuatorPointElementAD` de HORSES3D: cada rango MPI toma su **primer** elemento cuya forma *trilineal* contiene el punto, y solo ahí prueba la forma curva. Un punto entre la cuerda y el arco de una cara curva se pierde, y el solver se para con «Actuator disk point not found in mesh». Devuelve qué puntos se encuentran, cuáles se perderían estando dentro del fluido y el ‖ξ‖ curvo máximo de cada uno (justo por encima de 1: riesgo con otro número de rangos) |
| `read_actuator_points` | las estaciones de un `Act_ActuatorDiskDef.dat` (modelos A y B), leídas por posición como el solver: plano x = x_buje, ángulo desde +y hacia +z |

> [!NOTE]
> Validado contra `check_ad_points.py`, del que esto es la generalización a cualquier Ngeo: con el
> `.dat` de la turbina, 0 puntos perdidos con 1 y 4 rangos; con la última estación en r = 0,446,
> 48 perdidos y ‖ξ‖ máximo 1,048558 en ambos casos, número a número. La búsqueda exacta encuentra
> los 2304 puntos dentro del fluido.

> [!WARNING]
> Prismas y pirámides no se localizan todavía: un punto que solo ellos podrían contener sale como
> fuera.
