# HORSES3D

Soluciones del solver de alto orden HORSES3D. El reader no deduce nada de los nombres de
fichero: lee los `file_control_p<p>.control` de cada carpeta de `outputs/` y de ahí obtiene la
malla, el orden polinómico `p`, el nombre de la solución y si reinicia de otra. Los datos se
organizan por grupo y por orden `p`.

| Pieza | Qué hace |
|---|---|
| [reader](#frodo/horses3d/reader) | Descubre casos, mallas, órdenes `p` y cadenas de reinicio a partir de los `.control`. Acepta `strict=`. |
| [sets](#frodo/horses3d/sets) | Exporta las soluciones a Tecplot con `horses2plt`, el posprocesador del propio solver. |
| [residuals](#frodo/horses3d/residuals) | Lee el `.residuals` de cada solución: una fila por iteración con tiempo, coste y residuo de cada ecuación. `monitor_cases` sigue en una página web, en directo, las soluciones que corren. |

> [!WARNING]
> Las variables de `data_dict[...]['Vars'][p]` son `HorsesLazyField`, y su `load()` todavía lanza
> `NotImplementedError`: FotR solo lee la cabecera del `.hsol`. Para mirar la solución, usa
> `LEGOLAS` o exporta a Tecplot.
