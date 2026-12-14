# CODA_SINGLE

The same files as CODA (`metadata/cases_metadata.json`, `output_<stage>_surface.vtu`, `.dat`
monitors), but **every `outputs/` folder carries its own mesh**. There is no shared `Coord`:
geometry is stored case by case, in lists aligned with `case_order`. This is the format for
mesh-convergence (GCI) studies.

| Piece | What it does |
|---|---|
| [reader](#frodo/coda_single/reader) | Builds the case table and reads one geometry per case. Inherits subsets, `load_vtu_from_stage`, `case_per_idx` and `plot_state` from `CODAReader`. |
| [sets](#frodo/coda_single/sets) | Works inside each case (`compute_var`), reduces each case to a scalar (`reduce_cases`) and exports case by case. Only `sample_on` interpolates to common points, and only on request. |
| [stats](#frodo/coda_single/stats) | Richardson extrapolation on the reduced table: observed order, infinite-mesh value and Roache's GCI. |
| [residuals](#frodo/coda_single/residuals) | The same class as CODA (`CODAResiduals`): checks that every mesh converged before computing the GCI. |

> [!NOTE]
> A GCI study does not interpolate to a common mesh by default: interpolation would erase the
> very mesh-to-mesh difference being measured.
