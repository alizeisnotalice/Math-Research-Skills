# Diameter pairs bound the complete atomic level set

For finitely many distinct rational points with positive masses \(w_a\),
let \(W=\sum_a w_a\), \(d\) be the ambient dimension, and
\(\tau=\alpha\omega_d\). The level ratio is
\[
 S=\frac{\alpha}{W}\big|\{x:M_B^c\mu(x)>\alpha\}\big|.
\]

For each pair \(a,b\), write \(D=\|a-b\|\). A witness ball whose captured
set has diameter pair \(a,b\) captures only points within distance \(D\)
of both \(a\) and \(b\). Let \(T_{ab}\) be the total input mass of those
points. The witness has radius strictly below
\(R=(T_{ab}/\tau)^{1/d}\). It follows that its center lies in the open
equal-radius lens at \(a,b\). By the squared-distance identity at the
midpoint, the lens lies in a ball of radius
\(\sqrt{(R^2-D^2/4)_+}\). The lens has normalized volume at most
\[
 \frac{\tau}{W}(R^2-D^2/4)_+^{d/2}.
\]
Tangency gives an empty open lens. Adding this estimate across pairs
bounds the region with a multi-atom witness. Every center with a
single-atom witness belongs to an open ball of radius
\(r_a=(w_a/\tau)^{1/d}\) about that atom. The sum of the volumes of these
single-atom balls is \(W/\alpha\). Their union gives \(S\ge0\) and, by
the first two inclusion–exclusion terms, the lower bound
\(1\) minus the sum of pair-overlap caps. For that sum, apply the same
lens estimate using \(R=\max(r_a,r_b)\). The complete level set is also
covered by one ball per atom of radius \((W/\tau)^{1/d}\), which gives
the fallback upper bound equal to the atom count.

Run:
~~~sh
python3 scripts/enclose_atomic_ball_level_ratio.py \
  --input examples/atomic-level-ratio-pair.json
python3 scripts/enclose_atomic_ball_level_ratio.py \
  --input examples/atomic-level-ratio-tangent.json
~~~

The program decides empty lenses by an exact power comparison. For other
pairs it obtains rational outward bounds for the squared radius and,
in odd dimensions, for the resulting square root. The upper bound also
uses the full-radius ball when that is sharper. Optional
`precision_bits` specifies dyadic outward precision and defaults to 32.
The two-dimensional unequal-mass example gives \(1\le S\le4/3\).
The equal-mass tangent example gives \(S=1\). Total time is cubic in
the atom count for the pair mass bounds, plus the rational distance and
power computations.

Use [orthogonal cube recognition](orthogonal-cube-support.md) when a
point set is supplied through cube labels. Use [pair lens geometry](pair-lens-container.md)
to check an individual containment hypothesis.
This enclosure applies to the explicit finite atom set at the stated
threshold. In regimes with many overlapping lenses the resulting upper
bound may be coarse.
