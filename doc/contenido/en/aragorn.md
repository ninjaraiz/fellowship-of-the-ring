# ARAGORN

ARAGORN (*Automated Runner for Aerodynamic and General Operational Research Numerical-solvers*)
runs external command-line programs (gmsh, XFOIL or any other): it takes the commands, the
executable and, optionally, a function that interprets the output, and stores each result in the
instance.

*The ranger goes outside.*

```python
from FotR import ARAGORN

runner = ARAGORN(timeout=60, max_ram_gb=8)
res = runner.run(
    script=['LOAD naca2412.dat', 'OPER', 'VISC 1e6', 'ALFA 4', '', 'QUIT'],
    program='xfoil',
    run_id='naca2412_Re1e6',
    parser=read_polar,          # callable(stdout: str, workdir: Path) -> dict
    workdir='runs/naca2412',
)
res.success, res.elapsed, res.data
runner.get_data('naca2412_Re1e6')
print(runner.summary())
```

## Life of a run

1. The script is turned into text: `str` as is, `list[str]` joined by newlines, `Path` read from
   disk, or any object with `.build_commands() -> list[str]`.
2. It is written to a temporary file inside `workdir` (created if missing).
3. The program is launched: by default the script goes through standard input; with
   `stdin_mode=False` it is passed as the first argument. `extra_args` adds arguments and `env`,
   environment variables.
4. The parser is applied to standard output and the working directory.
5. A `RunResult` is stored in `runner.outputs[run_id]` and the temporary file is deleted.

| `RunResult` | What it is |
|---|---|
| `run_id`, `program` | identifier and executable |
| `returncode` | exit code; `success` is `returncode == 0` |
| `stdout`, `stderr` | raw output |
| `elapsed` | seconds |
| `data` | what the parser returned; `{}` without a parser |

## Defaults

Whatever is not passed to `run` comes from the instance: `program` from `default_program`, `parser`
from `default_parser`, `workdir` from `default_workdir` (`.` if not given), `n_cpus` from
`default_n_cpus` and `max_ram_gb` from the constructor's `max_ram_gb`. With neither `program` nor
`default_program`, `run` raises `ValueError`.

```python
runner = ARAGORN(default_program='xfoil', default_parser=read_polar, timeout=60)
runner.run(script=commands_a4, run_id='a4')    # xfoil, read_polar
```

## Limits

| Limit | How it works |
|---|---|
| `timeout` (s, default 120; `None` for no limit) | when exceeded, SIGTERM is sent to the process group and the result has `returncode = -1` and `stderr = 'TIMEOUT after ...'` |
| `max_ram_gb` | the resident memory of the process and its children is monitored (psutil); when exceeded, it is killed and the result has `returncode = -9` |
| `n_cpus` (in `run`; otherwise the constructor's `default_n_cpus`) | sets the process's `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `NUMEXPR_NUM_THREADS`; if both are `None`, they are left alone |

`get_available_cpus()` returns the CPUs Slurm assigned (`SLURM_CPUS_PER_TASK` or
`SLURM_JOB_CPUS_PER_NODE`) and, outside Slurm, `os.cpu_count()`.

> [!NOTE]
> A parser error does not stop the run: `data` becomes `{'parse_error': message}`. If the parser
> does not return a `dict`, the value is stored as `{'raw': ...}`. A missing executable does raise
> `FileNotFoundError`.
