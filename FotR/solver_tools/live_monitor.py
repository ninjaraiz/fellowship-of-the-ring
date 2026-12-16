"""Shared parts of the live web monitors (CODA and HORSES3D).

A monitor is a small read-only HTTP server plus a thread that re-reads the
files of every case each ``interval`` seconds. The page polls the server
and plots the state with Plotly. Standard library only, so the server runs
in a process of its own without pandas, torch or FRODO.

Each solver supplies:

* a case class: ``label``, ``info``, ``lock``, ``update()`` and
  ``summary(now, stale_after)``;
* a :class:`MonitorServer` subclass that builds those cases
  (:meth:`MonitorServer.make_case`), names its page and answers
  ``/api/case`` (:meth:`MonitorServer.case_from_query`);
* a module that can be run with ``python -m`` and calls :func:`run_cli`.

See :mod:`FotR.solver_tools.coda_monitor` and
:mod:`FotR.solver_tools.horses3d_monitor`.

HTTP API (all ``GET``, JSON):

* ``/`` -- the page.
* ``/api/config`` -- title, polling interval and the list of cases.
* ``/api/summary`` -- the summary of every case.
* ``/api/case?i=<n>&...`` -- summary and rows of case ``n``; the other
  parameters belong to each solver.

The server only listens on 127.0.0.1 by default. On a shared machine any
user can reach a local port, so it is read-only and serves nothing but the
page and the files of the cases it was given.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Optional
from urllib.parse import parse_qs, urlparse

__all__ = ['MonitorServer', 'MonitorHandle', 'launch', 'run_cli']

_PORT_TRIES = 20


class MonitorServer:
    """HTTP server plus the thread that keeps the cases up to date.

    Subclasses set :attr:`name` and :attr:`page_path` and implement
    :meth:`make_case` and :meth:`case_from_query`.

    Parameters
    ----------
    cases : list[dict]
        One entry per case, passed to :meth:`make_case`.
    title : str or None
        Shown at the top of the page. Default :attr:`name`.
    interval : float
        Seconds between two reads of every case, and between two polls of
        the page. Default 5.
    stale_after : float
        Seconds without writes after which a running case is shown as
        ``'quiet'``. Default 900.
    idle_timeout : float
        Seconds without any request after which the server stops by
        itself; 0 never stops. Default 1800. An open page polls every
        ``interval`` seconds, so this only fires once nobody is watching.
    host : str
        Interface to listen on. Default ``'127.0.0.1'``.
    port : int
        First port to try; if it is taken, the next ones up to 20 more
        are tried. 0 lets the system choose. Default 8765.
    """

    #: Name of the monitor, for the default title and the messages.
    name = 'monitor'
    #: HTML page served at ``/``.
    page_path: Optional[str] = None

    def __init__(self, cases: list, title: Optional[str] = None,
                 interval: float = 5.0, stale_after: float = 900.0,
                 idle_timeout: float = 1800.0, host: str = '127.0.0.1',
                 port: int = 8765) -> None:
        """Build the cases and bind the port; nothing runs until
        :meth:`start` or :meth:`serve_forever`."""
        if not cases:
            raise ValueError('No case to monitor.')
        self.cases = [self.make_case(c) for c in cases]
        self.title = title or self.name
        self.interval = float(interval)
        self.stale_after = float(stale_after)
        self.idle_timeout = float(idle_timeout)
        self.last_request = time.time()
        self._stop = threading.Event()
        self._serving = False
        self._threads: list = []
        with open(self.page_path, 'rb') as fh:
            self.page = fh.read()
        self.httpd = self._bind(host, int(port))
        self.httpd.monitor = self

    # ── to implement ──────────────────────────────────────────────────────

    def make_case(self, entry: dict):
        """Build the case object of one entry of ``cases``."""
        raise NotImplementedError

    def case_from_query(self, i: int, query: dict) -> dict:
        """Payload of ``/api/case`` for case ``i``.

        Parameters
        ----------
        i : int
            Index of the case, already checked.
        query : dict
            Parsed query string (``urllib.parse.parse_qs``).
        """
        raise NotImplementedError

    # ── binding ───────────────────────────────────────────────────────────

    @staticmethod
    def _bind(host: str, port: int) -> ThreadingHTTPServer:
        """Listen on ``port`` or on the first free one after it."""
        last_error = None
        for p in ([0] if port == 0 else range(port, port + _PORT_TRIES + 1)):
            try:
                httpd = ThreadingHTTPServer((host, p), _Handler)
            except OSError as exc:
                last_error = exc
                continue
            httpd.daemon_threads = True
            return httpd
        raise OSError(f'No free port in {port}-{port + _PORT_TRIES} '
                      f'on {host}: {last_error}')

    @property
    def url(self) -> str:
        """Address of the page."""
        host, port = self.httpd.server_address[:2]
        return f'http://{host}:{port}/'

    # ── running ───────────────────────────────────────────────────────────

    def _poll(self) -> None:
        """Re-read every case each ``interval`` seconds; stop when idle."""
        while not self._stop.is_set():
            for case in self.cases:
                if self._stop.is_set():
                    return
                try:
                    with case.lock:
                        case.update()
                except OSError:
                    pass
            if (self.idle_timeout > 0
                    and time.time() - self.last_request > self.idle_timeout):
                print(f'Idle for {self.idle_timeout:.0f} s: stopping.',
                      flush=True)
                threading.Thread(target=self.stop, daemon=True).start()
                return
            self._stop.wait(self.interval)

    def start(self) -> 'MonitorServer':
        """Serve from background threads and return at once."""
        self._serving = True
        for target in (self._poll, self.httpd.serve_forever):
            th = threading.Thread(target=target, daemon=True)
            th.start()
            self._threads.append(th)
        return self

    def serve_forever(self) -> None:
        """Serve until :meth:`stop`, the idle timeout or Ctrl-C."""
        poller = threading.Thread(target=self._poll, daemon=True)
        poller.start()
        self._serving = True
        try:
            self.httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            self._stop.set()
            self.httpd.server_close()

    def stop(self) -> None:
        """Stop the poller and the HTTP server."""
        self._stop.set()
        if self._serving:
            # shutdown() waits for serve_forever(), which may never have run.
            self._serving = False
            self.httpd.shutdown()
        self.httpd.server_close()

    # ── API payloads ──────────────────────────────────────────────────────

    def config(self) -> dict:
        """Payload of ``/api/config``."""
        return {
            'title': self.title, 'interval': self.interval,
            'stale_after': self.stale_after,
            'cases': [{'i': i, 'label': c.label, 'info': c.info}
                      for i, c in enumerate(self.cases)],
        }

    def summary(self) -> dict:
        """Payload of ``/api/summary``."""
        now = time.time()
        out = []
        for i, case in enumerate(self.cases):
            with case.lock:
                s = case.summary(now, self.stale_after)
            s['i'] = i
            out.append(s)
        return {'now': now, 'cases': out}


class _Handler(BaseHTTPRequestHandler):
    """Routes of :class:`MonitorServer`; nothing else is served."""

    server_version = 'FotR-live-monitor'

    def do_GET(self) -> None:
        """Answer the page or one of the three API routes."""
        monitor: MonitorServer = self.server.monitor
        monitor.last_request = time.time()
        url = urlparse(self.path)
        try:
            if url.path in ('/', '/index.html'):
                self._send(200, monitor.page, 'text/html; charset=utf-8')
            elif url.path == '/api/config':
                self._json(monitor.config())
            elif url.path == '/api/summary':
                self._json(monitor.summary())
            elif url.path == '/api/case':
                q = parse_qs(url.query)
                i = int(q.get('i', ['-1'])[0])
                if not 0 <= i < len(monitor.cases):
                    self._json({'error': f'no case {i}'}, 404)
                    return
                self._json(monitor.case_from_query(i, q))
            else:
                self._json({'error': 'not found'}, 404)
        except ValueError as exc:
            self._json({'error': str(exc)}, 400)

    def _json(self, payload: dict, code: int = 200) -> None:
        body = json.dumps(payload, allow_nan=False).encode('utf-8')
        self._send(code, body, 'application/json')

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args) -> None:
        """Keep the polling out of the server log."""


class MonitorHandle:
    """A monitor server running in a process of its own.

    Returned by :func:`launch`. The process outlives the Python session
    that started it and stops by itself after ``idle_timeout`` seconds
    without the page open.

    Attributes
    ----------
    url : str
        Address of the page (on the machine that runs the server).
    pid : int
        Process id.
    log_path : str
        Output of the server process.
    manifest_path : str
        JSON with the cases it was given.
    name : str
        Name of the monitor, for ``repr``.
    """

    def __init__(self, url: str, process: subprocess.Popen,
                 log_path: str, manifest_path: str,
                 name: str = 'monitor') -> None:
        self.url = url
        self.pid = process.pid
        self.log_path = log_path
        self.manifest_path = manifest_path
        self.name = name
        self._process = process

    def alive(self) -> bool:
        """True while the server process runs."""
        return self._process.poll() is None

    def stop(self, timeout: float = 5.0) -> None:
        """Terminate the server process (kill it after ``timeout`` s)."""
        if not self.alive():
            return
        self._process.terminate()
        try:
            self._process.wait(timeout)
        except subprocess.TimeoutExpired:
            self._process.kill()
            self._process.wait(timeout)

    def __repr__(self) -> str:
        state = 'running' if self.alive() else 'stopped'
        return f'<{self.name} {self.url} pid={self.pid} {state}>'

    def _repr_html_(self) -> str:
        state = 'running' if self.alive() else 'stopped'
        return (f'{self.name} <a href="{self.url}" target="_blank">'
                f'{self.url}</a> (pid {self.pid}, {state})')


def _ready(name: str) -> str:
    """First line the server process prints, followed by its URL."""
    return f'{name}: '


def launch(module: str, name: str, cases: list, cache_dir: str,
           title: Optional[str] = None, port: int = 8765,
           interval: float = 5.0, stale_after: float = 900.0,
           idle_timeout: float = 1800.0, host: str = '127.0.0.1',
           timeout: float = 30.0) -> MonitorHandle:
    """Start the monitor of ``module`` in a separate process.

    The cases go through a JSON manifest in ``cache_dir``, next to the log
    of the process.

    Parameters
    ----------
    module : str
        Module run with ``python -m``; its ``main`` calls :func:`run_cli`.
    name : str
        Name of the monitor (``MonitorServer.name`` of that module).
    cases : list[dict]
        Entries for its ``MonitorServer``; they must be JSON-compatible.
    cache_dir : str
        Folder for the manifest and the log.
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
    """
    os.makedirs(cache_dir, exist_ok=True)
    stem = os.path.join(
        cache_dir, f"monitor-{time.strftime('%Y%m%d-%H%M%S')}-{os.getpid()}"
    )
    manifest_path, log_path = stem + '.json', stem + '.log'
    with open(manifest_path, 'w') as fh:
        json.dump({'title': title or name, 'cases': cases}, fh, indent=1)

    # The child must import FotR even when this session found it through
    # sys.path rather than an installed package.
    repo = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))))
    env = dict(os.environ)
    env['PYTHONPATH'] = os.pathsep.join(
        p for p in (repo, env.get('PYTHONPATH')) if p
    )
    cmd = [sys.executable, '-m', module,
           '--manifest', manifest_path, '--host', host, '--port', str(port),
           '--interval', str(interval), '--stale-after', str(stale_after),
           '--idle-timeout', str(idle_timeout)]
    with open(log_path, 'w') as log_fh:
        process = subprocess.Popen(
            cmd, stdout=log_fh, stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL, env=env, start_new_session=True,
        )

    ready = _ready(name)
    deadline = time.time() + timeout
    while time.time() < deadline:
        with open(log_path, errors='replace') as fh:
            text = fh.read()
        for line in text.splitlines():
            if line.startswith(ready):
                return MonitorHandle(line[len(ready):].strip(), process,
                                     log_path, manifest_path, name)
        if process.poll() is not None:
            raise RuntimeError(
                f'The monitor exited with code {process.returncode}:\n'
                f'{text[-2000:]}'
            )
        time.sleep(0.2)
    process.terminate()
    raise RuntimeError(f'The monitor did not start within {timeout} s; '
                       f'see {log_path}.')


def run_cli(server_cls: type, prog: str, description: str,
            entries_from_paths, argv: Optional[list] = None,
            default_port: int = 8765) -> None:
    """Command line shared by the monitors.

    Parameters
    ----------
    server_cls : type
        :class:`MonitorServer` subclass.
    prog, description : str
        For ``argparse``.
    entries_from_paths : callable
        Turns the positional paths into case entries.
    argv : list or None
        Arguments; default ``sys.argv[1:]``.
    default_port : int
        Port tried first when ``--port`` is not given. Default 8765.
    """
    parser = argparse.ArgumentParser(prog=prog, description=description)
    parser.add_argument('cases', nargs='*', help='case folders')
    parser.add_argument('--manifest', help='JSON written by launch()')
    parser.add_argument('--title', default=None)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=default_port)
    parser.add_argument('--interval', type=float, default=5.0)
    parser.add_argument('--stale-after', type=float, default=900.0)
    parser.add_argument('--idle-timeout', type=float, default=1800.0)
    args = parser.parse_args(argv)

    cases, title = [], None
    if args.manifest:
        with open(args.manifest) as fh:
            manifest = json.load(fh)
        cases = list(manifest['cases'])
        title = manifest.get('title')
    try:
        cases += entries_from_paths(args.cases)
    except ValueError as exc:
        parser.error(str(exc))
    if not cases:
        parser.error('give case folders or --manifest')

    server = server_cls(
        cases, title=args.title or title, interval=args.interval,
        stale_after=args.stale_after, idle_timeout=args.idle_timeout,
        host=args.host, port=args.port,
    )
    print(f'{_ready(server_cls.name)}{server.url}', flush=True)
    print(f'{len(server.cases)} case(s), pid {os.getpid()}. Ctrl-C to stop.',
          flush=True)
    server.serve_forever()
