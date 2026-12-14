# Conceptos

## data_dict según el formato

`data_dict` no tiene una estructura única: **depende del formato**, y hay dos esquemas que no se
parecen. El código escrito para una base CODA no funciona tal cual sobre una base PYLOM.

### CODA y NUMPY: por grupo CAD

```text
data_dict['CADGroup_<id>'] = {
    'Coord':     coordenadas de los centroides           (n_celdas, 3)
    'NodeCoord': coordenadas nodales                     (n_nodos, 3)
    'FlCc':      condiciones de vuelo, solo design_vars  (n_casos, n_dv)
    'Conec':     conectividad
    'idx_sort':  orden de los puntos en cada caso
    'Vars':      {stage: {variable: (n_celdas, n_casos)}}
}
```

### CODA_SINGLE: una malla por caso

Las mismas claves (`Coord`, `Conec`, `Vars`…), pero como **listas por caso**, porque cada caso
tiene su malla y su número de celdas.

> [!NOTE]
> En CODA_SINGLE, `mesh` puede ser una variable de diseño numérica. La identidad de la malla no
> está en esa clave sino en `sim_metadata[caso]['mesh_info']` y en `df_state['mesh_file']`.

### HORSES3D: por grupo y orden polinómico

```text
data_dict['CADGroup_g<g>_<malla>'] = {
    'Coord':     coordenadas nodales
    'FlCc':      solo design_vars
    'Vars':      {str(p): {variable: HorsesLazyField}}
    'hsol_meta': metadatos de cabecera
}
```

Lo que hay en `Vars` no son arrays sino `HorsesLazyField`, cuyo `load()` todavía no está
implementado.

### PYLOM y NUMPYFILE: tres cubos

```text
data_dict = {
    'inputs':  {'ptos': ..., ...},
    'outputs': {...},
    'aux':     {...},
}
```

## FlCc solo lleva variables de diseño

`FlCc` contiene **solo las variables de diseño del usuario**, nunca parámetros del solver. Esa
regla permite a `merge_datasets` identificar un caso por sus condiciones físicas y no por su
posición en la tabla. Ver [FRODO](#frodo:fusionar-bases-merge-datasets).
