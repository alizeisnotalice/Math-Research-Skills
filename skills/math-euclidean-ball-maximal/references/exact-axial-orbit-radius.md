# Exact radius maximum for three-dimensional transverse orbits

For a finite mixture of uniform two-sphere orbits, fix one query and write
\(s=R^2\). An orbit with axial separation squared \(A\), query transverse
radius \(r\), orbit radius \(\rho\), and mass \(m\) contributes
\[
 m\frac{s-A-(r-\rho)^2}{4r\rho}
\]
between its two tangency values when \(r\rho>0\). It contributes zero or its
whole mass outside that interval. A zero transverse product is a strict
fixed-distance jump. Therefore on each open tangency cell the captured mass
is \(as+b\) with rational coefficients, and the squared normalized average is
\[
 \frac{(as+b)^2}{s^d}.
\]
Its only positive interior stationary point is
\(s=db/((2-d)a)\). The script checks that rational value, both one-sided
tangency limits, and every actual open-ball knot. It sorts the tangencies and
walks them once, maintaining the running mass and its slope. The report marks
whether a winning value is attained. A source orbit through the query makes this
fixed-query normalized average unbounded in ambient dimension at least three.

~~~sh
python3 -B scripts/exact_axial_orbit_radius.py \
  --input examples/exact-axial-orbit-radius-sphere.json
~~~

The unit-mass example has \(r=1,\rho=2\). Its maximum is \(1/432\) at
\(s=3\). This calculation neither integrates over queries nor proves a
weak-type bound.
