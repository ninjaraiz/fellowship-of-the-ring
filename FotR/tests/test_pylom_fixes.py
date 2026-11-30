"""
tests/test_pylom_fixes.py
=========================
PYLOM fixes of 30/11/2026 (needs the real pyLOM; skipped otherwise):

* ``PYLOMSets.to_pylom_dataset`` numbered the variables' ``idim`` 0, 1, …,
  turning a case list (``aoa`` and ``mach`` both ``idim`` 0) into a grid,
  so ``mach`` vanished from ``df_state`` when the file was reopened;
* ``PYLOMReader.extract_inputs`` required ``keys_aux``;
* ``PYLOMReader.extract_outputs`` dropped the fields of earlier calls.
"""

import os

import numpy as np
import pytest

pylom = pytest.importorskip("pyLOM")
if getattr(pylom, "__file__", None) is None:        # stand-in from another test
    pytest.skip("pyLOM is not installed", allow_module_level=True)

from FotR import FRODO


@pytest.fixture
def pylom_file(tmp_path):
    from pyLOM.dataset import Dataset
    from pyLOM.partition_table import PartitionTable
    n_pts, n_cases = 6, 4
    ds = Dataset(
        xyz=np.random.default_rng(0).random((n_pts, 3)),
        ptable=PartitionTable.new(nparts=1, nelems=0, npoints=n_pts, has_master=False),
        order=np.arange(n_pts, dtype=np.int32), point=True,
        vars={"aoa": {"idim": 0, "value": np.linspace(0, 3, n_cases)},
              "mach": {"idim": 0, "value": np.linspace(0.5, 0.8, n_cases)}},
        cp={"ndim": 1, "value": np.ones((n_pts, n_cases))},
        yp={"ndim": 1, "value": np.zeros((n_pts, n_cases))},
    )
    path = str(tmp_path / "base.h5")
    ds.save(path, mode="w")
    return path


def test_round_trip_keeps_case_level_variables(pylom_file, tmp_path):
    db = FRODO(root_dir=os.path.dirname(pylom_file), format="PYLOM", file=pylom_file)
    db.extract_inputs(keys_inputs={"ptos": "xyz", "aoa": "aoa", "mach": "mach"})
    db.extract_outputs(keys_outputs={"cp": "cp"})
    db.extract_outputs(keys_outputs={"yp": "yp"})
    assert sorted(db.data_dict["outputs"]) == ["cp", "yp"]

    ds = db.sets.to_pylom_dataset()
    assert {k: v["idim"] for k, v in ds.vars.items()} == {"aoa": 0, "mach": 0}
    out = str(tmp_path / "again.h5")
    ds.save(out, mode="w")
    again = FRODO(root_dir=str(tmp_path), format="PYLOM", file=out)
    assert sorted(again.df_state.columns) == ["aoa", "mach"]
    assert len(again.df_state) == 4
