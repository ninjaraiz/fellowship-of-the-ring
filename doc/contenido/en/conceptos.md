# Concepts

## data_dict by format

`data_dict` has no single structure: **it depends on the format**, and there are two layouts
that look nothing alike. Code written for a CODA database does not work as is on a PYLOM one.

### CODA and NUMPY: per CAD group

```text
data_dict['CADGroup_<id>'] = {
    'Coord':     cell-centroid coordinates               (n_cells, 3)
    'NodeCoord': nodal coordinates                       (n_nodes, 3)
    'FlCc':      flight conditions, design_vars only     (n_cases, n_dv)
    'Conec':     connectivity
    'idx_sort':  point order in each case
    'Vars':      {stage: {variable: (n_cells, n_cases)}}
}
```

### CODA_SINGLE: one mesh per case

The same keys (`Coord`, `Conec`, `Vars`…), but as **per-case lists**, because every case has
its own mesh and cell count.

> [!NOTE]
> In CODA_SINGLE, `mesh` may be a numeric design variable. The mesh identity is not in that key
> but in `sim_metadata[case]['mesh_info']` and in `df_state['mesh_file']`.

### HORSES3D: per group and polynomial order

```text
data_dict['CADGroup_g<g>_<mesh>'] = {
    'Coord':     nodal coordinates
    'FlCc':      design_vars only
    'Vars':      {str(p): {variable: HorsesLazyField}}
    'hsol_meta': header metadata
}
```

`Vars` holds `HorsesLazyField` objects rather than arrays, and their `load()` is not
implemented yet.

### PYLOM and NUMPYFILE: three buckets

```text
data_dict = {
    'inputs':  {'ptos': ..., ...},
    'outputs': {...},
    'aux':     {...},
}
```

## FlCc carries design variables only

`FlCc` holds **only the user's design variables**, never solver parameters. That rule lets
`merge_datasets` identify a case by its physical conditions rather than by its row position.
See [FRODO](#frodo:merging-databases-merge-datasets).
