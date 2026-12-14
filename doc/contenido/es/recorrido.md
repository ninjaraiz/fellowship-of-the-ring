# Recorrido: la base rans5

La base rans5 de TIFON reúne 280 soluciones RANS estacionarias de CODA alrededor de una sección
del ala del modelo SSAM-Gen5, en el plano (α, M), con dos stages por caso. Esta página la recorre
entera con cuatro personajes, uno por paso, sobre los mismos ficheros que usan las figuras 1–4 del
paper que presenta la base.

*Cuatro miembros de la Compañía, una sola base: el camino completo, sin atajos por Moria.*

| Paso | Personaje | Qué se obtiene |
|---|---|---|
| 1. Malla | [LEGOLAS](#legolas/formatos) (`read_msh22`) | grupos físicos, contorno del perfil, espesor, tamaño del dominio, celdas en los bordes |
| 2. Muestreo | [GANDALF](#gandalf/rings) (`define_cases`, Halton) | de qué tanda viene cada caso |
| 3. Convergencia | [FRODO, CODA](#frodo/coda/residuals) (residuals, `CodaLog`) | reducción de residuo de los 280 casos y criterios de parada de un caso |
| 4. Cp | [FRODO, PYLOM](#frodo/pylom/reader) | Cp en la pared en régimen subsónico, transónico y supersónico |

Los scripts del paper están en [examples/TIFON_paper](../examples/TIFON_paper/README.md): escriben
tablas de texto para los paneles de pgfplots e imprimen los números que cita el texto. Las celdas
de abajo hacen las mismas cuentas y las dibujan con el estilo de esta documentación.

> [!NOTE]
> El paso 3 mide la reducción respecto a corriente libre, no la columna `_norm` de la librería.
> En rans5 las dos difieren en un factor de 2600 a 10 000 en los casos lanzados de un tirón: ver
> [Dos normalizaciones del residuo](#frodo/coda/residuals:dos-normalizaciones-del-residuo).
