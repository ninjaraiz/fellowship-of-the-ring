# ARAGORN

ARAGORN (*Automated Runner for Aerodynamic and General Operational Research Numerical-solvers*)
ejecuta programas externos de terminal (gmsh, XFOIL o cualquier otro): recibe las órdenes, el
ejecutable y, opcionalmente, una función que interpreta la salida, y guarda cada resultado en la
instancia.

*El montaraz sale fuera.*

```python
from FotR import ARAGORN

runner = ARAGORN(timeout=60, max_ram_gb=8)
res = runner.run(
    script=['LOAD naca2412.dat', 'OPER', 'VISC 1e6', 'ALFA 4', '', 'QUIT'],
    program='xfoil',
    run_id='naca2412_Re1e6',
    parser=leer_polar,          # callable(stdout: str, workdir: Path) -> dict
    workdir='runs/naca2412',
)
res.success, res.elapsed, res.data
runner.get_data('naca2412_Re1e6')
print(runner.summary())
```

## Ciclo de una ejecución

1. El script se convierte en texto: `str` tal cual, `list[str]` unida por saltos de línea, `Path`
   leído del disco, o cualquier objeto con `.build_commands() -> list[str]`.
2. Se escribe en un fichero temporal dentro de `workdir` (que se crea si no existe).
3. Se lanza el programa: por defecto el script va por la entrada estándar; con `stdin_mode=False`
   se pasa como primer argumento. `extra_args` añade argumentos y `env`, variables de entorno.
4. Se aplica el parser a la salida estándar y al directorio de trabajo.
5. Se guarda un `RunResult` en `runner.outputs[run_id]` y se borra el fichero temporal.

| `RunResult` | Qué es |
|---|---|
| `run_id`, `program` | identificador y ejecutable |
| `returncode` | código de salida; `success` es `returncode == 0` |
| `stdout`, `stderr` | salidas en bruto |
| `elapsed` | segundos |
| `data` | lo que devolvió el parser; `{}` sin parser |

## Valores por defecto

Lo que no se pasa a `run` se toma de la instancia: `program` de `default_program`, `parser` de
`default_parser`, `workdir` de `default_workdir` (`.` si no se dio), `n_cpus` de `default_n_cpus` y
`max_ram_gb` del `max_ram_gb` del constructor. Sin `program` ni `default_program`, `run` lanza
`ValueError`.

```python
runner = ARAGORN(default_program='xfoil', default_parser=leer_polar, timeout=60)
runner.run(script=ordenes_a4, run_id='a4')     # xfoil, leer_polar
```

## Límites

| Límite | Cómo actúa |
|---|---|
| `timeout` (s, por defecto 120; `None` sin límite) | al superarlo se envía SIGTERM al grupo de procesos y el resultado sale con `returncode = -1` y `stderr = 'TIMEOUT after ...'` |
| `max_ram_gb` | se vigila la memoria residente del proceso y sus hijos (psutil); al superarla se mata y sale con `returncode = -9` |
| `n_cpus` (en `run`; si no, `default_n_cpus` del constructor) | fija `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` y `NUMEXPR_NUM_THREADS` del proceso; si los dos son `None`, no se tocan |

`get_available_cpus()` devuelve las CPU asignadas por Slurm (`SLURM_CPUS_PER_TASK` o
`SLURM_JOB_CPUS_PER_NODE`) y, fuera de Slurm, `os.cpu_count()`.

> [!NOTE]
> Un error del parser no interrumpe la ejecución: `data` queda como `{'parse_error': mensaje}`. Si
> el parser no devuelve un `dict`, el valor se guarda en `{'raw': ...}`. Un ejecutable que no
> existe sí lanza `FileNotFoundError`.
