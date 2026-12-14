"""ARAGORN defaults (14/12/2026).

``ARAGORN(default_program=...)`` raised TypeError although the class
docstring and ``examples/xfoil.ipynb`` used it, and ``default_n_cpus`` was
stored but never reached the process environment.
"""

import pytest

from FotR.characters.aragorn import ARAGORN


def test_default_program_is_used(tmp_path):
    runner = ARAGORN(default_workdir=tmp_path, default_program="sh")
    res = runner.run("echo hola", run_id="r")
    assert res.success
    assert res.program == "sh"
    assert res.stdout.strip() == "hola"


def test_program_argument_wins_over_default(tmp_path):
    runner = ARAGORN(default_workdir=tmp_path, default_program="false")
    assert runner.run("echo x", program="sh", run_id="r").success


def test_no_program_at_all_is_a_clear_error(tmp_path):
    with pytest.raises(ValueError, match="default_program"):
        ARAGORN(default_workdir=tmp_path).run("echo x")


def test_default_n_cpus_reaches_the_process(tmp_path):
    runner = ARAGORN(default_workdir=tmp_path, default_program="sh",
                     default_n_cpus=3)
    out = runner.run("echo $OMP_NUM_THREADS", run_id="a").stdout.strip()
    assert out == "3"
    out = runner.run("echo $OMP_NUM_THREADS", run_id="b", n_cpus=5).stdout
    assert out.strip() == "5"


def test_no_cpu_limit_by_default(tmp_path, monkeypatch):
    monkeypatch.delenv("OMP_NUM_THREADS", raising=False)
    runner = ARAGORN(default_workdir=tmp_path, default_program="sh")
    assert runner.run("echo [$OMP_NUM_THREADS]", run_id="c").stdout.strip() == "[]"
