# All-radius axial-orbit receiver upper certificate

For a finite source mixture
\[
 \mu=\sum_j a_j\,(\delta_{y_j}\otimes\sigma_{\rho_j}),\qquad
 a_j>0,
\]
in \(\mathbb R^k\times\mathbb R^m\), this checker proves on each listed
closed axial/radial receiver block that
\[
 \sup_{R>0}\frac{\mu(B(x,R))}{R^{k+m}}\leq\tau .
\]
It is an upper certificate for the displayed source and receiver only; it
does not prove a global weak-type estimate.

## Input and output

Every numerical datum is an exact rational JSON string.  The input fields are
`axial_dimension`, `transverse_dimension`, `atoms`, `tau`,
`radius_squared_cutoff`, `subdivisions`, `cap_precision_bits`, and `blocks`.  An atom has `axial`,
`transverse_radius`, and `mass`; a block has `axial_lower`, `axial_upper`,
`radial_lower`, and `radial_upper`.

`subdivisions` is the explicit finite squared-radius mesh budget and
`cap_precision_bits` (at least 8) is the directed dyadic cap/square-root
precision.  For each cell `[a,b]`, it outputs an upper mass enclosure at `b` and checks
its square against \(\tau^2a^{k+m}\).  The tail `s=R^2>=cutoff` is bounded by
the total source mass.  Thus an accepted receipt covers all positive radii,
including cell endpoints; the open-ball convention is retained when a source
lies exactly at a boundary.

## Uniform cap bound

Let \(A\) be the minimum squared axial distance from an orbit's axial point
to the closed axial box.  At query transverse radius \(r\) and squared ball
radius \(s\), the cap threshold is
\[
 t(r)=\frac{A+r^2+\rho^2-s}{2r\rho}
     =\frac{r+C/r}{2\rho},\qquad C=A+\rho^2-s .
\]
For \(C>0\), its unrestricted minimum is \(\sqrt C/\rho\).  The script
first checks `C <= radial_lower^2` and `C >= radial_upper^2`, using the
respective exact endpoint when the constrained minimizer is there.  Only when
the minimizer lies strictly inside does it compute a directed rational lower
square root and feed that lower threshold to the decreasing spherical-cap mass
function.  This is intentionally conservative; a strict square-root enclosure
is reported as nonexact even if the cap formula at that lower endpoint is
rational.  For \(C\leq0\), it treats the left endpoint,
the `r=0` full-orbit case, and the boundary half-cap separately.  `m=1` uses
the exact two-point orbit; `rho=0` uses an exact fixed-distance condition.

If an orbit intersects a listed *closed* receiver block, the normalized
height is unbounded as `R` tends to zero.  The checker returns
`rejected-support-intersection`; it never treats that case as an accepted
zero-distance shortcut.  A nonintersection mesh failure is only
`unresolved-mesh-or-tail`, not a mathematical disproof.

## Receipts

Run the accepted equality case and the two negative controls:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_axial_orbit_receiver_upper.py --input examples/axial-orbit-receiver-upper-positive.json
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_axial_orbit_receiver_upper.py --input examples/axial-orbit-receiver-upper-too-small.json
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_axial_orbit_receiver_upper.py --input examples/axial-orbit-receiver-upper-support-hit.json
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_axial_orbit_receiver_upper.py --input examples/axial-orbit-receiver-upper-endpoint.json
```

The first has `k=1,m=3`, one unit point mass at the origin, and receiver
`[2,3] x [0,1]`.  Its exact upper height is `1/16`; equality is accepted and
the `1/17` receipt is unresolved.  The last receipt is a genuine support
intersection rejection.  The endpoint receipt exercises the exact constrained
left-endpoint branch for a separated annulus.
