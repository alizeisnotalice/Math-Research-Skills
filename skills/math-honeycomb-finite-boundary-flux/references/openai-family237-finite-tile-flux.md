# Family 237: finite tile, port, and nest interface

This card deliberately isolates the finite combinatorial interface shared by the
three sources below.  The exact checker handles a boundary port and, optionally, one marked internal cut in a finite convex domain.

## Common finite interface

Fix a finite convex union of triangular tiles, its honeycomb mid-edge ports,
and an orientation convention.  A port-to-port walk visits distinct honeycomb
vertices and receives one factor
\(\rho=(2\cos(\pi/8))^{-1}\) per visited vertex.  With the signed turning
phase, branching at an unvisited center conserves mass and a first return
cancels with the reversal of its unfinished simple loop.  Thus the finite
signed exit flux is one.  In a convex tile domain, the real exit phase lies in
\([\cos(3\pi/8),1]\).

For a supplied internal mid-edge, the checker independently enumerates the
uncut and stopped walks for every boundary source. The stopped walk ends at
the cut before it visits the opposite triangle. The full calculation collects
the exit paths that traverse the marked edge. It compares the two exact
signed sums and verifies conservation in both enumerations. The next step
of Lemma 11.4 introduces an interior-source recurrence over polygon nests,
with its own orientation and fugacity-two convention.

## Exact finite audit

Use `scripts/check_honeycomb_boundary_flux.py` only after its face-incidence,
disk Euler-characteristic, simple-boundary-cycle, and marked-port checks pass.
It works over \(\mathbb Q[z]/(z^8+1)\), so the reported flux equality contains
no floating-point inference.  The checked six-triangle disk returns exit flux
`[1,0,0,0,0,0,0,0]`, collision flux all zero, and exit status 0.  The
disconnected two-triangle fixture is rejected before enumeration (exit status
2); it is a scope-gate test, not a counterexample.

Do not infer a polygon-nest partition function, an infinite-strip limit, a
bridge mass, a cylinder pressure, a minimizer, or a scaling exponent from this
finite audit.  Those statements use further inputs in the individual papers.

## Fixed sources and adopted pages

- *Cylinder loop weights and planar nesting*, physical PDF pp. 90--91,
  SHA-256 `2e5effc6ded133601d01d0608f8031145b1fdc6519949b424c92bad191a4b209`.
  Lemma 11.4 starts with two stopped outlets at the marked mid-edge. The adopted calculation compares the two sums for each boundary source.
  [Official manuscript](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cylinder-loop-weights-and-planar-nesting-September-26-2026/main.pdf)
- *Critical honeycomb chords with prescribed boundary endpoints*, physical PDF
  p. 5, SHA-256 `6b7adfc0aa278ae3ab692114466887bbf4656cb6adb2677ac16dd467b9d39fe1`.
  This page records the local phase, conservation, loop-reversal cancellation,
  finite signed exit mass, and convex real-phase interval.  Adopted scope:
  local finite cancellation only.
  [Official manuscript](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-honeycomb-chords-with-prescribed-boundary-endpoints-September-26-2026/main.pdf)
- *Disk transfer representations and confined bridge mass*, physical PDF p. 3,
  SHA-256 `d64dc634fe49d994dec4bfed9d5d4656791b4679f7e62ccc84f4434752ed5d45`.
  This page fixes the honeycomb directions, mid-edge port convention, distinct
  visited vertices, and critical vertex-count weight.  Adopted scope: finite
  port and normalization convention only.
  [Official manuscript](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Disk%2Dtransfer-representations-and-confined-bridge-mass-September-26-2026/main.pdf)


For the optional input `marked_internal_edge`, specify the two triangular-lattice
vertices of an edge shared by two faces. The following fixture checks all six
boundary sources of a six-triangle hexagon.

```sh
python3 scripts/check_honeycomb_boundary_flux.py examples/hexagon-marked-internal-cut.json
```

Both totals have coefficient vector `[-3/2,0,5/2,0,0,0,-5/2,0]`. This
enumeration scales with the number of finite walk histories. Use it on small
exact arrangements.
