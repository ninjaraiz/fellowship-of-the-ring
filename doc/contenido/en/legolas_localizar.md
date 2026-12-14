# Locate

Which cell a point falls in, with curved faces, and what HORSES3D's actuator disk would do with the
same stations.

```python
lg.locate.points([[3.66, 1.355, 0.817]])          # cell and reference coordinates
lg.locate.horses3d_ad('ActuatorDef/Act_ActuatorDiskDef.dat', nranks=4)
read_actuator_points('Act_ActuatorDiskDef.dat')    # stations as HORSES3D places them
```

| Method | What it does |
|---|---|
| `points` | exact search: candidate cells by their centroids (k-d tree) and bounding boxes, and Newton on each hexahedron's curved map (Lagrange through its nodes, any order); barycentric coordinates in tetrahedra. Returns the cell, ξ ∈ [−1, 1]³, the file element and, if the point is outside, the distance |
| `horses3d_ad` | reproduces HORSES3D's `FindActuatorPointElementAD`: each MPI rank takes its **first** element whose *trilinear* shape contains the point, and only there tries the curved shape. A point between the chord and the arc of a curved face is lost, and the solver stops with «Actuator disk point not found in mesh». Returns which points are found, which would be lost while inside the fluid and each point's maximum curved ‖ξ‖ (just above 1: at risk with another rank count) |
| `read_actuator_points` | the stations of an `Act_ActuatorDiskDef.dat` (models A and B), read by position like the solver: plane x = x_hub, angle from +y towards +z |

> [!NOTE]
> Validated against `check_ad_points.py`, which this generalises to any Ngeo: with the turbine's
> `.dat`, 0 points lost with 1 and 4 ranks; with the last station at r = 0.446, 48 lost and maximum
> ‖ξ‖ 1.048558 in both cases, number for number. The exact search finds all 2304 points inside the
> fluid.

> [!WARNING]
> Prisms and pyramids cannot be located yet: a point only they could contain is reported as
> outside.
