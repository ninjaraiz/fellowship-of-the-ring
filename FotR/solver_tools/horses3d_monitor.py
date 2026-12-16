"""Live web monitor for HORSES3D runs: a page that follows solutions as they run.

A background thread re-reads the files of each solution every ``interval``
seconds (:class:`~FotR.solver_tools.horses3d_live.Horses3DRun`) and a small
HTTP server hands the state to ``horses3d_monitor.html``, which plots it
with Plotly. Standard library only, so the server runs in a process of its
own without numpy, pandas or FRODO. The server, the handle of its process
and the command line are those of :mod:`FotR.solver_tools.live_monitor`,
shared with the CODA monitor.

The usual entry point is :meth:`Horses3DResiduals.monitor_cases`, which
picks the solutions from a FRODO database and calls :func:`launch`. From a
shell, a case folder gives its ``file_control_p<p>.control`` files and a
control file gives that one::

    python -m FotR.solver_tools.horses3d_monitor outputs/adp_M_0.20 \\
        outputs/adp_M_0.20/fsp_p2.control --port 8766

``/api/case?i=<n>&have=<json>``: ``have`` maps each series the page wants
(``residuals``, ``surface:<name>``, ``probe:<name>``,
``massflow:<boundary>``) to the ``[version, rows]`` it holds, ``[-1, 0]``
for none. Each series in the answer has ``since`` and its columns from that
row on; ``reset`` is true when the page must drop what it holds (the file
was rewritten, or the server thinned the kept rows).
"""

from __future__ import annotations

import json
import os
import time
from typing import Optional

from . import live_monitor
from .horses3d_live import Horses3DRun, control_entries
from .live_monitor import MonitorHandle

__all__ = ['MonitorServer', 'MonitorHandle', 'launch', 'main']

_HTML = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'horses3d_monitor.html')
_CACHE_DIR = os.path.join(os.path.expanduser('~'), '.cache', 'FotR',
                          'horses3d_monitor')
_NAME = 'HORSES3D monitor'


class MonitorServer(live_monitor.MonitorServer):
    """Live monitor of HORSES3D solutions.

    Parameters
    ----------
    cases : list[dict]
        One ``{'path': <case folder>, 'control': <control file name>,
        'label': ..., 'info': {...}}`` per solution; ``label`` and
        ``info`` are optional (see :class:`Horses3DRun`).
    title, interval, stale_after, idle_timeout, host, port
        As in :class:`FotR.solver_tools.live_monitor.MonitorServer`.

    Examples
    --------
    ::

        srv = MonitorServer([{'path': 'outputs/adp_M_0.20',
                              'control': 'file_control_p2.control'}],
                            port=0).start()
        print(srv.url)
        srv.stop()
    """

    name = _NAME
    page_path = _HTML

    def make_case(self, entry: dict) -> Horses3DRun:
        """One :class:`Horses3DRun` per entry."""
        return Horses3DRun(entry['path'], entry['control'],
                           entry.get('label'), entry.get('info'))

    def case_from_query(self, i: int, query: dict) -> dict:
        """``/api/case?i=<n>&have=<json>``."""
        raw = query.get('have', ['{}'])[0]
        try:
            have = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f'have is not JSON: {exc}') from None
        if not isinstance(have, dict):
            raise ValueError('have must be a JSON object.')
        return self.case(i, have)

    def case(self, i: int, have: dict) -> dict:
        """Summary of solution ``i`` and the new rows of the series asked.

        Parameters
        ----------
        i : int
            Index of the solution.
        have : dict
            ``{series name: [version, rows held]}``. Unknown names are
            ignored (the file may not exist yet).

        Returns
        -------
        dict
            ``i``, ``summary`` and ``streams``: ``{name: {kind, version,
            reset, since, n, columns, meta}}``; ``meta`` (the header of
            the file) only when ``reset``.
        """
        run = self.cases[i]
        out = {}
        with run.lock:
            for name, held in have.items():
                stream = run.streams.get(name)
                if stream is None:
                    continue
                try:
                    version, n_held = int(held[0]), int(held[1])
                except (TypeError, ValueError, IndexError):
                    raise ValueError(f'bad entry for {name}: {held!r}') \
                        from None
                n = stream.n_kept
                reset = version != stream.version or not 0 <= n_held <= n
                since = 0 if reset else n_held
                entry = {'kind': stream.kind, 'version': stream.version,
                         'reset': reset, 'since': since, 'n': n,
                         'columns': stream.series(since)}
                if reset:
                    entry['meta'] = dict(stream.meta)
                out[name] = entry
            summary = run.summary(time.time(), self.stale_after)
        return {'i': i, 'summary': summary, 'streams': out}


def launch(cases: list, title: str = _NAME, port: int = 8766,
           interval: float = 5.0, stale_after: float = 900.0,
           idle_timeout: float = 1800.0, host: str = '127.0.0.1',
           timeout: float = 30.0) -> MonitorHandle:
    """Start a :class:`MonitorServer` in a separate process.

    The cases go through a JSON manifest in
    ``~/.cache/FotR/horses3d_monitor/``, next to the log of the process.

    Parameters
    ----------
    cases : list[dict]
        As in :class:`MonitorServer`.
    title, port, interval, stale_after, idle_timeout, host
        As in :class:`MonitorServer`. The default port, 8766, is the
        CODA one plus one, so that both monitors can run at once.
    timeout : float
        Seconds to wait for the server to listen. Default 30.

    Returns
    -------
    MonitorHandle

    Raises
    ------
    RuntimeError
        If the process exits or does not listen within ``timeout``; the
        message carries the end of its log.

    Examples
    --------
    ::

        mon = launch([{'path': 'outputs/adp_M_0.20',
                       'control': 'file_control_p2.control'}])
        mon.url
        mon.stop()
    """
    return live_monitor.launch(
        'FotR.solver_tools.horses3d_monitor', _NAME, cases, _CACHE_DIR,
        title=title, port=port, interval=interval, stale_after=stale_after,
        idle_timeout=idle_timeout, host=host, timeout=timeout,
    )


def _entries(paths: list) -> list:
    """Entries of case folders and control files given on the command line."""
    out = []
    for p in paths:
        out += control_entries(p)
    return out


def main(argv: Optional[list] = None) -> None:
    """Command line: ``python -m FotR.solver_tools.horses3d_monitor``."""
    live_monitor.run_cli(
        MonitorServer, 'python -m FotR.solver_tools.horses3d_monitor',
        'Live web monitor of HORSES3D runs (case folders or control '
        'files).', _entries, argv, default_port=8766,
    )


if __name__ == '__main__':
    main()
