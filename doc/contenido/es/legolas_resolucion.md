# Resolución

Evalúa la malla antes de lanzar una LES: tamaños, resolución efectiva DG, primera celda y un y⁺
estimado. Es diseño de malla, no posproceso: el y⁺ real sale del esfuerzo en la pared de un
`.hsol`.

```python
lg.resolution.sizes(p=3)                         # h, h_min, h_max, anisotropía, Δ = h/(p+1)
lg.resolution.wall('esphere_surface', p=3)        # primera celda, primer nodo, tamaños tangenciales
lg.resolution.yplus('esphere_surface', Re=400, p=3,
                    correlation='laminar', flow_dir=[1, 0, 0])
print(lg.resolution.report(walls='esphere_surface', p=3, Re=400, correlation='laminar'))
lg.viewer.show(fields=lg.resolution.fields(p=3, walls='esphere_surface', Re=400))
```

| Magnitud | Qué es |
|---|---|
| `h`, `h_min`, `h_max` | V^(1/3), y la menor y mayor de las tres longitudes de un hexaedro (media de sus cuatro aristas en cada dirección, siguiendo los nodos curvos). En celdas lineales, la arista más corta y la más larga |
| `delta` | h/(p+1): resolución efectiva de un elemento DG con (p+1)³ grados de libertad |
| `y1` | espesor de la celda de pared, medido sobre la normal a la pared |
| `y1_dof` | altura del primer nodo de solución: el primer punto interior de Gauss–Lobatto de orden p (0,5·y1 con p = 2; 0,276 con p = 3; 0,173 con p = 4) |
| `dt1`, `dt2` | longitudes de la cara de pared en sus dos direcciones, divididas por p+1 si se da p |
| `growth` | razón de espesores entre celdas consecutivas de la pila sobre cada cara, siguiendo caras opuestas |

## Unidades de pared estimadas

Con U = 1 y ν = L/Re, una longitud y vale y·Re·√(Cf/2)/L en unidades de pared. Cf sale de una
correlación de placa plana: turbulenta, 0,026·Re_x^(−1/7), o laminar (Blasius), 0,664·Re_x^(−1/2).
Re_x usa la distancia de cada cara al borde de ataque (la esquina más aguas arriba de la zona) si
se da `flow_dir`, y L si no.

El informe compara con los objetivos habituales de una LES con pared resuelta (Piomelli & Chasnov
1996; Georgiadis, Rizzetta & Fureby 2010): y⁺ ≤ 1, Δx⁺ entre 50 y 150 y Δz⁺ entre 15 y 40, y da el
porcentaje de caras dentro de cada rango.

> [!WARNING]
> Es una estimación para dimensionar la primera celda, no una predicción del flujo: en un punto de
> remanso o en una zona desprendida falla por construcción.

> [!NOTE]
> Esfera `my_ESPHERE_1` (v2g2, D = 1, Re = 400, laminar, p = 3): primera celda de 0,057 a 0,19 D;
> primer nodo de solución de 0,016 a 0,052 D, con y⁺ estimado de 0,86 a 5,3 (mediana 1,9). Tamaño
> tangencial entre nodos ≈ 0,03 D. Δ de 0,017 junto a la esfera a 0,65 en el contorno exterior.

`fields()` devuelve los arrays por celda listos para `lg.viewer.show(fields=...)`: tamaño,
anisotropía, Δ y, con paredes, altura de la primera celda e y⁺ estimado (NaN fuera de la pared).
