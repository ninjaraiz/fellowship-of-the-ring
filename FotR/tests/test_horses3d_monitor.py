"""
tests/test_horses3d_monitor.py
==============================
Tests for the live monitor of HORSES3D runs: the reader of the files a
running solution writes (``FotR.solver_tools.horses3d_live``), the HTTP
server (``FotR.solver_tools.horses3d_monitor``) and
``Horses3DResiduals.monitor_cases`` (ADP-06).

The synthetic files copy the layout of what HORSES3D (branch
``xs/mass-flow-BC``) and ``utils_H3d/run.sh`` wrote for the ADP fan
(``outputs/adp_M_0.20``, job 14031). The smoke test on that case is
skipped where it does not exist.
"""

import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd
import pytest

from FotR.solver_tools import horses3d_live, horses3d_monitor
from FotR.solver_tools.horses3d_live import (
    Horses3DRun, Stream, control_entries, read_control,
)
from FotR.solver_tools.horses3d_monitor import MonitorServer
from FotR.characters.residuals.horses3d import Horses3DResiduals

REAL_CASE = os.path.expanduser(
    '~/Documentos/COMAC/ADP_fan_NASA/outputs/adp_M_0.20')

CONTROL = """\
Flow equations        = "NS"
mesh file name = "MESH/box_g1_mesh.h5"
Polynomial order = {p}
Number of time steps  = 1000  ! a comment
Convergence tolerance = 1.0e-10
simulation type       = time-accurate
final time            = 1.0
autosave mode         = "time"
autosave interval     = 0.5
solution file name = "RESULTS/box_g1p{p}.hsol"

#define statistics
   sampling interval = 10
   starting time     = 0.6
#end

#define surface monitor 1
   Name = drag_wall
   Marker = wall
   Variable = drag
#end
"""

RES_HEADER = (
    "#Residuals file\n"
    "#Iteration                      Time    Total elapsed Time (s)   "
    "Solver elapsed Time (s)                continuity                "
    "x-momentum                    energy              Max-Residual\n"
)

SURFACE_HEADER = (
    " Monitor name:      drag_wall\n"
    " Surface marker:    3\n"
    " Selected variable: drag\n"
    "  Dynamic pressure:         2.8371000000E+03\n"
    " \n"
    " Iteration                      Time                      drag\n"
)

MASSFLOW = """\
# Boundary: outlet
# Time basis: physical time; units: s, kg/s
# Criteria: p <   1.0000000000000001E-01; relative std <   1.0000000000000000E+30
# check: iteration time samples adf critical p_value relative_std reason
check 5999   1.05E-03 6000  -8.97E-01  -2.56E+00   7.88E-01   1.37E-01 4
check 7999   1.40E-03 8000  -3.20E+00  -2.56E+00   4.00E-02   1.10E-01 0
average-start 7999 1.40E-03
"""

LOG_HEADER = """\
Branch             : xs/mass-flow-BC
==============================================================
Job ID             : {job}
Job name           : {control}
Control file       : {control}
Node list          : n001
MPI tasks          : 1
GPUs on node       : 1
==============================================================
####################################################################################################
#            HORSES3D High-Order (DG) Spectral Element Sequential Navier-Stokes Solver             #
"""


def res_row(it, dt=0.01, sec=0.1, value=1.0):
    """One line of ``.residuals``: time step ``dt``, ``sec`` s per iteration."""
    v = f'{value:.16E}' if isinstance(value, float) else value
    return (f'{it:10d}    {it * dt:.16E}    {100 + it * sec:.16E}    '
            f'{it * sec:.16E}    {v}    {v}    {v}    {v}\n')


def make_case(root, p=2, controls=None):
    """Case folder with its control(s), RESULTS/ and LOG/."""
    case = root / 'box_M_0.3'
    (case / 'RESULTS').mkdir(parents=True, exist_ok=True)
    (case / 'LOG').mkdir(exist_ok=True)
    for q in (controls or [p]):
        (case / f'file_control_p{q}.control').write_text(CONTROL.format(p=q))
    return case


def write_log(case, job, control='file_control_p2.control', tail='',
              err=''):
    (case / 'LOG' / f'out{job}.log').write_text(
        LOG_HEADER.format(job=job, control=control) + 'x\n' * 10 + tail)
    (case / 'LOG' / f'err{job}.log').write_text(err)


def write_hsol(path, complete=True):
    """A file that ends (or not) with the int32 end marker 99."""
    end = (99).to_bytes(4, 'little', signed=True) if complete else b'\0' * 4
    path.write_bytes(b'\0' * 64 + end)


def run_of(case, control='file_control_p2.control'):
    run = Horses3DRun(str(case), control)
    run.update()
    return run


# =========================================================================
# 1. Control and entries
# =========================================================================

def test_read_control_keys_numbers_and_statistics(tmp_path):
    case = make_case(tmp_path)
    prm = read_control(str(case / 'file_control_p2.control'))
    assert prm['solution file name'] == 'RESULTS/box_g1p2.hsol'
    assert prm['simulation type'] == 'time-accurate'
    assert prm['autosave mode'] == 'time'
    assert prm['number of time steps'] == 1000.0      # comment dropped
    assert prm['final time'] == 1.0 and prm['autosave interval'] == 0.5
    assert prm['convergence tolerance'] == 1e-10
    assert prm['statistics_start'] == 0.6
    assert 'name' not in prm                          # inside #define


def test_control_entries_of_a_folder_and_of_a_file(tmp_path):
    case = make_case(tmp_path, controls=[3, 2])
    (case / 'fsp_p2.control').write_text(CONTROL.format(p=2))
    assert [e['control'] for e in control_entries(str(case))] == [
        'file_control_p2.control', 'file_control_p3.control']
    assert control_entries(str(case / 'fsp_p2.control')) == [
        {'path': str(case), 'control': 'fsp_p2.control'}]
    with pytest.raises(ValueError, match='No file_control'):
        control_entries(str(tmp_path))
    with pytest.raises(ValueError, match='does not exist'):
        control_entries(str(tmp_path / 'missing'))


def test_labels_tell_the_fsp_from_the_production_run(tmp_path):
    case = make_case(tmp_path)
    assert Horses3DRun(str(case), 'file_control_p2.control').label == 'box_M_0.3 · p2'
    assert Horses3DRun(str(case), 'fsp_p2.control').label == 'box_M_0.3 · fsp_p2'


# =========================================================================
# 2. Streams
# =========================================================================

def test_stream_reads_what_is_appended_and_waits_for_whole_lines(tmp_path):
    path = tmp_path / 'r.residuals'
    path.write_text(RES_HEADER + res_row(0) + res_row(1))
    s = Stream(str(path), 'residuals')
    assert s.update() == 2
    assert s.columns[:4] == ['Iteration', 'Time', 'Total_elapsed_Time(s)',
                             'Solver_elapsed_Time(s)']
    assert s.kept['Iteration'] == [0, 1]

    with open(path, 'a') as fh:
        fh.write(res_row(2) + res_row(3)[:20])        # half a line
    assert s.update() == 1 and s.value('Iteration') == 2
    with open(path, 'a') as fh:
        fh.write(res_row(3)[20:])
    assert s.update() == 1 and s.series(3)['Iteration'] == [3]


def test_stream_reads_fortran_exponents_and_finds_nan(tmp_path):
    path = tmp_path / 'r.residuals'
    path.write_text(RES_HEADER + res_row(0, value='1.0000000000000000-100')
                    + res_row(1) + res_row(2, value='NaN'))
    s = Stream(str(path), 'residuals')
    s.update()
    assert s.kept['continuity'][0] == 1e-100
    assert s.nan_iteration == 2
    assert s.series()['continuity'][2] is None         # JSON-safe


def test_stream_thins_its_rows_and_changes_version(tmp_path, monkeypatch):
    monkeypatch.setattr(Stream, 'MAX_POINTS', 10)
    monkeypatch.setattr(Stream, 'RECENT', 3)
    path = tmp_path / 'r.residuals'
    path.write_text(RES_HEADER + ''.join(res_row(i) for i in range(50)))
    s = Stream(str(path), 'residuals')
    s.update()
    assert s.n_rows == 50 and s.n_kept <= 10 and s.version > 0
    assert s.kept['Iteration'] == [i for i in range(50) if i % s.stride == 0]
    assert s.value('Iteration') == 49                  # the last row is known
    assert [r[0] for r in s.recent] == [47, 48, 49]


def test_stream_restarts_when_the_file_is_rewritten(tmp_path):
    path = tmp_path / 'r.residuals'
    path.write_text(RES_HEADER + ''.join(res_row(i) for i in range(5)))
    s = Stream(str(path), 'residuals')
    s.update()
    version = s.version
    path.write_text(RES_HEADER + res_row(0))
    s.update()
    assert s.version != version and s.kept['Iteration'] == [0]


def test_surface_and_massflow_streams(tmp_path):
    surf = tmp_path / 'b.drag_wall.surface'
    surf.write_text(SURFACE_HEADER + '         0    0.0E+00    1.5E+00\n'
                    '         1    1.0E-02    1.4E+00\n')
    s = Stream(str(surf), 'surface')
    s.update()
    assert s.columns == ['Iteration', 'Time', 'drag']
    assert s.meta['Surface marker'] == '3' and s.kept['drag'] == [1.5, 1.4]

    mf = tmp_path / 'b.outlet.massflow'
    mf.write_text(MASSFLOW)
    m = Stream(str(mf), 'massflow')
    m.update()
    assert m.kept['p_value'] == [0.788, 0.04] and m.kept['reason'] == [4, 0]
    assert m.extra['average-start'] == [7999, 1.4e-3]
    assert 'p <' in m.meta['Criteria']


# =========================================================================
# 3. Status of a solution
# =========================================================================

def test_pending_starting_running_and_quiet(tmp_path):
    case = make_case(tmp_path)
    assert run_of(case).summary()['status'] == 'pending'

    write_log(case, 101)
    assert run_of(case).summary()['status'] == 'starting'

    (case / 'RESULTS' / 'box_g1p2.residuals').write_text(
        RES_HEADER + res_row(0) + res_row(1))
    run = run_of(case)
    assert run.summary()['status'] == 'running'
    assert run.summary(now=time.time() + 2000, stale_after=900)['status'] == 'quiet'
    s = run.summary()
    assert (s['job_id'], s['node'], s['gpus']) == ('101', 'n001', '1')


def test_finished_diverged_cancelled_and_error(tmp_path):
    case = make_case(tmp_path)
    res = case / 'RESULTS' / 'box_g1p2.residuals'
    res.write_text(RES_HEADER + res_row(0) + res_row(1))
    write_log(case, 101, tail='Solver exit code   : 0\n')
    assert run_of(case).summary()['status'] == 'error'     # no final .hsol
    write_hsol(case / 'RESULTS' / 'box_g1p2.hsol', complete=False)
    assert run_of(case).summary()['status'] == 'error'
    write_hsol(case / 'RESULTS' / 'box_g1p2.hsol')
    old = time.time() - 3600
    os.utime(res, (old, old))
    assert run_of(case).summary()['status'] == 'finished'
    # Residuals newer than the final solution: the control runs again.
    os.utime(res, None)
    os.utime(case / 'RESULTS' / 'box_g1p2.hsol', (old, old))
    assert run_of(case).summary()['status'] == 'error'
    os.remove(case / 'RESULTS' / 'box_g1p2.hsol')

    write_log(case, 102, tail='Solver exit code   : 139\n')
    s = run_of(case).summary()
    assert s['status'] == 'error' and s['message'] == 'solver exit code 139'

    write_log(case, 103, err='slurmstepd: error: *** JOB 103 ON n001 '
                             'CANCELLED AT 2026-12-16T10:00:00 DUE TO TIME LIMIT ***\n')
    s = run_of(case).summary()
    assert s['status'] == 'cancelled' and s['message'] == 'time limit'
    assert 'CANCELLED' in s['err_tail']

    with open(res, 'a') as fh:
        fh.write(res_row(2, value='NaN'))
    s = run_of(case).summary()
    assert s['status'] == 'diverged' and s['message'] == 'NaN at iteration 2'


def test_logs_of_other_controls_are_ignored_and_the_newest_is_taken(tmp_path):
    case = make_case(tmp_path, controls=[2, 3])
    write_log(case, 900, control='file_control_p3.control')
    assert run_of(case).summary()['job_id'] is None
    write_log(case, 60785, tail='Solver exit code   : 1\n')   # older, other cluster
    old = time.time() - 3600
    os.utime(case / 'LOG' / 'out60785.log', (old, old))
    write_log(case, 14031)
    s = run_of(case).summary()
    assert s['job_id'] == '14031' and s['exit_code'] is None


def test_rate_eta_progress_and_next_autosave(tmp_path):
    case = make_case(tmp_path)
    (case / 'RESULTS' / 'box_g1p2.residuals').write_text(
        RES_HEADER + ''.join(res_row(i, dt=0.01, sec=0.1) for i in range(21)))
    write_hsol(case / 'RESULTS' / 'box_g1p2_0000000000.hsol')
    write_hsol(case / 'RESULTS' / 'box_g1p2_0000000010.hsol', complete=False)
    write_log(case, 101)
    s = run_of(case).summary()
    assert s['iteration'] == 20 and s['time'] == pytest.approx(0.2)
    assert s['sec_per_iter'] == pytest.approx(0.1)
    assert s['dt_per_iter'] == pytest.approx(0.01)
    assert s['progress'] == pytest.approx(0.2)            # t / final time
    assert s['eta'] == pytest.approx(80 * 0.1)            # (1.0 - 0.2) / 0.01 it
    assert s['next_autosave'] == pytest.approx(0.5)
    assert s['next_autosave_eta'] == pytest.approx(30 * 0.1)
    assert (s['autosaves'], s['last_autosave']) == (1, 0)  # only complete ones
    assert s['statistics_start'] == 0.6
    assert s['residuals']['continuity'] == 1.0
    json.dumps(s, allow_nan=False)


def test_massflow_checks_and_controller(tmp_path):
    case = make_case(tmp_path)
    (case / 'RESULTS' / 'box_g1p2.outlet.massflow').write_text(MASSFLOW)
    (case / 'RESULTS' / 'box_g1p2.massflow-control').write_text(
        '# iteration epoch evaluation pressure(Pa) R(kg/s) tolerance drift std state method\n'
        'control-start 0 0   1.0132500000000000E+05\n'
        'pressure-update 4000 1 1.01325E+05 1.0100E+05 secant\n')
    s = run_of(case).summary()
    [m] = s['massflow']
    assert m['boundary'] == 'outlet' and m['ok'] and m['reason_text'] == 'pass'
    assert m['p_value'] == 0.04 and m['max_p'] == pytest.approx(0.1)
    assert m['checks'] == 2
    assert s['pressure'] == 1.01e5 and s['pressure_updates'] == 1


def test_missing_control_is_an_error_status(tmp_path):
    case = make_case(tmp_path)
    s = run_of(case, 'file_control_p9.control').summary()
    assert s['status'] == 'error' and 'not found' in s['message']


def test_import_needs_the_standard_library_only():
    """The server runs these in a process of its own, without the stack."""
    code = ("import sys, FotR.solver_tools.horses3d_live, "
            "FotR.solver_tools.horses3d_monitor; "
            "heavy = {'numpy', 'torch', 'pandas', 'pyvista', 'matplotlib', 'h5py', 'scipy'}; "
            "print(sorted(heavy & set(sys.modules)))")
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    res = subprocess.run([sys.executable, '-c', code], cwd=root,
                         capture_output=True, text=True, check=True)
    assert res.stdout.strip() == '[]'


# =========================================================================
# 4. Server
# =========================================================================

def _get(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read())


def _case(srv, i, have):
    q = urllib.parse.quote(json.dumps(have))
    return _get(srv.url + f'api/case?i={i}&have={q}')


@pytest.fixture
def server(tmp_path):
    case = make_case(tmp_path, controls=[2, 3])
    res = case / 'RESULTS' / 'box_g1p2.residuals'
    res.write_text(RES_HEADER + ''.join(res_row(i) for i in range(5)))
    (case / 'RESULTS' / 'box_g1p2.drag_wall.surface').write_text(
        SURFACE_HEADER + '         0    0.0E+00    1.5E+00\n')
    write_log(case, 101)
    srv = MonitorServer(
        [{'path': str(case), 'control': 'file_control_p2.control',
          'info': {'case_idx': 4}},
         {'path': str(case), 'control': 'file_control_p3.control'}],
        title='test', port=0, interval=0.05, idle_timeout=0,
    ).start()
    deadline = time.time() + 5
    while not all(c.loaded for c in srv.cases) and time.time() < deadline:
        time.sleep(0.02)
    yield srv, res
    srv.stop()


def test_page_config_and_summary(server):
    srv, _ = server
    with urllib.request.urlopen(srv.url, timeout=10) as r:
        page = r.read().decode()
    assert 'plotly-basic' in page and 'api/summary' in page and 'HORSES3D' in page
    cfg = _get(srv.url + 'api/config')
    assert cfg['title'] == 'test'
    assert [c['label'] for c in cfg['cases']] == ['box_M_0.3 · p2', 'box_M_0.3 · p3']
    assert cfg['cases'][0]['info'] == {'case_idx': 4}
    summary = _get(srv.url + 'api/summary')
    assert [(c['i'], c['status']) for c in summary['cases']] == [
        (0, 'running'), (1, 'pending')]
    assert set(summary['cases'][0]['streams']) == {'residuals', 'surface:drag_wall'}


def test_case_rows_are_sent_once_and_reset_on_a_new_version(server):
    srv, res = server
    first = _case(srv, 0, {'residuals': [-1, 0], 'surface:drag_wall': [-1, 0],
                           'probe:none': [-1, 0]})
    part = first['streams']['residuals']
    assert part['reset'] and part['n'] == 5 and part['columns']['Iteration'] == [0, 1, 2, 3, 4]
    assert first['streams']['surface:drag_wall']['meta']['Selected variable'] == 'drag'
    assert 'probe:none' not in first['streams']
    assert first['summary']['status'] == 'running'

    again = _case(srv, 0, {'residuals': [part['version'], 5]})
    assert not again['streams']['residuals']['reset']
    assert again['streams']['residuals']['columns']['Iteration'] == []
    assert 'meta' not in again['streams']['residuals']

    with open(res, 'a') as fh:
        fh.write(res_row(5) + res_row(6))
    time.sleep(0.3)
    more = _case(srv, 0, {'residuals': [part['version'], 5]})
    assert more['streams']['residuals']['columns']['Iteration'] == [5, 6]

    stale = _case(srv, 0, {'residuals': [part['version'] + 7, 5]})
    assert stale['streams']['residuals']['reset']
    assert stale['streams']['residuals']['since'] == 0


def test_unknown_routes_and_bad_requests(server):
    srv, _ = server
    for path, code in (('nothing', 404), ('api/case?i=5', 404),
                       ('api/case?i=x', 400), ('api/case?i=0&have=%7B', 400),
                       ('api/case?i=0&have=%5B%5D', 400),
                       ('api/case?i=0&have=' + urllib.parse.quote('{"residuals": 3}'), 400),
                       ('../etc/passwd', 404)):
        with pytest.raises(urllib.error.HTTPError) as err:
            urllib.request.urlopen(srv.url + path, timeout=10)
        assert err.value.code == code, path


def test_launch_runs_the_server_in_its_own_process(tmp_path, monkeypatch):
    monkeypatch.setattr(horses3d_monitor, '_CACHE_DIR', str(tmp_path / 'cache'))
    case = make_case(tmp_path)
    handle = horses3d_monitor.launch(
        [{'path': str(case), 'control': 'file_control_p2.control'}],
        title='proc', port=0)
    try:
        assert handle.alive() and handle.pid != os.getpid()
        assert _get(handle.url + 'api/config')['title'] == 'proc'
        assert 'HORSES3D monitor' in repr(handle)
    finally:
        handle.stop()
    assert not handle.alive()


def test_command_line_entries(tmp_path):
    case = make_case(tmp_path, controls=[2, 3])
    entries = horses3d_monitor._entries([str(case), str(case / 'file_control_p3.control')])
    assert [e['control'] for e in entries] == [
        'file_control_p2.control', 'file_control_p3.control', 'file_control_p3.control']


# =========================================================================
# 5. Horses3DResiduals.monitor_cases
# =========================================================================

class _FakeReader:
    def __init__(self, sim):
        self.sim_metadata = sim
        self.subsets = {'late': [1]}

    def _case_name_from_idx(self, idx):
        return [k for k, v in self.sim_metadata.items() if v['case_idx'] == idx][0]

    def _resolve_cases_idx(self, subset, cases_idx):
        return sorted(self.subsets[subset])


class _FakeDB:
    def __init__(self, root):
        self.root_dir = str(root)
        sim = {}
        for k, name in enumerate(['box_a', 'box_b']):
            case = root / name
            case.mkdir(parents=True)
            orders = [2, 3] if k == 0 else [2]
            for q in orders:
                (case / f'file_control_p{q}.control').write_text(CONTROL.format(p=q))
            (case / 'fsp_p2.control').write_text(CONTROL.format(p=2))
            sim[name] = {'case_idx': k, 'path': str(case),
                         'design_vars': {'mach': 0.2 + 0.1 * k, 'tag': 'x'},
                         'solutions': {q: {'control_file': f'file_control_p{q}.control'}
                                       for q in orders}}
        self.reader = _FakeReader(sim)
        self.sim_metadata = sim
        self.df_state = pd.DataFrame({'case': ['box_a', 'box_b'], 'case_idx': [0, 1],
                                      'state': ['started', 'pending'],
                                      'mach': [0.2, 0.3]})
        self.metadata = {}


@pytest.fixture
def residuals(tmp_path):
    return Horses3DResiduals(_FakeDB(tmp_path / 'outputs'))


def _controls(entries):
    return [(os.path.basename(e['path']), e['control']) for e in entries]


def test_monitor_selection_by_cases_query_and_subset(residuals):
    pick = residuals._monitor_folders
    assert pick('all', None, None) == ['box_a', 'box_b']
    assert pick([1, 'box_a'], None, None) == ['box_b', 'box_a']
    assert pick(None, None, "state == 'started'") == ['box_a']
    assert pick(None, 'late', None) == ['box_b']
    df = residuals.db.df_state
    assert pick(df[df['mach'] > 0.25], None, None) == ['box_b']
    with pytest.raises(ValueError, match='exactly one'):
        pick(None, None, None)


def test_monitor_entries_per_order_and_fsp(residuals):
    entries = residuals._monitor_entries
    assert _controls(entries(['box_a', 'box_b'], 'all', False)) == [
        ('box_a', 'file_control_p2.control'), ('box_a', 'file_control_p3.control'),
        ('box_b', 'file_control_p2.control')]
    assert _controls(entries(['box_a', 'box_b'], 'max', False)) == [
        ('box_a', 'file_control_p3.control'), ('box_b', 'file_control_p2.control')]
    with pytest.warns(UserWarning, match='box_b p3'):
        assert _controls(entries(['box_a', 'box_b'], 3, False)) == [
            ('box_a', 'file_control_p3.control')]
    with pytest.warns(UserWarning, match='fsp_p3.control'):
        assert _controls(entries(['box_a'], 'all', True)) == [('box_a', 'fsp_p2.control')]
    info = entries(['box_b'], 2, False)[0]['info']
    assert info == {'case_idx': 1, 'mach': pytest.approx(0.3)}   # numbers only
    with pytest.raises(ValueError, match='No solution'), pytest.warns(UserWarning):
        entries(['box_b'], 5, False)


def test_monitor_cases_starts_a_background_server(residuals, tmp_path, monkeypatch):
    monkeypatch.setattr(horses3d_monitor, '_CACHE_DIR', str(tmp_path / 'cache'))
    handle = residuals.monitor_cases('all', p='max', port=0)
    try:
        cfg = _get(handle.url + 'api/config')
    finally:
        handle.stop()
    assert cfg['title'] == 'outputs'
    assert [c['label'] for c in cfg['cases']] == ['box_a · p3', 'box_b · p2']


# =========================================================================
# 6. Real ADP case (skipped when absent)
# =========================================================================

@pytest.mark.skipif(not os.path.isdir(REAL_CASE), reason='ADP case not available')
def test_real_adp_case():
    run = Horses3DRun(REAL_CASE, 'file_control_p2.control')
    for _ in range(50):
        run.update()
        if run.loaded:
            break
    s = run.summary()
    assert s['status'] in ('running', 'quiet', 'finished', 'error', 'cancelled')
    assert s['simulation_type'] == 'time-accurate' and s['final_time'] == 10.0
    res = run.streams['residuals']
    with open(res.path) as fh:
        rows = sum(1 for ln in fh if ln.strip() and not ln.startswith('#'))
    assert res.n_rows <= rows <= res.n_rows + 100_000   # it keeps running
    assert res.n_kept <= Stream.MAX_POINTS
    assert {m['boundary'] for m in s['massflow']} == {'core_sink', 'core_source'}
    assert any(k.startswith('probe:') for k in s['streams'])
    json.dumps(s, allow_nan=False)
