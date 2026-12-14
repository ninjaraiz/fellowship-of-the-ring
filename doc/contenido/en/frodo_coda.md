# CODA

CODA database with a shared mesh: `metadata/cases_metadata.json` describes the cases, the
design variables, the folder format and the number of stages, and every `outputs/<case>/`
folder holds one set of `output_<stage>_*` files per stage. It is the only format with all
four pieces.

| Piece | What it does |
|---|---|
| [reader](#frodo/coda/reader) | Builds the case table and reads the surface or volume `.vtu` files into `data_dict`, sorted the same way in every case. |
| [sets](#frodo/coda/sets) | Reorders, crops and interpolates `data_dict`, adds your own data and exports to training tensors, pyLOM, `.npy` or `.h5`. |
| [stats](#frodo/coda/stats) | Statistics of one stage (mean, spread, percentiles) and differences between stages, point by point. Reads no files. |
| [residuals](#frodo/coda/residuals) | `.dat` monitors of each stage and the Slurm log: convergence, campaign summary, restarts and live monitoring. |
