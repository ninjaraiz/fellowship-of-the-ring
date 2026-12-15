# Viewer

A small server in a separate process and a three.js page in the browser, with no ParaView, VTK or
internet connection.

```python
lg = LEGOLAS('MESH/Wind_turbine_disk_fluid_cgns_g2_mesh.h5')
h = lg.viewer.show()        # http://127.0.0.1:8766/
h.stop()                    # or it stops by itself 30 min after the tab is closed
```

```sh
python -m FotR.characters.legolas.viewer MESH/mesh.h5 --port 8766
```

## Opening the page from another machine

The server listens on `127.0.0.1` only. If it runs on a remote machine, the local browser needs a
tunnel. With VS Code connected through Remote-SSH:

| Step | What to do |
|---|---|
| 1. Check the connection | The status bar must show `SSH: <machine>`; otherwise there is no ports tab. |
| 2. Open **PORTS** | `Ctrl+J` opens the bottom panel; the **PORTS** tab is next to **TERMINAL**. Also: `Ctrl+Shift+P` → *Focus on Ports View*. |
| 3. Forward the port | The port is the one in `h.url` (`8766` if it was free). If it is not listed: **Add Port** (*Forward a Port*), the number, Enter. Started from a VS Code terminal it is usually forwarded automatically; **from a notebook it may not be**, and it has to be added by hand. |
| 4. Open the page | In the **Forwarded Address** column, `Ctrl+click` or the globe icon. Usually `http://localhost:8766/`. |

Without VS Code: `ssh -L 8766:127.0.0.1:8766 <machine>` and open `http://localhost:8766/`.

> [!NOTE]
> If it does not load: the server stops after 30 minutes without the page open (`h` says whether
> it is alive); calling `show()` again stops the previous server of the same `lg.viewer` and reuses
> its port, so the forwarding still holds; if `8766` was busy on the remote machine, the server takes the next free port and
> the right one is `h.url`; if it was busy on the local PC, VS Code picks another and the column's
> address is the valid one, not the one Python prints.

## Controls

| Control | What it does |
|---|---|
| Zones | one checkbox per BC, with its colour and face count, and a button to frame it. `interior` marks zones with a cell on both sides; `no BC` (in red), exterior faces with no BC |
| Drawing | surface, edges or both. Edges are the **elements'** edges, following high-order nodes; triangulation diagonals are never drawn. Adjustable opacity |
| Colour | by zone, by the loaded solution (per-node values, each vertex with its element's), by a quality metric or by any per-cell field passed with `show(fields=...)`; with a legend and, for per-cell fields, the ten worst cells, selectable |
| Time | with a solution that has autosaves: slider, step and play, with a fixed colour scale |
| Layer | the layer of cells crossing an X, Y or Z plane (*crinkle slice*): one cell thick, with all its faces |
| Clip | the cells whose centroid lies on one side of the plane, whole; boundaries are clipped by the same plane on the GPU, so the domain opens up |
| Cell | clicking a face: type, order, zone, centroid, file element and its HORSES3D number (the same plus one), and per face the neighbour (selectable) or the boundary |
| Views | ±X, ±Y, ±Z, frame and PNG capture; a triad shows the orientation |

three.js 0.160.0 ships inside the package (`static/three/`, MIT licence), copied unchanged from the
official npm package with its sha256 checked in the tests. The page requests nothing outside its
own server.

## Cost

The server sends surfaces, never the volume: boundaries by name and the cells around the plane.
Each request is capped at **1 million triangles** (about 55 MB with edges); a larger zone is drawn
decimated (one face in k) and starts hidden. Change it with `show(max_triangles=...)`.

`show()` starts a process that reads the file again, because reading it is faster than sending it.
If the mesh was built in memory, it is first saved to `~/.cache/FotR/legolas/` and the server
deletes it after reading. The server is read-only and the page pings it every minute. To run the
server inside your own process: `lg.viewer.server().start()`.
