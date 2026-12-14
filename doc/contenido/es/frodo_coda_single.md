# CODA_SINGLE

Los mismos ficheros que CODA (`metadata/cases_metadata.json`, `output_<stage>_surface.vtu`,
monitores `.dat`), pero **cada carpeta de `outputs/` trae su propia malla**. No hay un `Coord`
común: la geometría se guarda caso a caso, en listas alineadas con `case_order`. Es el formato
de los estudios de convergencia de malla (GCI).

| Pieza | Qué hace |
|---|---|
| [reader](#frodo/coda_single/reader) | Monta la tabla de casos y lee una geometría por caso. Hereda de `CODAReader` los subsets, `load_vtu_from_stage`, `case_per_idx` y `plot_state`. |
| [sets](#frodo/coda_single/sets) | Opera dentro de cada caso (`compute_var`), reduce cada caso a un escalar (`reduce_cases`) y exporta caso a caso. Solo `sample_on` interpola a puntos comunes, y solo si se pide. |
| [stats](#frodo/coda_single/stats) | Extrapolación de Richardson sobre la tabla reducida: orden observado, valor a malla infinita e índice GCI de Roache. |
| [residuals](#frodo/coda_single/residuals) | La misma clase que en CODA (`CODAResiduals`): comprueba que cada malla ha convergido antes de calcular el GCI. |

> [!NOTE]
> En un GCI no se interpola a una malla común por defecto: la interpolación borraría justo la
> diferencia entre mallas que se quiere medir.
