# GIMLI

GIMLI (*Grouping Interface for Multivariate Learning and Inference*) hace aprendizaje no
supervisado sobre resultados CFD: agrupa puntos de una tabla por sus variables (por ejemplo, Cp y
Cf) y, si se pide, lo hace por separado en cada grupo de condiciones de vuelo. Hoy implementa
modelos de mezcla gaussiana (GMM); K-Means, DBSCAN, HDBSCAN, aglomerativo, espectral y Birch están
previstos, y la interfaz ya los admite.

*Agrupa y cuenta. Con hacha.*

## Flujo

Seis métodos públicos, encadenables (cada uno devuelve `self` salvo `summary`):

```python
from FotR import GIMLI

cluster = GIMLI(
    df,                                   # p. ej. db.df_data, tras sets.create_jset
    variables=['BoundaryValues_CoefPressure', 'BoundaryValues_CoefSkinFrictionTangential'],
    groups=['aoa', 'mach'],               # un estudio independiente por caso
    algorithm='gmm',
    cluster_range=range(1, 7),
    covariance_types=('diag', 'full'),
    output_dir='./gimli_study',
)
cluster.prepare()         # matriz de variables, división en grupos, escalado por grupo
cluster.select_model()    # barrido de número de componentes y covarianza; criterio BIC por defecto
cluster.fit()             # ajusta con el número recomendado en cada grupo
cluster.predict()         # etiquetas y probabilidades de pertenencia
cluster.summary()         # una fila por grupo con sus métricas
cluster.save()            # tablas, figuras y, opcionalmente, modelos

cluster.plot.bic(group=(2.0, 0.7))
cluster.plot.scatter(group=(2.0, 0.7))
cluster.plot.heatmap(value='recommended_n')
```

| Método | Qué hace |
|---|---|
| `prepare` | extrae las columnas de `variables`, divide por `groups` y escala **cada grupo por separado** con `scaler`. Así cada caso se normaliza con sus propias estadísticas, que es lo adecuado cuando las condiciones de vuelo cambian mucho las magnitudes |
| `select_model` | para cada grupo, barre `cluster_range` × `covariance_types` y elige según `selection` (`bic`, `aic`, `log_likelihood`, `silhouette`, `calinski_harabasz` o `davies_bouldin`) |
| `fit` | ajusta el modelo final de cada grupo; `n_clusters=` y `covariance_type=` fuerzan un valor común |
| `predict` | etiquetas duras y, si el algoritmo las da, probabilidades de pertenencia, añadidas a la tabla de trabajo |
| `summary` | por grupo: muestras, número de clusters, covarianza, recomendación y métricas (`bic`, `aic`, `silhouette`, `calinski_harabasz`, `davies_bouldin`, `log_likelihood`, `entropy`, `converged`, `iterations`) |
| `save` | escribe en `output_dir` las tablas (`tables/`), las figuras (`figures/`) y, con `save_models=True`, los modelos (`models/`, joblib) |

## Configuración inmutable

La configuración es un `ClusterConfig`, una *dataclass* congelada: `cluster.config.scaler = ...`
lanza `FrozenInstanceError`. Todo el estado calculado (`dataset`, `results`, `summary_table`) vive
en la instancia de GIMLI, nunca en la configuración. Para repetir el estudio con otros ajustes:

```python
cluster.reconfigure(scaler='robust', covariance_types=('full',))
cluster.prepare().select_model().fit().predict().summary()
```

`reconfigure` construye un `ClusterConfig` nuevo con `dataclasses.replace` y borra el estado
anterior, así que no quedan restos del primer análisis.

| Campo | Por defecto | Notas |
|---|---|---|
| `algorithm` | `'gmm'` | clave de `MODEL_REGISTRY` |
| `scaler` | `'standard'` | `'standard'`, `'robust'`, `'minmax'` o `'none'`. `'robust'` (mediana / IQR) suele ir mejor con valores extremos, como el Cp junto a una onda de choque |
| `cluster_range` | `range(2, 10)` | candidatos de `select_model` |
| `selection` | `'bic'` | métrica de selección |
| `covariance_types` | `('diag',)` | cualquier subconjunto de `full`, `tied`, `diag`, `spherical` |
| `max_iter`, `tol`, `n_init` | 500, 1e-3, 5 | del estimador |
| `random_state` | 0 | semilla de todos los estimadores |
| `n_jobs` | 1 | grupos en paralelo (joblib); −1 usa todos los núcleos |
| `save_figures`, `save_tables`, `save_models` | `True`, `True`, `False` | qué escribe `save`; si alguno es `True`, `output_dir` es obligatorio |

## Añadir un algoritmo

Basta con heredar de `BaseClusterModel` y registrarlo con `@register_model('<nombre>')`; GIMLI no
cambia. scikit-learn y seaborn se importan solo cuando un método los necesita.

> [!NOTE]
> GIMLI sustituye al antiguo `SAM.Weapons.GMM()`, un método estático que hacía todo en una sola
> llamada.
