"""
tests/test_sam_backpack_fixes.py
================================
``SAM.Backpack`` fixes of 30/11/2026:

* ``eval_formula`` built an environment with ``pi``/``np`` but looked names
  up in the caller's ``env``, so ``'aoa*pi/180'`` failed;
* ``read_cfd_times`` only understood CEST time stamps;
* ``FilenamePattern``: ``from_template('aoa_{}_mach_{}')`` had no slots,
  ``format`` returned a ``{}`` template unchanged, ``search`` failed on a
  full path, and ``from_files`` split decimals into two slots;
* ``create_tensors_from_h5`` expected a layout nothing writes;
* ``read_horses_hsol_header`` did not read the header.
"""

import os

import numpy as np
import pytest

from FotR import SAM
from FotR.tests.test_horses3d_hsol import write_horses_file

FP = SAM.Backpack.pattern_pocket.FilenamePattern


def test_eval_formula_knows_pi_and_np_constants():
    assert SAM.Backpack.eval_formula("aoa*pi/180", {"aoa": 180.0}, {}) == pytest.approx(np.pi)
    assert SAM.Backpack.eval_formula("np.sin(np.pi/2)", {}, {}) == pytest.approx(1.0)
    with pytest.raises(ValueError, match="Unknown name"):
        SAM.Backpack.eval_formula("beta", {"aoa": 1.0}, {})


@pytest.mark.parametrize("start, end, hours", [
    ("Mon Nov 24 10:00:00 CET 2026", "Mon Nov 24 13:30:00 CET 2026", 3.5),
    # across the end of summer time: 01:00 CEST -> 03:00 CET is 3 h
    ("Sun Oct 25 01:00:00 CEST 2026", "Sun Oct 25 03:00:00 CET 2026", 3.0),
])
def test_read_cfd_times_any_zone(tmp_path, start, end, hours):
    (tmp_path / "run-out.txt").write_text(
        f"{start}\nTimeIntegration::Iterate()  2.5 [h] (wall clock time)\n{end}\n"
    )
    info = SAM.Backpack.read_cfd_times(str(tmp_path), verbose=False)
    assert info["total_duration"].total_seconds() / 3600 == pytest.approx(hours)
    assert info["stage_total_hours"] == pytest.approx(2.5)


def test_filename_pattern_brace_template():
    p = FP.from_template("aoa_{}_mach_{}")
    assert len(p.variables) == 2
    assert p.format(3.5, 0.78) == "aoa_3.5_mach_0.78"
    assert p.match("/data/outputs/aoa_3.5_mach_0.78")
    assert p.search("/data/outputs/aoa_3.5_mach_0.78") is not None
    q = FP.from_template("aoa_{aoa:.4f}_mach_{mach:.4f}", numeric=True)
    assert q.format(aoa=1, mach=0.5) == q.format(1, 0.5) == "aoa_1.0000_mach_0.5000"
    with pytest.raises(ValueError, match="No value"):
        q.format(1)


def test_filename_pattern_from_files_keeps_decimals_whole():
    p = FP.from_files(["aoa_0.0222_mach_1.0715", "aoa_1.5935_mach_0.7492"])
    assert p.template == "aoa_<number>_mach_<number>"
    assert p.variables[0]["values"] == ["0.0222", "1.5935"]
    assert p.match("aoa_2.5_mach_0.9")
    assert FP.from_template("cylinder_p<number>.control").format(3) == "cylinder_p3.control"


def test_create_tensors_from_h5_reads_save_to_h5_files(tmp_path):
    h5py = pytest.importorskip("h5py")
    path = tmp_path / "base.h5"
    with h5py.File(path, "w") as f:
        g = f.create_group("CADGroup_3")
        g["Coord"] = np.zeros((4, 3))
        g["FlCc"] = np.ones((2, 1))
        g.create_group("Aux")["k"] = np.arange(4.0)
        s = g.create_group("Vars/1")
        s.create_group("Scalars")["p"] = np.arange(8.0).reshape(2, 4)       # (cases, pts)
        s.create_group("Vectors")["u"] = np.zeros((2, 4, 3))                # (cases, pts, dim)
    out = SAM.Backpack.create_tensors_from_h5(str(path), stage=1)["CADGroup_3"]
    assert out["Vars"]["p"].shape == (4, 2) and out["Vars"]["u"].shape == (3, 4, 2)
    assert out["Vars"]["p"][:, 1].tolist() == [4.0, 5.0, 6.0, 7.0]
    assert out["Aux"]["k"].shape == (4,) and out["flcc"].shape == (2, 1)


def test_read_horses_hsol_header(tmp_path):
    path = str(tmp_path / "s.hsol")
    q = [np.zeros((5, 3, 3, 3)) for _ in range(4)]
    write_horses_file(path, 3, q, iteration=120, time=1.5)
    h = SAM.Backpack.read_horses_hsol_header(path)
    assert (h["n_elements"], h["iteration"], h["complete"]) == (4, 120, True)
    assert h["time"] == pytest.approx(1.5) and "Mach" in h["refs"]
