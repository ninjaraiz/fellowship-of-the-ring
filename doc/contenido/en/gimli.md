# GIMLI

GIMLI (*Grouping Interface for Multivariate Learning and Inference*) performs unsupervised learning
on CFD results: it groups the points of a table by their variables (for example, Cp and Cf) and,
on request, does so separately for each group of flight conditions. It currently implements
Gaussian mixture models (GMM); K-Means, DBSCAN, HDBSCAN, agglomerative, spectral and Birch are
planned, and the interface already accepts them.

*Groups and counts. With an axe.*

## Workflow

Six public methods, chainable (each returns `self` except `summary`):

```python
from FotR import GIMLI

cluster = GIMLI(
    df,                                   # e.g. db.df_data, after sets.create_jset
    variables=['BoundaryValues_CoefPressure', 'BoundaryValues_CoefSkinFrictionTangential'],
    groups=['aoa', 'mach'],               # one independent study per case
    algorithm='gmm',
    cluster_range=range(1, 7),
    covariance_types=('diag', 'full'),
    output_dir='./gimli_study',
)
cluster.prepare()         # feature matrix, split into groups, per-group scaling
cluster.select_model()    # sweep of component count and covariance; BIC by default
cluster.fit()             # fits with the recommended count in each group
cluster.predict()         # labels and membership probabilities
cluster.summary()         # one row per group with its metrics
cluster.save()            # tables, figures and, optionally, models

cluster.plot.bic(group=(2.0, 0.7))
cluster.plot.scatter(group=(2.0, 0.7))
cluster.plot.heatmap(value='recommended_n')
```

| Method | What it does |
|---|---|
| `prepare` | extracts the `variables` columns, splits by `groups` and scales **each group separately** with `scaler`. Each case is normalised with its own statistics, which suits flight conditions that change magnitudes a lot |
| `select_model` | for each group, sweeps `cluster_range` × `covariance_types` and picks by `selection` (`bic`, `aic`, `log_likelihood`, `silhouette`, `calinski_harabasz` or `davies_bouldin`) |
| `fit` | fits each group's final model; `n_clusters=` and `covariance_type=` force a common value |
| `predict` | hard labels and, when the algorithm provides them, membership probabilities, added to the working table |
| `summary` | per group: samples, cluster count, covariance, recommendation and metrics (`bic`, `aic`, `silhouette`, `calinski_harabasz`, `davies_bouldin`, `log_likelihood`, `entropy`, `converged`, `iterations`) |
| `save` | writes tables (`tables/`), figures (`figures/`) and, with `save_models=True`, models (`models/`, joblib) to `output_dir` |

## Immutable configuration

The configuration is a `ClusterConfig`, a frozen dataclass: `cluster.config.scaler = ...` raises
`FrozenInstanceError`. All computed state (`dataset`, `results`, `summary_table`) lives in the GIMLI
instance, never in the configuration. To repeat the study with other settings:

```python
cluster.reconfigure(scaler='robust', covariance_types=('full',))
cluster.prepare().select_model().fit().predict().summary()
```

`reconfigure` builds a new `ClusterConfig` with `dataclasses.replace` and clears the previous state,
so nothing is left over from the first analysis.

| Field | Default | Notes |
|---|---|---|
| `algorithm` | `'gmm'` | key of `MODEL_REGISTRY` |
| `scaler` | `'standard'` | `'standard'`, `'robust'`, `'minmax'` or `'none'`. `'robust'` (median / IQR) usually works better with extreme values, such as Cp near a shock |
| `cluster_range` | `range(2, 10)` | candidates for `select_model` |
| `selection` | `'bic'` | selection metric |
| `covariance_types` | `('diag',)` | any subset of `full`, `tied`, `diag`, `spherical` |
| `max_iter`, `tol`, `n_init` | 500, 1e-3, 5 | estimator settings |
| `random_state` | 0 | seed for every estimator |
| `n_jobs` | 1 | groups in parallel (joblib); −1 uses every core |
| `save_figures`, `save_tables`, `save_models` | `True`, `True`, `False` | what `save` writes; if any is `True`, `output_dir` is required |

## Adding an algorithm

Subclass `BaseClusterModel` and register it with `@register_model('<name>')`; GIMLI does not
change. scikit-learn and seaborn are imported only when a method needs them.

> [!NOTE]
> GIMLI replaces the former `SAM.Weapons.GMM()`, a static method that did everything in one call.
