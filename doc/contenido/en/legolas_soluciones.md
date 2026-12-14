# Solutions

`lg.solution` maps a HORSES3D solution onto the mesh, node by node, and the viewer draws it.

```python
lg = LEGOLAS.from_control('outputs/marino_A_tsr_6.0/file_control_p3.control')  # mesh + solution
lg.solution                                   # p, nodes (Gauss/GL), t, iteration, variables
lg.solution.node_field('u')                   # (cells, mesh nodes per cell)
lg.solution.cell_field('u')                   # element mean
lg.solution.load('RESULTS/adA_g2p3_0000500000.hsol', physical=True)   # another one, in SI
lg.viewer.show()                              # starts coloured by Mach
```

## From solution to mesh

An `.hsol` stores, per element, the solution at (p+1)³ Gauss or Gauss–Lobatto nodes, in the element
order of the mesh `.h5`. LEGOLAS evaluates each element's polynomial at the geometric nodes
(equispaced, order Ngeo), and each vertex the viewer draws takes **its** element's value: the
inter-element jumps of a DG solution show as they are, without averaging. Primitive variables (ρ, u,
v, w, p, T, Mach, Cp and ‖V‖) are computed at the solution nodes and then interpolated.

> [!NOTE]
> Validated against the solver: LEGOLAS's geometry evaluated at the solution nodes reproduces the
> coordinates of HORSES3D's `.hmesh` to 10⁻¹⁴ (turbine, Gauss nodes, p = 2, 3 and 4; sphere,
> Gauss–Lobatto, p = 2).

| Entry point | What it does |
|---|---|
| `LEGOLAS.from_control(control)` | opens the case as HORSES3D does: `mesh file name` and `solution file name` from the `.control`, relative to its folder; `solution=` for another `.hsol` (an autosave) or `''` for none |
| `lg.solution.load(path, physical=False)` | a volume solution of this mesh (final or autosave); `physical=True` in SI. Checks that the element count matches |
| `node_field` / `cell_field` / `point_field` | per (cell, node); element mean; one value per mesh node, averaged across cells (for `to_vtu(point_fields=...)`) |
| `lg.viewer.show()` | with a loaded solution, the page starts coloured by Mach, with a «Solution» group in the selector; `show(solution=...)` for another one |

## Time series

`lg.solution.series()` lists the autosaves of the loaded solution (same name and same p:
`<name>.hsol` and `<name>_<iteration>.hsol`), sorted by iteration and with their time. The viewer
offers them in the **Time** panel. Each instant is read on request and the latest ones stay in
memory; the colour scale is that of the instant at which the variable was chosen, so colours can be
compared. `show(series=False)` disables it.

## Statistics and sampling

`lg.solution.load()` also reads statistics files (`<solution>.stats.hsol`, from the
`#define statistics` block): `u`, `v`, `w` and `Vmag` are the mean velocity; `uu`, `vv`, `ww`, `uv`,
`uw` and `vw`, the Reynolds stresses (fluctuations: ⟨u′u′⟩ = ⟨uu⟩ − ⟨u⟩²); `tke`, the turbulent
kinetic energy; and `rho`, the mean density.

`lg.solution.sample(xyz)` evaluates the solution at arbitrary points: it locates each point in its
element (`lg.locate.points`, with the curved shape) and evaluates that element's polynomial there.
The value is the solver's discretisation, not an interpolation between nodes; points outside the
mesh give NaN.

```python
st = lg.solution.load('RESULTS/adA_g2p3.stats.hsol')       # means from t = 35 to 40
y = np.linspace(1.355 - 0.894, 1.355 + 0.894, 201)          # y/R from -2 to 2
line = np.column_stack([np.full_like(y, 4.554), y, np.full_like(y, 0.817)])
r = st.sample(line, ['u', 'tke'])
a = 1 - r['u']                                                # wake deficit at x/D = 1
```

> [!NOTE]
> With Mariño's turbine (model A, p = 2, steady wake), the mean velocity sampled at the positions of
> the six `.control` probes matches the probes to the fourth digit.

> [!WARNING]
> Not yet: p-adaptive solutions, gradients (vorticity, Q criterion), surfaces (`.surf.hsol`) and
> faces at the solution order when p > Ngeo.
