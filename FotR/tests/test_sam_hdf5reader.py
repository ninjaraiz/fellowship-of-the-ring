"""
tests/test_sam_hdf5reader.py
============================
``SAM.HDF5reader`` (fixes of 30/11/2026): ``labels`` lists top-level
datasets too (it kept only paths with '/'), a missing file raises
``FileNotFoundError`` from the reader itself, and text datasets come back
as ``str`` instead of failing the float32 cast.
"""

import numpy as np
import pytest

h5py = pytest.importorskip("h5py")

from FotR import SAM


@pytest.fixture
def h5file(tmp_path):
    path = tmp_path / "mesh.h5"
    with h5py.File(path, "w") as f:
        f["NodeCoords"] = np.arange(6.0).reshape(2, 3)
        f["BCNames"] = np.array([b"inlet  ", b"wall"], dtype="S7")
        f.create_group("grp")["ElemInfo"] = np.arange(4, dtype=np.int32)
    return str(path)


def test_labels_list_every_dataset(h5file):
    r = SAM.HDF5reader(h5file)
    assert sorted(r.labels) == ["BCNames", "NodeCoords", "grp/ElemInfo"]


def test_text_and_numeric_datasets(h5file):
    r = SAM.HDF5reader(h5file)
    assert r.load_to_numpy("BCNames").tolist() == ["inlet", "wall"]
    assert r.load_to_numpy("NodeCoords").dtype == np.float32
    assert r.load_to_numpy("grp/ElemInfo", dtype=None).dtype == np.int32
    with pytest.raises(TypeError, match="not numeric"):
        r.load_to_tensor("BCNames")


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError, match="File not found"):
        SAM.HDF5reader(str(tmp_path / "nope.h5"))
