# HORSES3D

Solutions of the high-order solver HORSES3D. The reader infers nothing from file names: it
reads the `file_control_p<p>.control` files in every `outputs/` folder and takes from them the
mesh, the polynomial order `p`, the solution name and whether it restarts from another. Data
are organised by group and by order `p`.

| Piece | What it does |
|---|---|
| [reader](#frodo/horses3d/reader) | Discovers cases, meshes, orders `p` and restart chains from the `.control` files. Accepts `strict=`. |
| [sets](#frodo/horses3d/sets) | Exports the solutions to Tecplot with `horses2plt`, the solver's own post-processor. |
| [residuals](#frodo/horses3d/residuals) | Reads the `.residuals` file of each solution: one row per iteration with time, cost and the residual of each equation. `monitor_cases` follows the running solutions on a live web page. |

> [!WARNING]
> The variables in `data_dict[...]['Vars'][p]` are `HorsesLazyField` objects, and their `load()`
> still raises `NotImplementedError`: FotR only reads the `.hsol` header. To look at the
> solution, use `LEGOLAS` or export to Tecplot.
