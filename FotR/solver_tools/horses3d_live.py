"""Read the files a running HORSES3D solution writes, as they grow.

One :class:`Horses3DRun` follows one solution: a control file inside a
case folder (``outputs/<case>/file_control_p2.control``). While the solver
runs it appends, next to the declared ``solution file name``
(``RESULTS/<stem>.hsol``):

* ``<stem>.residuals``: one row per iteration (``Iteration``, ``Time``,
  elapsed times, one residual per equation and ``Max-Residual``);
* ``<stem>.<name>.surface`` and ``<stem>.<name>.probe``: the surface
  monitors and probes of the control, ``Iteration Time <variable>``;
* ``<stem>.<boundary>.massflow``: the ``check`` lines of the mass-flow
  stationarity test (branch ``xs/mass-flow-BC``), and
  ``<stem>.massflow-control``, the pressure updates of its controller;
* autosaves ``<stem>_<iteration>.hsol``, and the final ``<stem>.hsol``
  at the end, closed by the int32 end marker 99.

The Slurm logs ``LOG/out<job>.log`` / ``LOG/err<job>.log`` (``run.sh``
of ``utils_H3d``) are tied to the control through their ``Job name`` or
``Control file`` line, and end with ``Solver exit code``.

Each file is a :class:`Stream`: read from where the last read stopped,
keeping at most :attr:`Stream.MAX_POINTS` rows (one every ``stride``,
doubled when needed) plus the last ones, because a long run passes
800 000 iterations. Rows that are not kept are not parsed; NaN is looked
for in the text of every line.

Standard library only: this module runs inside the monitor process
(:mod:`FotR.solver_tools.horses3d_monitor`).
"""

from __future__ import annotations

import math
import os
import re
import threading
import time
from collections import deque
from typing import Optional

__all__ = ['STATUSES', 'Stream', 'Horses3DRun', 'read_control',
           'control_entries']

#: Status codes of :meth:`Horses3DRun.summary`.
STATUSES = ('loading', 'pending', 'starting', 'running', 'quiet',
            'finished', 'diverged', 'cancelled', 'error')

#: Reasons of the mass-flow ``check`` lines (header of ``.massflow``).
MASSFLOW_REASONS = {
    0: 'pass', 4: 'ADF not rejected', 5: 'undefined regression',
    6: 'relative std too large', 7: 'insufficient samples',
}

_END_OF_FILE = 99
_FORTRAN_EXP = re.compile(r'(?<=[0-9.])([+-]\d{3,})$')
_LOG_CONTROL = re.compile(
    r'^(?:Job name|Control file)\s*:\s*(\S+)\s*$', re.MULTILINE)
_LOG_FIELD = re.compile(r'^([A-Za-z][A-Za-z .()]*?)\s*:\s*(.*?)\s*$',
                        re.MULTILINE)
_LOG_EXIT = re.compile(r'Solver exit code\s*:\s*(-?\d+)')
_LOG_NAME = re.compile(r'^out(\d+)\.log$')
_SLURM_CANCEL = re.compile(r'CANCELLED AT \S+(?: DUE TO (.+?))? \*\*\*')


def _num(token: str) -> Optional[float]:
    """Float of a Fortran number; None if it cannot be read (``****``).

    Fortran drops the ``E`` of three-digit exponents (``1.0-100``).
    """
    try:
        return float(token)
    except ValueError:
        fixed = _FORTRAN_EXP.sub(r'E\1', token)
        try:
            return float(fixed)
        except ValueError:
            return None


def _json_safe(v):
    """NaN and infinities become None (JSON has no NaN)."""
    if isinstance(v, float) and not math.isfinite(v):
        return None
    return v


def _ends_with_end_marker(path: str) -> bool:
    """True if ``path`` exists and ends with the int32 99 of HORSES3D."""
    try:
        if os.path.getsize(path) < 8:
            return False
        with open(path, 'rb') as fh:
            fh.seek(-4, os.SEEK_END)
            return int.from_bytes(fh.read(4), 'little', signed=True) \
                == _END_OF_FILE
    except OSError:
        return False


# =========================================================================
# Control file
# =========================================================================

def read_control(path: str) -> dict:
    """Keys of a HORSES3D control that the monitor needs.

    Keys are matched without case; quotes and ``!`` comments are dropped.
    Values are strings, except the numbers listed below. Inside
    ``#define statistics`` only ``starting time`` is read, as
    ``statistics_start``.

    Parameters
    ----------
    path : str
        Control file.

    Returns
    -------
    dict
        Lower-case keys. Numbers: ``polynomial order``, ``final time``,
        ``number of time steps``, ``convergence tolerance``,
        ``autosave interval``, ``statistics_start``.
    """
    numbers = ('polynomial order', 'final time', 'number of time steps',
               'convergence tolerance', 'autosave interval')
    out: dict = {}
    block = None
    with open(path, errors='replace') as fh:
        for raw in fh:
            line = raw.split('!', 1)[0].strip()
            if not line:
                continue
            low = line.lower()
            if low.startswith('#define'):
                block = low[len('#define'):].strip()
                continue
            if low.startswith('#end'):
                block = None
                continue
            if '=' not in line:
                continue
            key, value = line.split('=', 1)
            key = ' '.join(key.lower().split())
            value = value.strip().strip('"\'').strip()
            if block is None:
                out.setdefault(key, value)
            elif block.startswith('statistics') and key == 'starting time':
                out['statistics_start'] = value
    for key in numbers + ('statistics_start',):
        if key in out:
            out[key] = _num(out[key].replace('d', 'e').replace('D', 'E'))
    return out


def control_entries(path: str) -> list:
    """Monitor entries of a case folder or of one control file.

    A folder gives one entry per ``file_control_p<p>.control`` in it,
    ordered by ``p``; a ``.control`` file gives that one.

    Parameters
    ----------
    path : str

    Returns
    -------
    list[dict]
        ``{'path': <case folder>, 'control': <control file name>}``.

    Raises
    ------
    ValueError
        If the folder has no ``file_control_p<p>.control``, or the path
        does not exist.
    """
    path = os.path.abspath(path)
    if os.path.isfile(path):
        return [{'path': os.path.dirname(path),
                 'control': os.path.basename(path)}]
    if not os.path.isdir(path):
        raise ValueError(f'{path} does not exist.')
    found = []
    for name in os.listdir(path):
        m = re.fullmatch(r'file_control_p(\d+)\.control', name)
        if m:
            found.append((int(m.group(1)), name))
    if not found:
        raise ValueError(f'No file_control_p<p>.control in {path}.')
    return [{'path': path, 'control': name} for _, name in sorted(found)]


# =========================================================================
# One growing file
# =========================================================================

class Stream:
    """Rows of one ASCII file that HORSES3D keeps appending to.

    Parameters
    ----------
    path : str
        File to follow.
    kind : str
        ``'residuals'``, ``'surface'``, ``'probe'`` or ``'massflow'``.

    Attributes
    ----------
    columns : list[str]
        Column names, from the file header.
    kept : dict[str, list]
        Kept rows by column: one every :attr:`stride` rows.
    n_rows : int
        Data rows read so far (kept or not).
    last : list or None
        Last row read.
    recent : collections.deque
        Last :attr:`RECENT` rows, parsed.
    version : int
        Changes when the kept rows are rebuilt (the file was rewritten or
        :attr:`stride` doubled): a client must then read them again.
    nan_iteration : float or None
        Iteration of the first row with NaN or Infinity.
    meta : dict
        ``Key: value`` lines of the header (``Monitor name``,
        ``Selected variable``, ``Criteria``...).
    """

    #: Most rows kept for the plots.
    MAX_POINTS = 4000
    #: Last rows kept parsed, for the rate.
    RECENT = 400
    #: Most bytes read in one :meth:`update`.
    CHUNK = 32 * 2**20

    _CHECK_COLUMNS = ['Iteration', 'Time', 'samples', 'adf', 'critical',
                      'p_value', 'relative_std', 'reason']

    def __init__(self, path: str, kind: str) -> None:
        self.path = path
        self.kind = kind
        self._reset()
        self.version = 0

    def _reset(self) -> None:
        self.columns: list = (list(self._CHECK_COLUMNS)
                              if self.kind == 'massflow' else [])
        self.kept: dict = {}
        self._kept_index: list = []
        self.stride = 1
        self.n_rows = 0
        self.last: Optional[list] = None
        self.recent: deque = deque(maxlen=self.RECENT)
        self.nan_iteration: Optional[float] = None
        self.meta: dict = {}
        self.extra: dict = {}
        self.mtime: Optional[float] = None
        self.size = 0
        self._offset = 0
        self._inode = None
        self._in_header = self.kind in ('surface', 'probe')

    @property
    def n_kept(self) -> int:
        """Number of kept rows."""
        return len(self._kept_index)

    @property
    def caught_up(self) -> bool:
        """True when everything written so far has been read."""
        return self._offset >= self.size

    def update(self) -> int:
        """Read what was appended since the last call.

        A file that shrank or was replaced is read again from the start
        (:attr:`version` changes).

        Returns
        -------
        int
            New data rows.
        """
        try:
            st = os.stat(self.path)
        except OSError:
            if self._inode is not None:
                self._reset()
                self.version += 1
            return 0
        if self._inode is not None and (st.st_ino != self._inode
                                        or st.st_size < self._offset):
            self._reset()
            self.version += 1
        self._inode = st.st_ino
        self.mtime = st.st_mtime
        self.size = st.st_size
        if st.st_size <= self._offset:
            return 0
        with open(self.path, 'rb') as fh:
            fh.seek(self._offset)
            data = fh.read(min(self.CHUNK, st.st_size - self._offset))
        end = data.rfind(b'\n')
        if end < 0:
            return 0                     # an unfinished line: wait for it
        self._offset += end + 1
        text = data[:end].decode('utf-8', 'replace')
        before = self.n_rows
        self._read_lines(text.split('\n'))
        return self.n_rows - before

    # ── parsing ───────────────────────────────────────────────────────────

    def _read_lines(self, lines: list) -> None:
        n_lines = len(lines)
        for k, line in enumerate(lines):
            s = line.strip()
            if not s:
                continue
            if self.kind == 'massflow':
                self._massflow_line(s)
                continue
            if self._in_header or s.startswith('#'):
                self._header_line(s)
                continue
            if not self.columns:
                continue
            self._data_line(s, n_lines - k <= self.RECENT)

    def _header_line(self, s: str) -> None:
        body = s.lstrip('#').strip()
        if body.lower().startswith('iteration'):
            body = re.sub(r'total elapsed time\s*\(s\)',
                          'Total_elapsed_Time(s)', body, flags=re.I)
            body = re.sub(r'solver elapsed time\s*\(s\)',
                          'Solver_elapsed_Time(s)', body, flags=re.I)
            self.columns = body.split()
            self._in_header = False
        elif ':' in body:
            key, value = body.split(':', 1)
            self.meta[key.strip()] = value.strip()

    def _data_line(self, s: str, parse_anyway: bool) -> None:
        index = self.n_rows
        self.n_rows += 1
        bad = 'NaN' in s or 'nan' in s or 'Inf' in s
        keep = index % self.stride == 0
        if not (keep or parse_anyway or bad):
            return
        row = [_num(t) for t in s.split()]
        if len(row) != len(self.columns):
            self.n_rows -= 1             # a malformed line: skip it
            return
        if bad and self.nan_iteration is None and any(
                v is not None and not math.isfinite(v) for v in row):
            self.nan_iteration = row[0]
        self.last = row
        self.recent.append(row)
        if keep:
            self._keep(index, row)

    def _massflow_line(self, s: str) -> None:
        if s.startswith('#'):
            body = s.lstrip('#').strip()
            if ':' in body:
                key, value = body.split(':', 1)
                self.meta[key.strip()] = value.strip()
            return
        parts = s.split()
        if parts[0] == 'check' and len(parts) == len(self._CHECK_COLUMNS) + 1:
            index = self.n_rows
            self.n_rows += 1
            row = [_num(t) for t in parts[1:]]
            self.last = row
            self.recent.append(row)
            self._keep(index, row)
        elif parts[0] in ('average', 'average-start'):
            self.extra[parts[0]] = [_num(t) for t in parts[1:]]

    def _keep(self, index: int, row: list) -> None:
        if index % self.stride:
            return
        if not self.kept:
            self.kept = {c: [] for c in self.columns}
        for c, v in zip(self.columns, row):
            self.kept[c].append(v)
        self._kept_index.append(index)
        if len(self._kept_index) > self.MAX_POINTS:
            self.stride *= 2
            keep = [j for j, i in enumerate(self._kept_index)
                    if i % self.stride == 0]
            self._kept_index = [self._kept_index[j] for j in keep]
            for c in self.columns:
                col = self.kept[c]
                self.kept[c] = [col[j] for j in keep]
            self.version += 1

    # ── output ────────────────────────────────────────────────────────────

    def series(self, since: int = 0) -> dict:
        """Kept rows from ``since`` on, by column, JSON-safe."""
        return {c: [_json_safe(v) for v in self.kept.get(c, [])[since:]]
                for c in self.columns}

    def value(self, column: str):
        """Value of ``column`` in the last row, or None."""
        if self.last is None or column not in self.columns:
            return None
        return self.last[self.columns.index(column)]


# =========================================================================
# One solution
# =========================================================================

class Horses3DRun:
    """One HORSES3D solution, followed while it runs.

    Parameters
    ----------
    path : str
        Case folder.
    control : str
        Control file name inside it (``file_control_p2.control``).
    label : str or None
        Name shown for the solution. Default ``<folder> · p<p>``.
    info : dict or None
        Free JSON-compatible data passed through to :meth:`summary`.

    Examples
    --------
    ::

        run = Horses3DRun('outputs/adp_M_0.20', 'file_control_p2.control')
        run.update()
        run.summary()['status']
    """

    #: Seconds of solver time used for the live iteration rate.
    RATE_WINDOW = 600.0

    def __init__(self, path: str, control: str,
                 label: Optional[str] = None,
                 info: Optional[dict] = None) -> None:
        """Bind to a control; nothing is read until :meth:`update`."""
        self.path = os.path.abspath(path)
        self.control = control
        self.info = dict(info or {})
        self.lock = threading.Lock()
        self.loaded = False
        self.params: dict = {}
        self.streams: dict = {}
        self.autosaves: list = []
        self.finished = False
        self.final_size: Optional[int] = None
        self.job: dict = {}
        self.exit_code: Optional[int] = None
        self.err_tail = ''
        self.cancelled: Optional[str] = None
        self.control_events: dict = {}
        self.error: Optional[str] = None
        self._control_mtime = None
        self._log_owner: dict = {}
        self._log_path: Optional[str] = None
        self._log_size = -1
        self._err_size = -1
        self._mfc_size = -1
        p = re.search(r'_p(\d+)\.control$', control)
        self.p = int(p.group(1)) if p else None
        folder = os.path.basename(os.path.normpath(self.path))
        # file_control_p2.control -> "p2"; any other control by its name
        # (fsp_p2.control -> "fsp_p2"), so that the FSP is not taken for
        # the production run of the same order.
        short = re.sub(r'^file_control_', '', os.path.splitext(control)[0])
        self.label = label or f'{folder} · {short}'

    # ── files ─────────────────────────────────────────────────────────────

    @property
    def stem(self) -> Optional[str]:
        """Absolute path of the solution without ``.hsol``."""
        name = self.params.get('solution file name')
        if not name:
            return None
        return os.path.join(self.path, os.path.splitext(name)[0])

    def update(self) -> int:
        """Read what every file of the solution added.

        Returns
        -------
        int
            New residual rows.
        """
        ctl = os.path.join(self.path, self.control)
        try:
            mtime = os.path.getmtime(ctl)
        except OSError:
            self.error = f'{self.control} not found in {self.path}.'
            self.loaded = True
            return 0
        if mtime != self._control_mtime:
            self._control_mtime = mtime
            self.params = read_control(ctl)
            self.p = int(self.params['polynomial order']) \
                if self.params.get('polynomial order') is not None else self.p
            self.error = None if self.stem else \
                f"{self.control} has no 'solution file name'."
        stem = self.stem
        if stem is None:
            self.loaded = True
            return 0

        self._discover(stem)
        new = 0
        for name, stream in self.streams.items():
            n = stream.update()
            if name == 'residuals':
                new = n
        self._read_massflow_control(stem + '.massflow-control')
        final = stem + '.hsol'
        try:
            size = os.path.getsize(final)
        except OSError:
            size = None
        if size != self.final_size:
            self.final_size = size
            self.finished = _ends_with_end_marker(final)
        res = self.streams.get('residuals')
        if self.finished and res is not None and res.mtime:
            # A final solution older than the residuals is from an earlier
            # run of the same control: this one is still going.
            self.finished = res.mtime <= os.path.getmtime(final) + 60
        self._read_logs()
        self.loaded = all(s.caught_up for s in self.streams.values())
        return new

    def _discover(self, stem: str) -> None:
        """Find the files of the solution: streams and autosaves."""
        folder, base = os.path.split(stem)
        try:
            names = os.listdir(folder)
        except OSError:
            names = []
        autosave = re.compile(re.escape(base) + r'_(\d+)\.hsol$')
        saves = []
        for name in names:
            if not name.startswith(base):
                continue
            rest = name[len(base):]
            m = autosave.match(name)
            if m:
                saves.append((int(m.group(1)), name))
                continue
            if rest == '.residuals':
                key, kind = 'residuals', 'residuals'
            else:
                m = re.fullmatch(r'\.(.+)\.(surface|probe|massflow)', rest)
                if not m:
                    continue
                key, kind = f'{m.group(2)}:{m.group(1)}', m.group(2)
            if key not in self.streams:
                self.streams[key] = Stream(os.path.join(folder, name), kind)
        saves.sort()
        if saves != self.autosaves:
            # Only complete files: the newest may still be being written,
            # and then the lists differ and it is looked at again.
            self.autosaves = [
                (it, name) for it, name in saves
                if _ends_with_end_marker(os.path.join(folder, name))
            ]

    def _read_massflow_control(self, path: str) -> None:
        """Last line of each kind of the mass-flow controller."""
        try:
            size = os.path.getsize(path)
        except OSError:
            return
        if size == self._mfc_size:
            return
        self._mfc_size = size
        events: dict = {'updates': 0}
        with open(path, errors='replace') as fh:
            for line in fh:
                parts = line.split()
                if not parts or parts[0].startswith('#'):
                    continue
                kind = 'evaluation' if parts[0][0].isdigit() else parts[0]
                events[kind] = parts if kind == 'evaluation' else parts[1:]
                if kind == 'pressure-update':
                    events['updates'] += 1
        self.control_events = events

    def _read_logs(self) -> None:
        """Newest Slurm log of this control, and its error log."""
        log_dir = os.path.join(self.path, 'LOG')
        try:
            names = os.listdir(log_dir)
        except OSError:
            names = []
        mine = []
        for name in names:
            m = _LOG_NAME.match(name)
            if not m:
                continue
            full = os.path.join(log_dir, name)
            if name not in self._log_owner or self._log_owner[name] is None:
                try:
                    with open(full, errors='replace') as fh:
                        head = fh.read(8192)
                except OSError:
                    continue
                found = _LOG_CONTROL.search(head)
                # None: the header is not written yet; look again later.
                self._log_owner[name] = (os.path.basename(found.group(1))
                                         if found else
                                         (None if len(head) < 8192 else ''))
            if self._log_owner[name] == self.control:
                try:
                    mine.append((os.path.getmtime(full), full))
                except OSError:
                    continue
        if not mine:
            self._log_path, self.job, self.exit_code = None, {}, None
            self.err_tail, self.cancelled = '', None
            return
        # The newest written, not the highest job id: the logs of one case
        # may come from different clusters.
        path = max(mine)[1]
        if path != self._log_path:
            self._log_path, self._log_size, self._err_size = path, -1, -1
            self.job, self.exit_code = {}, None
            self.err_tail, self.cancelled = '', None
        size = os.path.getsize(path)
        if size != self._log_size:
            self._log_size = size
            with open(path, 'rb') as fh:
                head = fh.read(8192).decode('utf-8', 'replace')
                fh.seek(max(0, size - 4096))
                tail = fh.read().decode('utf-8', 'replace')
            fields = dict(_LOG_FIELD.findall(head.split('#####', 1)[0]))
            self.job = {
                'job_id': fields.get('Job ID'),
                'node': fields.get('Node list') or fields.get('Hostname'),
                'ntasks': fields.get('MPI tasks'),
                'gpus': fields.get('GPUs on node'),
                'branch': fields.get('Branch'),
            }
            m = _LOG_EXIT.search(tail)
            self.exit_code = int(m.group(1)) if m else None
        err = os.path.join(os.path.dirname(path),
                           'err' + os.path.basename(path)[3:])
        try:
            esize = os.path.getsize(err)
        except OSError:
            esize = 0
        if esize != self._err_size:
            self._err_size = esize
            text = ''
            if esize:
                with open(err, 'rb') as fh:
                    fh.seek(max(0, esize - 4096))
                    text = fh.read().decode('utf-8', 'replace')
            m = _SLURM_CANCEL.search(text)
            self.cancelled = ((m.group(1) or 'cancelled').strip().lower()
                              if m else None)
            lines = [ln for ln in text.splitlines() if ln.strip()]
            self.err_tail = '\n'.join(lines[-5:])

    # ── summary ───────────────────────────────────────────────────────────

    def _rate(self) -> tuple:
        """Seconds per iteration and time step per iteration, recent."""
        res = self.streams.get('residuals')
        if res is None or res.last is None:
            return None, None
        cols = res.columns
        try:
            i_it, i_t = cols.index('Iteration'), cols.index('Time')
            i_el = cols.index('Total_elapsed_Time(s)')
        except ValueError:
            return None, None
        rows = list(res.recent)
        kept_it = res.kept.get('Iteration', [])
        tail = [[res.kept[c][j] for c in cols]
                for j in range(max(0, len(kept_it) - 200), len(kept_it))]
        rows = sorted({r[i_it]: r for r in tail + rows
                       if r[i_it] is not None and r[i_el] is not None
                       }.values(), key=lambda r: r[i_it])
        if len(rows) < 2:
            return None, None
        last = rows[-1]
        ref = rows[0]
        for r in rows[:-1]:
            if r[i_el] >= last[i_el] - self.RATE_WINDOW:
                ref = r
                break
        if ref is last or last[i_it] <= ref[i_it]:
            ref = rows[-2]
        d_it = last[i_it] - ref[i_it]
        if d_it <= 0:
            return None, None
        sec = (last[i_el] - ref[i_el]) / d_it
        dt = None
        if last[i_t] is not None and ref[i_t] is not None:
            dt = (last[i_t] - ref[i_t]) / d_it
        return (sec if sec > 0 else None), (dt if dt and dt > 0 else None)

    def _last_write(self) -> Optional[float]:
        times = [s.mtime for s in self.streams.values() if s.mtime]
        if self._log_path:
            try:
                times.append(os.path.getmtime(self._log_path))
            except OSError:
                pass
        return max(times) if times else None

    def _status(self, now: float, stale_after: float,
                res: Optional[Stream]) -> tuple:
        if self.error:
            return 'error', self.error
        if not self.loaded:
            return 'loading', ''
        if self.finished:
            return 'finished', ''
        if res is not None and res.nan_iteration is not None:
            return 'diverged', f'NaN at iteration {res.nan_iteration:.0f}'
        if self.cancelled:
            return 'cancelled', self.cancelled
        if self.exit_code is not None:
            return 'error', (f'solver exit code {self.exit_code}'
                             if self.exit_code else
                             'the job ended without the final solution')
        if res is None or res.n_rows == 0:
            return ('starting', '') if self._log_path else ('pending', '')
        last = self._last_write()
        if last is not None and now - last > stale_after:
            return 'quiet', ''
        return 'running', ''

    def _massflow(self) -> list:
        out = []
        for name, s in self.streams.items():
            if s.kind != 'massflow':
                continue
            crit = s.meta.get('Criteria', '')
            m_p = re.search(r'p\s*<\s*(\S+?);', crit)
            m_s = re.search(r'relative std\s*<\s*(\S+)', crit)
            row = dict(zip(s.columns, s.last)) if s.last else {}
            reason = row.get('reason')
            out.append({
                'boundary': name.split(':', 1)[1],
                'iteration': row.get('Iteration'),
                'p_value': _json_safe(row.get('p_value')),
                'relative_std': _json_safe(row.get('relative_std')),
                'samples': row.get('samples'),
                'reason': None if reason is None else int(reason),
                'reason_text': (None if reason is None else
                                MASSFLOW_REASONS.get(int(reason),
                                                     f'reason {int(reason)}')),
                'ok': reason == 0,
                'max_p': _num(m_p.group(1)) if m_p else None,
                'max_relative_std': _num(m_s.group(1)) if m_s else None,
                'checks': s.n_rows,
            })
        return out

    def summary(self, now: Optional[float] = None,
                stale_after: float = 900.0) -> dict:
        """State of the solution, JSON-compatible.

        Parameters
        ----------
        now : float or None
            Clock for ages and the status. Default ``time.time()``.
        stale_after : float
            Seconds without writes after which a running solution is
            ``'quiet'``.

        Returns
        -------
        dict
            ``status`` (one of :data:`STATUSES`) and ``message``;
            ``iteration``, ``time``, ``final_time``, ``max_steps``,
            ``progress`` (0-1), ``sec_per_iter``, ``dt_per_iter``,
            ``eta`` (s), ``elapsed`` (s), ``age`` (s since the last
            write); ``residuals`` (last value by equation),
            ``max_residual`` and ``tolerance``; ``autosaves`` (count),
            ``last_autosave`` (iteration) and ``next_autosave`` /
            ``next_autosave_eta``; ``massflow`` (last check by boundary)
            and ``pressure`` (controller); ``job_id``, ``node``,
            ``ntasks``, ``gpus``, ``exit_code`` and ``err_tail``;
            ``streams`` (``{name: [kind, kept rows, version]}``).
        """
        now = time.time() if now is None else now
        res = self.streams.get('residuals')
        status, message = self._status(now, stale_after, res)
        it = res.value('Iteration') if res else None
        t = res.value('Time') if res else None
        sec, dt = self._rate()
        prm = self.params
        t_end = prm.get('final time')
        n_max = prm.get('number of time steps')
        accurate = str(prm.get('simulation type', '')).lower() \
            .startswith('time')
        progress, remaining = None, []
        if it is not None and n_max:
            progress = it / n_max
            remaining.append(n_max - it)
        if accurate and t is not None and t_end:
            progress = max(progress or 0.0, t / t_end)
            if dt:
                remaining.append((t_end - t) / dt)
        eta = None
        if sec and remaining and status in ('running', 'quiet', 'loading'):
            eta = max(0.0, min(remaining)) * sec

        next_save, next_eta = None, None
        mode = str(prm.get('autosave mode', 'iteration')).lower()
        every = prm.get('autosave interval')
        if every and it is not None:
            if mode.startswith('time') and t is not None:
                next_save = (math.floor(t / every + 1e-9) + 1) * every
                if dt and sec:
                    next_eta = (next_save - t) / dt * sec
            elif not mode.startswith('time'):
                next_save = (math.floor(it / every) + 1) * every
                if sec:
                    next_eta = (next_save - it) * sec
        equations = []
        if res is not None:
            skip = {'Iteration', 'Time', 'Total_elapsed_Time(s)',
                    'Solver_elapsed_Time(s)'}
            equations = [c for c in res.columns if c not in skip]
        last_write = self._last_write()
        ev = self.control_events
        pressure = None
        if ev:
            for key, k in (('pressure-update', 3), ('control-start', 2)):
                if key in ev and len(ev[key]) > k:
                    pressure = _num(ev[key][k])
                    break
        return {
            'label': self.label, 'info': self.info, 'p': self.p,
            'control': self.control, 'status': status, 'message': message,
            'simulation_type': prm.get('simulation type'),
            'iteration': _json_safe(it), 'time': _json_safe(t),
            'final_time': t_end, 'max_steps': n_max,
            'progress': _json_safe(progress),
            'sec_per_iter': sec, 'dt_per_iter': dt, 'eta': eta,
            'elapsed': _json_safe(res.value('Total_elapsed_Time(s)'))
            if res else None,
            'age': None if last_write is None else max(0.0, now - last_write),
            'residuals': {c: _json_safe(res.value(c)) for c in equations},
            'max_residual': _json_safe(res.value('Max-Residual'))
            if res else None,
            'tolerance': prm.get('convergence tolerance'),
            'autosaves': len(self.autosaves),
            'last_autosave': self.autosaves[-1][0] if self.autosaves else None,
            'autosave_mode': mode if every else None,
            'autosave_interval': every,
            'next_autosave': next_save, 'next_autosave_eta': next_eta,
            'statistics_start': prm.get('statistics_start'),
            'massflow': self._massflow(),
            'pressure': _json_safe(pressure),
            'pressure_updates': ev.get('updates') if ev else None,
            'control_state': (ev['evaluation'][8]
                              if len(ev.get('evaluation', [])) > 8 else None),
            'job_id': self.job.get('job_id'), 'node': self.job.get('node'),
            'ntasks': self.job.get('ntasks'), 'gpus': self.job.get('gpus'),
            'log': os.path.basename(self._log_path) if self._log_path
            else None,
            'exit_code': self.exit_code, 'err_tail': self.err_tail,
            'streams': {k: [s.kind, s.n_kept, s.version]
                        for k, s in sorted(self.streams.items())},
        }
