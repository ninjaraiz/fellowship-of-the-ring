# CODA

Base de datos de CODA con una malla común: `metadata/cases_metadata.json` describe los casos,
las variables de diseño, el formato de carpeta y el número de stages, y cada carpeta de
`outputs/<caso>/` guarda un juego de ficheros `output_<stage>_*` por stage. Es el único
formato con las cuatro piezas.

| Pieza | Qué hace |
|---|---|
| [reader](#frodo/coda/reader) | Monta la tabla de casos y lee los `.vtu` de superficie o de volumen en `data_dict`, ordenados igual en todos los casos. |
| [sets](#frodo/coda/sets) | Reordena, recorta e interpola `data_dict`, añade datos propios y exporta a tensores de entrenamiento, pyLOM, `.npy` o `.h5`. |
| [stats](#frodo/coda/stats) | Estadísticos de un stage (media, dispersión, percentiles) y diferencias entre stages, punto a punto. No lee ficheros. |
| [residuals](#frodo/coda/residuals) | Monitores `.dat` de cada stage y log de Slurm: convergencia, resumen de campaña, reinicios y seguimiento en directo. |
