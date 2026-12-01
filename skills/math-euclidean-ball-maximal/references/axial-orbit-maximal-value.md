# Fixed-query maximal value for an orbit mixture

Keep the query and orbit mixture fixed, and put \(s=R^2\). This tool encloses
\[
\sup_{s>0} \frac{\mu(B(x,\sqrt{s}))^2}{s^d} =
\bigl(\omega_d M_B^c\mu(x)\bigr)^2.
\]
The square keeps comparison rational in every dimension. The input uses the
[open-ball mass schema](axial-orbit-ball-mass.md) with
the ball radius and claimed mass fields omitted. A known positive normalized
threshold \(\tau=\omega_d\alpha\) can be compared with the returned bracket
using \(\tau^2\).

For each orbit with axial separation squared \(A\) and transverse radii
\(r,\rho\), its minimum and maximum squared distances are
\(A+(r-\rho)^2\) and \(A+(r+\rho)^2\).
When the minimum over all orbits is positive, smaller radii contribute zero.
Above twice the maximum squared distance the entire mass is inside the
ball and the score decreases. For \(0<a\le s\le b\) the interval upper
bound is \(\mu(B(x,\sqrt b))_{\rm upper}^2/a^d\). The lower bound comes
from an evaluated radius with certified mass. Bisect the interval with
the largest remaining upper bound. Each finite run returns both bounds,
even if the requested gap exceeds the refinement available from the
split budget and angular precision. Adjust these with `--max-splits` and
`--cap-bits` to refine the enclosure.

If the query lies on an orbit, a singleton or two-point orbit contributes
positive mass at every radius. A positive-radius sphere with \(m\ge2\)
contributes at least \(cR^{m-1}\) for small \(R\) by its first-coordinate
density near \(1\). In ambient dimension \(d=k+m\) the normalized ratio
is unbounded. These are fixed-query statements for the supplied finite
positive measure. A volume estimate for a weak level set requires
additional information about the queries.

~~~sh
python3 -B scripts/enclose_axial_orbit_maximal_value.py \
  --input examples/axial-orbit-maximal-value-sphere.json
~~~

For the example with \(m=3,r=1,\rho=2\), the open-ball mass on
\(1\le s\le9\) is \((s-1)/8\). Differentiating
\((s-1)^2/(64s^3)\) gives the exact maximum \(1/432\) at \(s=3\).
The point-mass example illustrates a supremum approached immediately above
a distance at which the open ball still excludes the source.
