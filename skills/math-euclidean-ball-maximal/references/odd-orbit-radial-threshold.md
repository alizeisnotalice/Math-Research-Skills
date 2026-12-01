# Exact strict radial thresholds in odd transverse dimension

`scripts/decide_odd_orbit_radial_threshold.py` decides one fixed-query
question for a finite mixture of rotational orbits.  Its input is an exact JSON
object:

```json
{
  "axial_dimension": 1,
  "transverse_dimension": 5,
  "query_axial": ["0"],
  "query_transverse_radius": "1",
  "threshold": "1/169",
  "atoms": [
    {"axial": ["0"], "transverse_radius": "2", "mass": "1"}
  ]
}
```

All non-integral values are strings denoting rational numbers.  The schema for
`atoms` and the orbit geometry are shared with
`certify_axial_orbit_ball_mass.py`.  It requires an odd
`transverse_dimension m >= 3` and a nonnegative rational `threshold`.

For the ambient dimension `d`, and for the open-ball mass `M(s)` at squared
radius `s>0`, the exact decision is whether there is an actual radius such
that

\[
 M(s)>\tau s^{d/2}.
\]

On acceptance the output contains a rational `witness_squared_radius`, its
strictly containing `witness_open_cell`, the exact mass, and the strictly
positive squared margin

\[
 M(s)^2-\tau^2s^d.
\]

The comparison is squared only because both sides are nonnegative; strictness
is preserved.  A rejection means that the program has checked the strict
inequality on every open cell, not merely failed to find a sampled radius.

## Exact cell polynomials and endpoint conventions

For an orbit with axial squared separation `a`, query radial coordinate `r`,
and orbit radius `rho`, its two tangencies are

\[
 a+(r-\rho)^2,\qquad a+(r+\rho)^2.
\]

Between all such tangencies the cap threshold is affine in `s`.  The program
substitutes that affine expression into the exact odd-sphere polynomial used
by `spherical_cap_mass_interval.py:odd_cap_mass`, so the complete mass is a
rational polynomial `M(s)` on the cell.

The cells are open.  When `r*rho=0`, the orbit is at fixed distance and its
whole mass is added only to the cell strictly to the right of that distance.
Thus a boundary jump is not incorrectly counted in its open ball at equality.
For nondegenerate caps, a strict positive value at a tangency persists into an
adjacent cell; testing the open cells therefore neither loses a witness nor
turns a boundary equality into a witness.

The unbounded terminal cell is reduced to a finite interval exactly.  If the
total mass is `T` and `tau>0`, the code doubles an integer `B` until
`tau^2 B^d>T^2`; after `B` the comparison polynomial is certainly negative.
For `tau=0`, the constant positive terminal mass supplies a direct finite
witness.

## Sturm certificate mechanism

On a cell, set

\[
 P(s)=M(s)^2-\tau^2s^d\in\mathbb Q[s].
\]

The script performs polynomial arithmetic over `fractions.Fraction`, removes
the polynomial gcd with its derivative, and uses the resulting exact Sturm
sequence to count distinct roots in each rational open interval.  It then
uses the first nonzero one-sided Taylor coefficient at an endpoint to obtain
the sign in that endpoint germ.  This last step is important: a naive dyadic
search can fail to terminate around a repeated irrational root such as
`-(s^2-2)^2`.  If a positive endpoint germ is certified, dyadic rationals
approaching that endpoint are tried until one is strictly positive.  Only a
cell with at least two distinct roots is subdivided.

Consequently every reported witness is rational and is checked by direct exact
substitution.  There are no floating-point comparisons, numerical root
approximations, or external CAS dependencies.  The implementation uses only
the Python standard library; it intentionally does not require SymPy.

## Regression fixtures

Run:

```sh
python3 skills/math-euclidean-ball-maximal/scripts/decide_odd_orbit_radial_threshold.py --self-test
```

The fixtures include the (m=5), (d=6) shell with `r=1`, `rho=2`, for which
on \(1<s<9\)

\[
 M(s)=\frac{(s-1)^2(13-s)}{256},\qquad
 \max \frac{M(s)}{s^3}=\frac1{169}\quad\hbox{at }s=\frac{13}{5}.
\]

Accordingly `odd-orbit-radial-threshold-equality.json` rejects the strict
threshold `1/169`; the `-lower` fixture accepts `1/170`; and the `-higher`
fixture rejects `1/168`.  The self-test also includes a repeated irrational
root regression and a fixed-distance jump rejection.

This is a finite-mixture, fixed-query radial decision procedure.  It does not
establish a maximal-operator weak-type bound or replace a general geometric
proof.
