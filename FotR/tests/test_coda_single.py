"""
tests/test_coda_single.py
=========================
Tests for ``CODASingleReader`` (CODA cases with one mesh per case).

Synthetic GCI-like dataset: two finished cases with *different* point
counts (the shared-mesh invariant of ``CODAReader`` must NOT apply),
one pending case, and a ``mesh_map`` in ``cases_metadata.json``.
"""

import json
import os

import numpy as np
import pandas as pd
import pytest

pyvista = pytest.importorskip("pyvista")

from FotR import FRODO


def _write_monitor(path, columns, n_rows=4, start=10.0):
    header = " ".join(f'"{c}"' for c in columns)
    with open(path, "w") as fh:
        fh.write("# CODA monitor file\n")
        fh.write(header + "\n")
        for i in range(n_rows):
            vals = [start / (i + 1)] * (len(columns) - 1)
            fh.write(" ".join([str(i)] + [str(v) for v in vals]) + "\n")


def _write_case(root, folder, n_cells, with_outputs=True):
    case_path = os.path.join(root, folder)
    os.makedirs(case_path, exist_ok=True)
    # 1-D row of quad cells with n_cells cells -> distinct point counts.
    nx = n_cells
    x = np.arange(nx + 1, dtype=float)
    y = np.array([0.0, 1.0])
    xx, yy = np.meshgrid(x, y)
    points = np.column_stack(
        [xx.ravel(), yy.ravel(), np.zeros_like(xx.ravel())]
    )
    cells = []
    celltypes = []
    for i in range(nx):
        a, b = i, i + 1
        cells.extend([4, a, b, b + nx + 1, a + nx + 1])
        celltypes.append(pyvista.CellType.QUAD)
    grid = pyvista.UnstructuredGrid(
        np.array(cells), np.array(celltypes), points
    )
    npts = grid.n_cells
    grid.cell_data["CADGroupID"] = np.full(npts, 3, dtype=int)
    grid.cell_data["GlobalNumber"] = np.arange(npts)
    grid.cell_data["Pressure"] = np.linspace(0.0, 1.0, npts)
    if with_outputs:
        grid.save(os.path.join(case_path, "output_0_surface.vtu"))
        cols = ["Time", "DensityResidual"]
        _write_monitor(
            os.path.join(
                case_path, "output_0__monitors_TimeIntegration.dat"
            ),
            ["Iteration"] + cols,
        )
        _write_monitor(
            os.path.join(
                case_path,
                "output_0__monitors_stage0InitialResidual.dat",
            ),
            ["Iteration"] + cols,
        )
        with open(
            os.path.join(case_path, "output_0__monitors_CFLRamp.dat"), "w"
        ) as fh:
            fh.write("# CODA monitor file\n")
            fh.write('"Iteration" "SERReferenceDensityResidual"\n')
            fh.write("0 1.0\n")
    mesh_name = f"{folder}.msh"
    open(os.path.join(case_path, mesh_name), "w").close()
    return mesh_name


@pytest.fixture
def gci_root(tmp_path):
    root = tmp_path / "gci"
    out = root / "outputs"
    out.mkdir(parents=True)
    (root / "metadata").mkdir()
    folders = ["f0.8", "f1", "f2"]
    meshes = {}
    cells = {"f0.8": 2, "f1": 4, "f2": 3}
    for folder in folders:
        mesh_name = _write_case(
            str(out), folder, cells[folder],
            with_outputs=(folder != "f0.8"),
        )
        meshes[folder] = str(out / folder / mesh_name)
    cm = {
        "root_dir": str(root),
        "eq_type": "rans",
        "folder_fmt": "f{mesh:g}",
        "design_vars": ["aoa", "mach", "mesh"],
        "num_stages": 1,
        "df_cases": {
            "aoa": [1.0, 1.0, 1.0],
            "mach": [0.8, 0.8, 0.8],
            "mesh": [0.8, 1.0, 2.0],
            "folder": ["f0.8", "f1", "f2"],
        },
        "mesh_map": meshes,
    }
    with open(root / "metadata" / "cases_metadata.json", "w") as fh:
        json.dump(cm, fh)
    return str(root)


def test_parse_joins_by_folder_and_records_mesh(gci_root):
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    assert set(db.sim_metadata) == {"f0.8", "f1", "f2"}
    # Mesh identity lives under 'mesh_info': 'mesh' itself is a design var.
    assert db.sim_metadata["f1"]["mesh_info"]["file"] == "f1.msh"
    assert db.sim_metadata["f1"]["mesh"] == 1.0
    row = db.df_state.loc[db.df_state["folder"] == "f2"].iloc[0]
    assert row["mesh"] == 2.0 and row["stage"] == 1
    row_pending = db.df_state.loc[db.df_state["folder"] == "f0.8"].iloc[0]
    assert row_pending["stage"] == 0
    row_done = db.df_state.loc[db.df_state["folder"] == "f1"].iloc[0]
    assert row_done["stage"] == 1


def test_parse_requires_df_cases(tmp_path):
    root = tmp_path / "empty"
    (root / "outputs" / "f1").mkdir(parents=True)
    from FotR.characters.readers.coda_single import CODASingleReader

    reader = CODASingleReader.__new__(CODASingleReader)
    from FotR.characters.readers.base import BaseReader

    BaseReader.__init__(reader, root_dir=str(root))
    reader.metadata = {}
    reader.output_dir = str(root / "outputs")
    reader.subsets = {}
    with pytest.raises(RuntimeError, match="df_cases"):
        reader.parse_simulation_dirs()


def test_extract_inputs_keeps_per_case_geometry(gci_root):
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1, 2])
    grp = db.data_dict["CADGroup_3"]
    assert grp["case_order"] == ["f1", "f2"]
    assert [c.shape[0] for c in grp["Coord"]] == [4, 3]
    assert grp["FlCc"].tolist() == [[1.0, 0.8, 1.0], [1.0, 0.8, 2.0]]
    assert grp["mesh_files"] == ["f1.msh", "f2.msh"]
    # No shared-mesh invariant: distinct point counts coexist.
    assert len(grp["idx_sort"]) == 2


def test_extract_outputs_vars_are_per_case_lists(gci_root):
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1, 2])
    db.extract_outputs(
        stage=0, id_groups=(3,), cases_idx=[1, 2],
        var_name_excluded=["GlobalNumber", "CADGroupID"],
    )
    var = db.data_dict["CADGroup_3"]["Vars"]["0"]["Pressure"]
    assert [a.shape for a in var] == [(4,), (3,)]


def test_extract_outputs_accepts_a_subset_of_the_extracted_cases(gci_root):
    """A narrower selection is allowed and stays aligned with case_order.

    ``extract_outputs`` used to demand that the selection match
    ``extract_inputs`` exactly. That is unworkable while a study is still
    running (cases get skipped for lack of stages), so a subset is now
    accepted: the stored lists keep one entry per ``case_order`` case and
    the ones left out hold ``None``.
    """
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1, 2])
    db.extract_outputs(
        stage=0, id_groups=(3,), cases_idx=[1],
        var_name_excluded=["GlobalNumber", "CADGroupID"],
    )
    grp = db.data_dict["CADGroup_3"]
    var = grp["Vars"]["0"]["Pressure"]
    assert len(var) == len(grp["case_order"]) == 2
    assert var[0].shape == (4,)     # f1, the one requested
    assert var[1] is None           # f2, left out of this call


def test_extract_outputs_accumulates_across_calls(gci_root):
    """Reading one case at a time must not discard the previous ones."""
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1, 2])
    for case in ([1], [2]):
        db.extract_outputs(
            stage=0, id_groups=(3,), cases_idx=case,
            var_name_excluded=["GlobalNumber", "CADGroupID"],
        )
    var = db.data_dict["CADGroup_3"]["Vars"]["0"]["Pressure"]
    assert [None if a is None else a.shape for a in var] == [(4,), (3,)]


def test_extract_outputs_rejects_a_selection_outside_the_group(gci_root):
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1])
    with pytest.raises(ValueError, match="none of the requested cases"):
        db.extract_outputs(stage=0, id_groups=(3,), cases_idx=[2])


def test_extract_outputs_rejects_an_unavailable_stage(gci_root):
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1, 2])
    with pytest.raises(ValueError, match="stage 7 is not available"):
        db.extract_outputs(stage=7, id_groups=(3,), cases_idx=[1, 2])


def test_residuals_reuse_coda_class(gci_root):
    from FotR.characters.residuals.coda import CODAResiduals

    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    assert isinstance(db.residuals, CODAResiduals)
    df = db.residuals.get_all_final_residuals(
        stage=[0], load_in_metadata=False
    )
    assert len(df) == 2


def test_subsets_over_mesh_cases(gci_root):
    db = FRODO(root_dir=gci_root, format="CODA_SINGLE", initial_parse=True)
    db.define_subset(name="fine", cases_idx=[1, 2])
    db.extract_inputs(id_groups=(3,), subset="fine")
    assert db.data_dict["CADGroup_3"]["case_order"] == ["f1", "f2"]


# =========================================================================
# Regression fixtures/tests for the CODA_SINGLE audit
#
# The fixture above deliberately keeps the historical layout (mesh inside
# the case folder, one stage, folder names that sort the same numerically
# and lexicographically). The ones below reproduce what CODASingleRing
# actually writes, which is where the bugs lived.
# =========================================================================


def _write_stage(case_path, stage, grid):
    """Write one stage's surface .vtu plus its residual monitors."""
    grid.save(os.path.join(case_path, f"output_{stage}_surface.vtu"))
    cols = ["Time", "DensityResidual"]
    _write_monitor(
        os.path.join(
            case_path, f"output_{stage}__monitors_TimeIntegration.dat"
        ),
        ["Iteration"] + cols,
    )
    _write_monitor(
        os.path.join(
            case_path,
            f"output_{stage}__monitors_stage{stage}InitialResidual.dat",
        ),
        ["Iteration"] + cols,
    )
    with open(
        os.path.join(case_path, f"output_{stage}__monitors_CFLRamp.dat"), "w"
    ) as fh:
        fh.write("# CODA monitor file\n")
        fh.write('"Iteration" "SERReferenceDensityResidual"\n')
        fh.write("0 1.0\n")


def _quad_row_grid(n_cells):
    """A 1-D row of *n_cells* quads, tagged as CADGroupID 3."""
    x = np.arange(n_cells + 1, dtype=float)
    y = np.array([0.0, 1.0])
    xx, yy = np.meshgrid(x, y)
    points = np.column_stack(
        [xx.ravel(), yy.ravel(), np.zeros_like(xx.ravel())]
    )
    cells, celltypes = [], []
    for i in range(n_cells):
        a, b = i, i + 1
        cells.extend([4, a, b, b + n_cells + 1, a + n_cells + 1])
        celltypes.append(pyvista.CellType.QUAD)
    grid = pyvista.UnstructuredGrid(
        np.array(cells), np.array(celltypes), points
    )
    grid.cell_data["CADGroupID"] = np.full(grid.n_cells, 3, dtype=int)
    grid.cell_data["Pressure"] = np.linspace(0.0, 1.0, grid.n_cells)
    return grid


@pytest.fixture
def gci_running(tmp_path):
    """GCI-like root as CODASingleRing writes it, with a study in progress.

    * meshes live in a shared ``meshes/`` directory, **outside** the case
      folders, and ``mesh_map`` points there (so the fallback that scans
      the case folder cannot silently stand in for it);
    * ``f10`` sorts before ``f2`` lexicographically but after it
      numerically, which is what desynchronised ``df_state``;
    * ``num_stages=2`` and ``f10`` has only stage 0 written.
    """
    root = tmp_path / "gci_running"
    out = root / "outputs"
    out.mkdir(parents=True)
    (root / "metadata").mkdir()
    mesh_dir = root / "meshes"
    mesh_dir.mkdir()

    folders = ["f0.8", "f1", "f2", "f10"]
    cells = {"f0.8": 6, "f1": 5, "f2": 4, "f10": 2}
    stages = {"f0.8": [0, 1], "f1": [0, 1], "f2": [0, 1], "f10": [0]}

    mesh_map = {}
    for folder in folders:
        case_path = out / folder
        case_path.mkdir()
        grid = _quad_row_grid(cells[folder])
        for stage in stages[folder]:
            _write_stage(str(case_path), stage, grid)
        mesh_file = mesh_dir / f"mesh_{folder}.msh"
        mesh_file.write_text("")
        mesh_map[folder] = str(mesh_file)

    cm = {
        "root_dir": str(root),
        "eq_type": "rans",
        "folder_fmt": "f{mesh:g}",
        "design_vars": ["aoa", "mach", "mesh"],
        "num_stages": 2,
        "df_cases": {
            "aoa": [1.0, 1.0, 1.0, 1.0],
            "mach": [0.8, 0.8, 0.8, 0.8],
            "mesh": [0.8, 1.0, 2.0, 10.0],
            "folder": folders,
        },
        "mesh_map": mesh_map,
    }
    with open(root / "metadata" / "cases_metadata.json", "w") as fh:
        json.dump(cm, fh)
    return str(root)


def test_mesh_map_is_loaded_and_used(gci_running):
    """The declared mesh_map must reach the reader and win over scanning.

    ``CODAReader.__init__`` keeps only four keys of the JSON, and
    ``CODASingleReader`` did not extend it, so ``mesh_map`` was always
    empty and every case fell back to scanning its own folder.
    """
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    assert db.reader.metadata["mesh_map"], "mesh_map never reached the reader"

    info = db.sim_metadata["f2"]["mesh_info"]
    assert info["source"] == "mesh_map"
    assert info["file"] == "mesh_f2.msh"
    # Resolved outside outputs/, where no scan of the case folder could
    # have found it.
    assert "meshes" in info["abspath"]
    assert os.path.isfile(info["abspath"])


def test_mesh_map_keys_in_another_form_are_joined_by_value(gci_running):
    """Keys such as 'f10.0' / 'f1.0' (another format spec than the folders
    'f10' / 'f1') used to miss and fall back to scanning the case folder."""
    meta = os.path.join(gci_running, "metadata", "cases_metadata.json")
    with open(meta) as fh:
        cm = json.load(fh)
    cm["mesh_map"] = {
        ("f10.0" if k == "f10" else "f1.0" if k == "f1" else k): v
        for k, v in cm["mesh_map"].items()
    }
    with open(meta, "w") as fh:
        json.dump(cm, fh)
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    for folder in ("f1", "f10"):
        info = db.sim_metadata[folder]["mesh_info"]
        assert info["source"] == "mesh_map", folder
        assert info["file"] == f"mesh_{folder}.msh"


def test_mesh_map_falls_back_to_the_local_copy(gci_running):
    """A declared mesh that moved is recovered from the case folder."""
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    declared = db.reader.metadata["mesh_map"]["f2"]
    os.remove(declared)
    local = os.path.join(
        gci_running, "outputs", "f2", os.path.basename(declared)
    )
    open(local, "w").close()

    db.reader.parse_simulation_dirs()
    info = db.reader.sim_metadata["f2"]["mesh_info"]
    assert info["source"] == "mesh_map_local_copy"
    assert os.path.samefile(info["abspath"], local)


def test_df_state_is_ordered_by_case_idx(gci_running):
    """Row position and case_idx must agree.

    Folders are discovered lexicographically ('f10' < 'f2'), which does
    not match df_cases order. Leaving df_state in that order made every
    consumer that indexes it positionally read the wrong case.
    """
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    assert db.df_state["case_idx"].tolist() == [0, 1, 2, 3]
    assert db.df_state["folder"].tolist() == ["f0.8", "f1", "f2", "f10"]
    for pos, case_idx in enumerate(db.df_state["case_idx"]):
        assert db.reader.case_per_idx(int(case_idx)) == (
            db.df_state["folder"].iloc[pos]
        )


def test_unfinished_case_is_extracted_from_the_stages_it_has(gci_running):
    """A case with fewer stages than num_stages still yields its geometry."""
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    grp = db.data_dict["CADGroup_3"]

    assert grp["case_order"] == ["f0.8", "f1", "f2", "f10"]
    assert grp["stages_available"] == [[0, 1], [0, 1], [0, 1], [0]]
    assert [c.shape[0] for c in grp["Coord"]] == [6, 5, 4, 2]
    assert db.reader.skipped_cases["CADGroup_3"] == []


def test_extract_outputs_marks_cases_without_the_stage(gci_running):
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    db.extract_outputs(
        stage=1, id_groups=(3,), cases_idx="all",
        var_name_excluded=["CADGroupID"],
    )
    var = db.data_dict["CADGroup_3"]["Vars"]["1"]["Pressure"]
    # f10 has no stage 1 -> None, and the list still tracks case_order.
    assert [None if a is None else a.shape[0] for a in var] == [6, 5, 4, None]


def test_extract_inputs_is_atomic_per_case(gci_running, monkeypatch):
    """A case failing mid-way must leave no partial geometry behind.

    Geometry used to be appended at stage 0 while case_order/FlCc were
    only appended after every stage had been read, so a failure at
    stage > 0 shifted every geometry list by one case.
    """
    from FotR.characters.readers.coda_single import CODASingleReader

    original = CODASingleReader.load_vtu_from_stage

    def flaky(self, case_name, stage, vtu_type="surface", verbose=False):
        if case_name == "f1" and stage == 1:
            raise RuntimeError("simulated mid-case failure")
        return original(self, case_name, stage, vtu_type, verbose)

    monkeypatch.setattr(CODASingleReader, "load_vtu_from_stage", flaky)

    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    with pytest.warns(UserWarning, match="simulated mid-case failure"):
        db.extract_inputs(id_groups=(3,), cases_idx="all")
    grp = db.data_dict["CADGroup_3"]

    assert grp["case_order"] == ["f0.8", "f2", "f10"]
    assert grp["FlCc"][:, 2].tolist() == [0.8, 2.0, 10.0]
    for key in ("Coord", "NodeCoord", "Conec", "eltype", "cellOrder",
                "pointOrder", "idx_sort", "mesh_files", "stages_available"):
        assert len(grp[key]) == 3, key
    # Geometry belongs to the surviving cases, not shifted by one.
    assert [c.shape[0] for c in grp["Coord"]] == [6, 4, 2]
    assert [c for c, _ in db.reader.skipped_cases["CADGroup_3"]] == ["f1"]


def test_extract_inputs_does_not_wipe_previously_read_vars(gci_running):
    db = FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    db.extract_outputs(stage=0, id_groups=(3,), cases_idx="all")
    assert list(db.data_dict["CADGroup_3"]["Vars"]) == ["0"]

    db.extract_inputs(id_groups=(3,), cases_idx="all")
    assert list(db.data_dict["CADGroup_3"]["Vars"]) == ["0"]


def test_stale_folder_column_is_recovered_from_folder_fmt(gci_running):
    """A 'folder' column that no longer matches the directories must join.

    The ring writes the column once; regenerating the study with a
    different format spec leaves names like 'f1.0' for a directory
    actually called 'f1'. ``folder_fmt`` plus the design variables rebuild
    the real name, so the join stays exact — this is not fuzzy numeric
    matching, it is the same format string the ring used.
    """
    def mutate(cm):
        # 'f1' on disk, 'f1.0' in the metadata (what '{mesh}' would give
        # instead of '{mesh:g}').
        cm["df_cases"]["folder"] = ["f0.8", "f1.0", "f2", "f10"]
    _rewrite_metadata(gci_running, mutate)

    with pytest.warns(UserWarning, match="folder_fmt"):
        db = FRODO(
            root_dir=gci_running, format="CODA_SINGLE", initial_parse=True
        )

    # Every case joined, and the column was repaired in memory.
    assert db.df_state["case_idx"].tolist() == [0, 1, 2, 3]
    assert db.df_state["folder"].tolist() == ["f0.8", "f1", "f2", "f10"]
    assert db.sim_metadata["f1"]["mesh"] == 1.0


def test_unjoinable_folder_does_not_break_final_residuals(gci_running):
    """An orphan folder must be reported, not crash the aggregation.

    Its row carries no design-variable values, so it is narrower than the
    rest and the closing ``np.vstack`` used to die with an opaque numpy
    shape error instead of naming the folder.
    """
    # A directory nobody declared: it matches folder_fmt's pattern (so the
    # residuals loop picks it up) but no df_cases row produces that name,
    # which is exactly the orphan case.
    os.mkdir(os.path.join(gci_running, "outputs", "f99"))

    with pytest.warns(UserWarning, match="no matching row"):
        db = FRODO(
            root_dir=gci_running, format="CODA_SINGLE", initial_parse=True
        )
    assert "f99" in db.sim_metadata

    with pytest.warns(UserWarning, match="df_cases"):
        table = db.residuals.get_all_final_residuals(
            stage=[0], only_finished=False, load_in_metadata=False,
        )
    # The four declared cases survive; the orphan is reported, not fatal.
    assert len(table) == 4
    assert "mesh" in table.columns


def _rewrite_metadata(root, mutate):
    path = os.path.join(root, "metadata", "cases_metadata.json")
    with open(path) as fh:
        cm = json.load(fh)
    mutate(cm)
    with open(path, "w") as fh:
        json.dump(cm, fh)


def test_ragged_bookkeeping_column_is_dropped_with_a_warning(gci_running):
    """Adding a case can leave 'exist' one entry short; that must not block.

    ``pd.DataFrame.from_dict`` raises an opaque ``ValueError: All arrays
    must be of the same length`` from inside pandas, which the JSON guard
    does not catch. Bookkeeping columns are dropped instead.
    """
    def mutate(cm):
        cm["df_cases"]["exist"] = [False, False, False]   # 3 vs 4 cases
    _rewrite_metadata(gci_running, mutate)

    with pytest.warns(UserWarning, match="ragged column"):
        db = FRODO(
            root_dir=gci_running, format="CODA_SINGLE", initial_parse=True
        )
    assert "exist" not in db.reader.metadata["df_cases"].columns
    assert db.df_state["folder"].tolist() == ["f0.8", "f1", "f2", "f10"]


def test_ragged_identity_column_is_rejected(gci_running):
    """A short design-var column compromises identity, so it must raise."""
    def mutate(cm):
        cm["df_cases"]["mesh"] = [0.8, 1.0, 2.0]          # 3 vs 4 cases
    _rewrite_metadata(gci_running, mutate)

    with pytest.raises(ValueError, match="case-identity column"):
        FRODO(root_dir=gci_running, format="CODA_SINGLE", initial_parse=True)


@pytest.fixture
def mixed_cell_root(tmp_path):
    """One case whose CAD group mixes triangles and quads.

    ``SAM.Backpack.get_unified_connectivity`` groups cells by element
    type, so masking its output with a mask built in original cell order
    picked the wrong rows on any mixed-type mesh.
    """
    root = tmp_path / "mixed"
    out = root / "outputs"
    (out / "f1").mkdir(parents=True)
    (root / "metadata").mkdir()

    # 3x3 node grid.
    xx, yy = np.meshgrid(np.arange(3.0), np.arange(3.0))
    points = np.column_stack(
        [xx.ravel(), yy.ravel(), np.zeros(9)]
    )
    cells = [
        4, 0, 1, 4, 3,      # quad
        4, 1, 2, 5, 4,      # quad
        3, 3, 4, 6,         # tri
        3, 4, 7, 6,         # tri
        3, 4, 5, 7,         # tri
        3, 5, 8, 7,         # tri
    ]
    celltypes = [
        pyvista.CellType.QUAD, pyvista.CellType.QUAD,
        pyvista.CellType.TRIANGLE, pyvista.CellType.TRIANGLE,
        pyvista.CellType.TRIANGLE, pyvista.CellType.TRIANGLE,
    ]
    grid = pyvista.UnstructuredGrid(
        np.array(cells), np.array(celltypes), points
    )
    # Interleave the groups so the mask is neither contiguous nor aligned
    # with the type grouping.
    grid.cell_data["CADGroupID"] = np.array([3, 7, 3, 3, 7, 3], dtype=int)
    grid.cell_data["Pressure"] = np.arange(6, dtype=float)
    _write_stage(str(out / "f1"), 0, grid)

    cm = {
        "eq_type": "rans",
        "folder_fmt": "f{mesh:g}",
        "design_vars": ["mesh"],
        "num_stages": 1,
        "df_cases": {"mesh": [1.0], "folder": ["f1"]},
        "mesh_map": {},
    }
    with open(root / "metadata" / "cases_metadata.json", "w") as fh:
        json.dump(cm, fh)
    return str(root)


def test_connectivity_is_consistent_with_the_stored_geometry(mixed_cell_root):
    """Conec must index NodeCoord and describe the right cells.

    Reconstructing each cell's centroid from Conec + NodeCoord has to
    reproduce Coord exactly. That catches all three historical defects at
    once: connectivity taken from the full mesh instead of the extracted
    subset, rows reordered by element type, and node ids not remapped
    through the sort permutation.
    """
    db = FRODO(
        root_dir=mixed_cell_root, format="CODA_SINGLE", initial_parse=True
    )
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    grp = db.data_dict["CADGroup_3"]

    conec = grp["Conec"][0]
    nodes = grp["NodeCoord"][0]
    coord = grp["Coord"][0]

    assert conec.shape[0] == coord.shape[0] == 4     # the 4 group-3 cells
    assert conec.max() < nodes.shape[0]

    padding = conec < 0
    gathered = nodes[np.where(padding, 0, conec)]
    weights = (~padding).astype(float)[:, :, None]
    centroids = (gathered * weights).sum(axis=1) / weights.sum(axis=1)
    assert np.allclose(centroids, coord, atol=1e-12)

    # eltype follows the same permutation as Coord/Conec: the group holds
    # one quad and three triangles, and the padding says which is which.
    n_nodes_per_cell = (~padding).sum(axis=1)
    expected = np.where(
        grp["eltype"][0] == int(pyvista.CellType.QUAD), 4, 3
    )
    assert np.array_equal(n_nodes_per_cell, expected)


def _centroids_from_conec(conec, nodes):
    padding = conec < 0
    gathered = nodes[np.where(padding, 0, conec)]
    weights = (~padding).astype(float)[:, :, None]
    return (gathered * weights).sum(axis=1) / weights.sum(axis=1)


def test_coda_connectivity_is_consistent_with_the_stored_geometry(
    mixed_cell_root,
):
    """Same contract for ``format='CODA'``, which stores one geometry.

    CODAReader used ``get_unified_connectivity(mesh)[mask]``: rows grouped
    by element type and node ids into the full mesh, so Conec did not
    describe Coord and could index past NodeCoord.
    """
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    grp = db.data_dict["CADGroup_3"]

    conec, nodes, coord = grp["Conec"], grp["NodeCoord"], grp["Coord"]
    assert conec.shape[0] == coord.shape[0] == 4
    assert conec.max() < nodes.shape[0]
    assert np.allclose(_centroids_from_conec(conec, nodes), coord, atol=1e-12)

    n_nodes_per_cell = (conec >= 0).sum(axis=1)
    expected = np.where(grp["eltype"] == int(pyvista.CellType.QUAD), 4, 3)
    assert np.array_equal(n_nodes_per_cell, expected)


def test_coda_crop_bounding_box_keeps_padding_and_geometry(mixed_cell_root):
    """The cropped group must stay self-consistent, padding included.

    ``node_map[conec]`` turned the ``-1`` padding into ``node_map[-1]``,
    i.e. a real node id whenever the last node survived the crop.
    """
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    db.sets.crop_bounding_box(
        id_group="3", bbox=[[0.0, 2.0], [0.0, 2.0], [-1.0, 1.0]],
        new_group_suffix="_all",
    )
    db.sets.crop_bounding_box(
        id_group="3", bbox=[[0.6, 2.0], [0.0, 2.0], [-1.0, 1.0]],
        new_group_suffix="_right",
    )
    for suffix, n_cells in (("_all", 4), ("_right", 2)):
        grp = db.data_dict[f"CADGroup_3{suffix}"]
        conec, nodes = grp["Conec"], grp["NodeCoord"]
        assert conec.shape[0] == n_cells
        assert conec.min() >= -1 and conec.max() < nodes.shape[0]
        assert np.allclose(
            _centroids_from_conec(conec, nodes), grp["Coord"], atol=1e-12
        )
        assert np.array_equal(
            (conec >= 0).sum(axis=1),
            np.where(grp["eltype"] == int(pyvista.CellType.QUAD), 4, 3),
        )


def test_coda_change_order_coord_keeps_the_group_consistent(mixed_cell_root):
    """Reordering must move every cell/node-aligned array together.

    It used to permute NodeCoord without renumbering the node ids in
    Conec, leave Aux in the old order, and reject ndarray permutations.
    """
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    db.extract_outputs(stage=0, id_groups=(3,))
    grp = db.data_dict["CADGroup_3"]
    db.sets.add_to_data_dict(arr=grp["Coord"][:, 0].copy(), id_group="3",
                             array_name="x")
    pressure_at = {
        tuple(c): p for c, p in zip(grp["Coord"], grp["Vars"]["0"]["Pressure"][:, 0])
    }

    rng = np.random.default_rng(0)
    perm_cells = rng.permutation(grp["Coord"].shape[0])
    perm_nodes = rng.permutation(grp["NodeCoord"].shape[0])
    db.sets.change_order_coord("3", perm_cells, new_nodes_order=perm_nodes)
    db.sets.change_order_coord("3", "centroid")

    grp = db.data_dict["CADGroup_3"]
    conec, nodes, coord = grp["Conec"], grp["NodeCoord"], grp["Coord"]
    assert np.allclose(_centroids_from_conec(conec, nodes), coord, atol=1e-12)
    assert np.array_equal(
        (conec >= 0).sum(axis=1),
        np.where(grp["eltype"] == int(pyvista.CellType.QUAD), 4, 3),
    )
    assert np.array_equal(grp["Aux"]["x"], coord[:, 0])
    assert [pressure_at[tuple(c)] for c in coord] == list(
        grp["Vars"]["0"]["Pressure"][:, 0]
    )

    with pytest.raises(ValueError, match="permutation"):
        db.sets.change_order_coord("3", [0, 0, 1, 2], new_nodes_order=perm_nodes)


def test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again(
    mixed_cell_root, tmp_path,
):
    """CODA -> .npy -> NUMPY -> .npy -> NUMPY keeps one consistent group.

    save_to_npy used to drop NodeCoord/idx_sort_nodes/pointOrder, write
    eltype/cellOrder per case and keep a single idx_sort stage under the
    original stage key, so a NUMPY base could not be saved again, cropped,
    reordered or exported to pyLOM.
    """
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    db.extract_outputs(stage=0, id_groups=(3,))
    src = db.data_dict["CADGroup_3"]
    first = str(tmp_path / "first")
    db.sets.save_to_npy(stage="all", id_group="3", filepath=first)

    npy = FRODO(root_dir=str(tmp_path), format="NUMPY", file=first + ".npy")
    assert npy.reader.metadata["design_vars"] == ["dv_0"]
    npy.extract_inputs(id_groups="3")
    npy.extract_outputs(stage=0, id_groups="3")
    grp = npy.data_dict["CADGroup_3"]
    for k in ("Coord", "NodeCoord", "Conec", "eltype", "cellOrder",
              "pointOrder", "idx_sort", "idx_sort_nodes"):
        assert np.array_equal(grp[k], src[k]), k
    assert np.array_equal(
        grp["Vars"]["0"]["Pressure"], src["Vars"]["0"]["Pressure"]
    )

    second = str(tmp_path / "second")
    npy.sets.save_to_npy(stage=0, id_group="3", filepath=second)
    again = FRODO(root_dir=str(tmp_path), format="NUMPY", file=second + ".npy")
    again.extract_inputs(id_groups="3")
    g2 = again.data_dict["CADGroup_3"]
    assert np.array_equal(g2["Conec"], src["Conec"])

    npy.sets.change_order_coord("3", "centroid")
    npy.sets.crop_bounding_box(
        id_group="3", bbox=[[0.6, 2.0], [0.0, 2.0], [-1.0, 1.0]],
        new_group_suffix="_right",
    )
    for key in ("CADGroup_3", "CADGroup_3_right"):
        g = npy.data_dict[key]
        assert np.allclose(
            _centroids_from_conec(g["Conec"], g["NodeCoord"]), g["Coord"]
        )


def test_numpy_reader_reads_the_old_save_to_npy_layout(tmp_path):
    """Old files: eltype/cellOrder per case and no node geometry."""
    n_cases, n_points = 3, 4
    old = {"CADGroup_3": {
        "Coord": np.arange(12, dtype=float).reshape(n_points, 3),
        "FlCc": np.arange(n_cases, dtype=float)[:, None],
        "idx_sort": np.tile(np.arange(n_points), (1, n_cases, 1)),
        "Conec": np.zeros((n_points, 4), dtype=int),
        "eltype": np.full((n_cases, n_points), 9),
        "cellOrder": np.tile(np.arange(n_points)[::-1], (n_cases, 1)),
        "Vars": {"1": {"Pressure": np.ones((n_cases, n_points))}},
    }}
    path = str(tmp_path / "old.npy")
    np.save(path, old, allow_pickle=True)

    npy = FRODO(root_dir=str(tmp_path), format="NUMPY", file=path)
    npy.extract_inputs(id_groups="3", cases_idx=[0, 2])
    grp = npy.data_dict["CADGroup_3"]
    assert grp["eltype"].tolist() == [9] * n_points
    assert grp["cellOrder"].tolist() == list(range(n_points))
    npy.extract_outputs(stage=1, id_groups="3")
    npy.sets.crop_bounding_box(
        id_group="3", bbox=[[0.0, 4.0], [0.0, 20.0], [0.0, 20.0]],
        new_group_suffix="_c",
    )
    assert npy.data_dict["CADGroup_3_c"]["Coord"].shape[0] == 2
    npy.sets.save_to_npy(stage=1, id_group="3", filepath=str(tmp_path / "new"))


def test_coda_extract_outputs_follows_the_cases_of_extract_inputs(tmp_path):
    """extract_outputs reads the cases extract_inputs used, in its order.

    It used to read every case of df_cases by default and to index idx_sort
    by the position in its own case list, so another selection gave
    IndexError or, silently, the sorter of a different case.
    """
    root = tmp_path / "two"
    (root / "metadata").mkdir(parents=True)
    xx, yy = np.meshgrid(np.arange(3.0), np.arange(2.0))
    points = np.column_stack([xx.ravel(), yy.ravel(), np.zeros(6)])
    cells = [4, 0, 1, 4, 3, 4, 1, 2, 5, 4]
    for k, folder in enumerate(("k0", "k1")):
        (root / "outputs" / folder).mkdir(parents=True)
        grid = pyvista.UnstructuredGrid(
            np.array(cells), np.array([pyvista.CellType.QUAD] * 2), points
        )
        grid.cell_data["CADGroupID"] = np.array([3, 3])
        grid.cell_data["Pressure"] = np.array([0.0, 1.0]) + 10 * k
        _write_stage(str(root / "outputs" / folder), 0, grid)
    with open(root / "metadata" / "cases_metadata.json", "w") as fh:
        json.dump({
            "eq_type": "rans", "folder_fmt": "k{k:g}",
            "design_vars": ["k"], "num_stages": 1,
            "df_cases": {"k": [0.0, 1.0], "folder": ["k0", "k1"]},
        }, fh)

    db = FRODO(root_dir=str(root), format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx=[1])
    db.extract_outputs(stage=0, id_groups=(3,))
    p = db.data_dict["CADGroup_3"]["Vars"]["0"]["Pressure"]
    assert p.shape == (2, 1) and sorted(p[:, 0]) == [10.0, 11.0]

    with pytest.raises(ValueError, match="extract_inputs"):
        db.extract_outputs(stage=0, id_groups=(3,), cases_idx=[0, 1])


@pytest.mark.parametrize("fmt", ["CODA", "CODA_SINGLE"])
def test_id_groups_accepts_a_bare_integer(mixed_cell_root, fmt):
    """``id_groups=3`` is group 3, as the signature says (it used to raise
    ``TypeError: 'int' object is not iterable``)."""
    db = FRODO(root_dir=mixed_cell_root, format=fmt, initial_parse=True)
    db.extract_inputs(id_groups=3, cases_idx="all")
    db.extract_outputs(stage=0, id_groups=np.int64(3))
    grp = db.data_dict["CADGroup_3"]
    assert "Pressure" in grp["Vars"]["0"]

    ref = FRODO(root_dir=mixed_cell_root, format=fmt, initial_parse=True)
    ref.extract_inputs(id_groups=(3,), cases_idx="all")
    coord, ref_coord = grp["Coord"], ref.data_dict["CADGroup_3"]["Coord"]
    if fmt == "CODA_SINGLE":
        coord, ref_coord = coord[0], ref_coord[0]
    assert np.array_equal(coord, ref_coord)

    with pytest.raises(TypeError, match="id_groups"):
        db.extract_inputs(id_groups="3")


def test_save_to_h5_partial_groups_and_overwrite(mixed_cell_root, tmp_path):
    """save_to_h5 used to need every geometry key in every group, to leave
    a half-written file when it failed, and to overwrite with
    overwrite=False when the path had no '.h5'."""
    h5py = pytest.importorskip("h5py")
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=3, cases_idx="all")
    db.extract_outputs(stage=0, id_groups=3)
    db.sets.add_to_data_dict(arr=np.arange(4.0), id_group="3", array_name="k")
    db.data_dict["CADGroup_9"] = {          # like interpolate_msh2msh output
        "Coord": np.zeros((2, 3)), "FlCc": np.zeros((1, 1)),
        "Vars": {"0": {"p": np.ones((2, 1))}},
    }
    out = tmp_path / "h5"
    out.mkdir()
    path = str(out / "base")
    db.sets.save_to_h5(path, verbose=False)
    with h5py.File(path + ".h5") as f:
        assert {"CADGroup_3", "CADGroup_9"} <= set(f)
        assert "NodeCoord" in f["CADGroup_3"] and "NodeCoord" not in f["CADGroup_9"]
        assert f["CADGroup_3/Aux/k"].shape == (4,)
    with pytest.raises(FileExistsError):
        db.sets.save_to_h5(path, overwrite=False, verbose=False)
    assert sorted(os.listdir(out)) == ["base.h5"]


def test_create_jset_accepts_a_1d_aux(mixed_cell_root):
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=3, cases_idx="all")
    db.extract_outputs(stage=0, id_groups=3)
    x = db.data_dict["CADGroup_3"]["Coord"][:, 0].copy()
    db.sets.add_to_data_dict(arr=x, id_group="3", array_name="x_aux")
    res = db.sets.create_jset(stage="0", id_group="3")
    assert "x_aux" in db.df_data.columns
    assert np.allclose(db.df_data["x_aux"], db.df_data["x"])


def test_vtk_to_pylom_eltype_map():
    from FotR.characters.sets.coda import _vtk_to_pylom_eltype

    got = _vtk_to_pylom_eltype(np.array([5, 9, 10, 12, 13, 14, 72, 9]))
    assert got.tolist() == [2, 3, 4, 5, 6, 7, 25, 3]
    with pytest.raises(ValueError, match=r"\[7\]"):
        _vtk_to_pylom_eltype(np.array([5, 7]))


def test_coda_create_pylom_mesh_matches_the_stored_geometry(mixed_cell_root):
    """The pyLOM mesh is NodeCoord + Conec, and its cell centres are Coord.

    It used to index ``eltype[0, :]`` / ``Conec[0, :, :]`` as if the
    geometry had a case axis (IndexError) and to pass the cell centroids
    as mesh points.
    """
    pylom = pytest.importorskip("pyLOM")
    # Skip an empty namespace package and the stand-in that
    # test_save_to_npy.py registers in sys.modules (neither has a __file__).
    if getattr(pylom, "__file__", None) is None:
        pytest.skip("pyLOM is not installed")
    db = FRODO(root_dir=mixed_cell_root, format="CODA", initial_parse=True)
    db.extract_inputs(id_groups=(3,), cases_idx="all")
    grp = db.data_dict["CADGroup_3"]

    (mesh,) = db.sets.create_pylom_mesh(id_groups=(3,))
    assert mesh.npoints == grp["NodeCoord"].shape[0]
    assert mesh.ncells == grp["Coord"].shape[0] == 4
    assert sorted(np.unique(mesh.eltype).tolist()) == [2, 3]
    assert np.array_equal(mesh.eltype2VTK, grp["eltype"])
    assert np.allclose(
        _centroids_from_conec(mesh.connectivity, mesh.xyz), grp["Coord"]
    )


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
