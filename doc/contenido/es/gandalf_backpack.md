# Backpack

`BaseRing.Backpack` reúne las utilidades de los rings: atmósfera ISA, viscosidad, normalización
de perfiles y consultas a Slurm.

## Dos Backpack distintos

Hay dos clases con el mismo nombre y ningún método en común:

| | `SAM.Backpack` | `BaseRing.Backpack` |
|---|---|---|
| Dónde | `characters/sam.py` | `characters/rings/base.py` |
| Qué lleva | Ficheros, patrones de nombre, mallas de PyVista, cabecera `.hsol` de HORSES3D, logs de CODA | Atmósfera ISA, viscosidad, normalización de perfiles, consultas a Slurm |
| Cómo se llega | `SAM.Backpack...` | `BaseRing.Backpack...`, nunca desde GANDALF |

`isa_atmosphere` no está en SAM, y `find_files` no está aquí.

## Cómo se llega

Solo por `BaseRing`. `GANDALF.Backpack` y `gdf.Backpack` fallan, por motivos distintos (ver
[GANDALF](#gandalf:la-excepcion-backpack)), y `BaseRing` no se exporta en `FotR/__init__.py`,
así que `from FotR import BaseRing` tampoco funciona:

```python
from FotR.characters.rings import BaseRing

T, P, rho = BaseRing.Backpack.isa_atmosphere(h=11000)
mu = BaseRing.Backpack.Sutherland_law(mu0=1.716e-5, T=T, Treference=255.55)
```

`CODARing.Backpack` también funciona, porque hereda el mismo objeto, pero `BaseRing` es donde
está definido.

> [!WARNING]
> `normalize_airfoil` puede modificar el array de entrada: `np.asarray` solo copia cuando tiene que
> cambiar el dtype. Con un array `float64` lo modifica en sitio; con uno de enteros, no. Pasa
> `coords.copy()` si necesitas conservar el original.
