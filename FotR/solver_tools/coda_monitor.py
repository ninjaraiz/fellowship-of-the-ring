"""Live web monitor for CODA runs: a small page that follows a list of cases.

A background thread re-reads each case's Slurm log every ``interval``
seconds (:class:`~FotR.solver_tools.coda_log.CodaCase`) and a small HTTP
server hands the state to ``coda_monitor.html``, which plots it with
Plotly. Standard library only, so the server runs in a process of its own
without pandas, torch or FRODO.

The usual entry point is :meth:`CODAResiduals.monitor_cases`, which picks
the cases from a FRODO database and calls :func:`launch`. From a shell::

    python -m FotR.solver_tools.coda_monitor outputs/aoa_4.3363_mach_0.7247 \\
        outputs/aoa_4.9831_mach_0.8085 --port 8765

HTTP API (all ``GET``, JSON):

* ``/`` -- the page.
* ``/api/config`` -- title, polling interval and the list of cases.
* ``/api/summary`` -- :meth:`CodaCase.summary` of every case.
* ``/api/case?i=<n>&since=<row>&log=<log id>`` -- summary of case ``n``
  plus its columns from row ``since`` on. When ``log`` is not the log the
  case follows now (it was restarted), ``reset`` is true and the columns
  start at row 0.

The server, the handle of its process and the command line are shared with
the HORSES3D monitor (:mod:`FotR.solver_tools.live_monitor`). It only
listens on 127.0.0.1 by default. On a shared machine any user can reach a
local port, so it is read-only and serves nothing but the page and the logs
of the cases it was given.
"""

from __future__ import annotations

import os
import time
from typing import Optional

from . import live_monitor
from .coda_log import CodaCase
from .live_monitor import MonitorHandle

__all__ = ['MonitorServer', 'MonitorHandle', 'launch', 'main']

_HTML = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'coda_monitor.html')
_CACHE_DIR = os.path.join(os.path.expanduser('~'), '.cache', 'FotR',
                          'coda_monitor')
_NAME = 'CODA monitor'


class MonitorServer(live_monitor.MonitorServer):
    """Live monitor of CODA cases (see :class:`live_monitor.MonitorServer`).

    Parameters
    ----------
    cases : list[dict]
        One ``{'path': ..., 'label': ..., 'info': {...}}`` per case;
        ``label`` and ``info`` are optional (see :class:`CodaCase`).
    title, interval, stale_after, idle_timeout, host, port
        As in :class:`FotR.solver_tools.live_monitor.MonitorServer`.

    Examples
    --------
    ::

        srv = MonitorServer([{'path': 'outputs/aoa_4.3363_mach_0.7247'}],
                            port=0).start()
        print(srv.url)
        srv.stop()
    """

    name = _NAME
    page_path = _HTML

    def make_case(self, entry: dict) -> CodaCase:
        """One :class:`CodaCase` per entry."""
        return CodaCase(entry['path'], entry.get('label'), entry.get('info'))

    def case_from_query(self, i: int, query: dict) -> dict:
        """``/api/case?i=<n>&since=<row>&log=<log id>``."""
        return self.case(i, int(query.get('since', ['0'])[0]),
                         query.get('log', [''])[0])

    def case(self, i: int, since: int = 0, log: str = '') -> dict:
        """Summary of case ``i`` and its columns from row ``since`` on.

        When ``log`` is not the log the case follows now (it was
        restarted), ``reset`` is true and the columns start at row 0.
        """
        case = self.cases[i]
        with case.lock:
            current = case.log_id or ''
            n = case.log.n_rows if case.log else 0
            reset = log != current or since > n or since < 0
            start = 0 if reset else since
            return {
                'i': i, 'log': current, 'reset': reset, 'since': start,
                'n': n, 'columns': case.series(start),
                'summary': case.summary(time.time(), self.stale_after),
            }


def launch(cases: list, title: str = _NAME, port: int = 8765,
           interval: float = 5.0, stale_after: float = 900.0,
           idle_timeout: float = 1800.0, host: str = '127.0.0.1',
           timeout: float = 30.0) -> MonitorHandle:
    """Start a :class:`MonitorServer` in a separate process.

    The cases go through a JSON manifest in ``~/.cache/FotR/coda_monitor/``,
    next to the log of the process.

    Parameters
    ----------
    cases : list[dict]
        As in :class:`MonitorServer`.
    title, port, interval, stale_after, idle_timeout, host
        As in :class:`MonitorServer`.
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

        mon = launch([{'path': 'outputs/aoa_4.3363_mach_0.7247'}])
        mon.url
        mon.stop()
    """
    return live_monitor.launch(
        'FotR.solver_tools.coda_monitor', _NAME, cases, _CACHE_DIR,
        title=title, port=port, interval=interval, stale_after=stale_after,
        idle_timeout=idle_timeout, host=host, timeout=timeout,
    )


def main(argv: Optional[list] = None) -> None:
    """Command line: ``python -m FotR.solver_tools.coda_monitor``."""
    live_monitor.run_cli(
        MonitorServer, 'python -m FotR.solver_tools.coda_monitor',
        'Live web monitor of CODA runs (one Slurm log per case folder).',
        lambda paths: [{'path': os.path.abspath(p)} for p in paths], argv,
    )


if __name__ == '__main__':
    main()
