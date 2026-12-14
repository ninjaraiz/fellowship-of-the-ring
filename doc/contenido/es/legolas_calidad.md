# Calidad

Siete métricas por celda, calculadas solo con numpy la primera vez que se piden: 1,3 s para la
turbina g4 y 5 s para los 260 000 hexaedros de la esfera.

```python
print(lg.quality)                          # tabla, histogramas y avisos
lg.quality.worst('scaled_jacobian', 10)    # las peores, con su número en el fichero
lg.quality.field('jacobian_ratio')         # un valor por celda
lg.quality.issues()                        # el mismo formato que census.check()
```

| Métrica | Qué mide | Mejor | Aviso / error |
|---|---|---|---|
| `scaled_jacobian` | mínimo de det J / (‖∂ξ‖‖∂η‖‖∂ζ‖): 1 en un cubo, 0 plano, negativo si está invertida | alto | < 0,2 / ≤ 0 |
| `jacobian_ratio` | mín det J / máx det J en la celda: lo que PyHOPE imprime como «scaled Jacobian». Solo hexaedros | alto | < 0,05 / ≤ 0 |
| `aspect_ratio` | arista más larga / más corta | bajo | — (en capa límite es normal que sea muy grande) |
| `skewness` | oblicuidad equiangular de la peor cara, de 0 a 1 | bajo | > 0,95 |
| `non_orthogonality` | ángulo entre la normal de una cara interior y la recta que une los centroides | bajo | > 80° |
| `volume_ratio` | mayor salto de volumen con una vecina | bajo | > 20 |
| `volume` | volumen de la celda | — | — |

## Dónde se evalúa

En hexaedros de orden N, el jacobiano se evalúa en los (N+1)³ puntos de Gauss–Lobatto a partir
del interpolante de Lagrange por los nodos geométricos, que todos los formatos colocan
equiespaciados; con N = 1 esos puntos son las esquinas. El volumen es la cuadratura de det J en
esos puntos. En tetraedros, prismas y pirámides lineales se usan las tres aristas de cada esquina,
normalizadas para que la celda regular valga 1 (el vértice de la pirámide tiene cuatro y se
omite).

> [!NOTE]
> VTK y gmsh numeran el prisma con orientación opuesta, así que en un formato todos los prismas
> pueden salir «zurdos». Cada bloque adopta la orientación de su mayoría y solo la minoría sale
> negativa; si un bloque se gira entero, lo indica un aviso `info`. Con las mallas de TIFON
> (prismas de CODA, gmsh 2.2) ocurre siempre, y no es un error.

## Validación

- Turbina g1, g2 y g4: `jacobian_ratio` mínimo 0,46, sin celdas negativas, lo mismo que da PyHOPE
  (0,4–0,5). Las peores están en las esquinas de la malla en O alrededor del rotor (x = 3,66).
- Esfera `my_ESPHERE_1`: `jacobian_ratio` ≈ 0,074 en **todas** las celdas. La malla son tetraedros
  partidos en cuatro hexaedros, y un hexaedro cortado de un tetraedro regular da exactamente
  0,0741, con oblicuidad 1/3 y jacobiano escalado 0,707. Por eso el aviso salta en 0,05 y no en
  0,1.

En el visor, el selector de color pinta superficies y cortes por cualquiera de estas métricas, con
el rango p1–p99 por defecto para que unas pocas celdas extremas no aplasten la escala. Las diez
peores aparecen bajo la leyenda; al seleccionar una, el plano de corte se mueve hasta ella.
