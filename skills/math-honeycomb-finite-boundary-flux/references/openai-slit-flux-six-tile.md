# Six-tile slit-flux audit

This card adopts one finite substep from *Cap-selected amplitudes and triangle
chords for honeycomb walks*, SHA-256
`7fd6eb0adc06ad82c6a5dba6286d3c49096692b9d967ac3d117e753fdc09db8f`,
physical PDF pp. 87--89, Lemma 13.1.

For a finite triangular domain and an interior honeycomb edge cut at the
mid-edge (e), the paper defines the signed real chord mass


\[
T_e=\sum_{\gamma\ni e} \rho^{m(\gamma)}\cos(3W(\gamma)/8),
\qquad \rho=(2\cos(\pi/8))^{-1},
\]

where both endpoint orders are included.  Its finite slit exploration gives


\[
T_e=2Z_e+\sqrt2 L_e.
\]

Here (Z_e) is the fugacity-two partition function of disjoint simple
polygons avoiding and enclosing the slit, and (L_e) has one marked polygon
through the slit with fugacity one.  The cycle-reversal cases and their phases
are part of the source proof; this card does **not** reprove that cancellation
for arbitrary domains.

`scripts/check_honeycomb_slit_hexagon.py` provides an exact, deliberately
small audit: on a convex disk of six triangular tiles (whose dual graph is one
six-cycle), the only dual polygon crosses the marked edge.  Thus
(Z_e=1), (L_e=\rho^6), and direct path enumeration in
\(\mathbb Q[z]/(z^8+1)\), (z=e^{i\pi/8}), yields


\[
T_e=-\tfrac32+\tfrac52\sqrt2=2+\sqrt2\rho^6.
\]

This is a finite fixture certificate only.  It does not establish a
polygon-nest estimate, a strip/cylinder limit, criticality, a chord exponent,
or the asymptotic claims of the source.

Independent check: Duminil-Copin and Smirnov, *The connective constant of the
honeycomb lattice equals* \(\sqrt{2+\sqrt2}\), Annals of Mathematics 175
(2012), 1653--1665, DOI
[10.4007/annals.2012.175.3.14](https://doi.org/10.4007/annals.2012.175.3.14),
independently records the critical honeycomb parafermionic observable used for
finite boundary identities.  It supports the underlying local-observable
normalization only; it does not supply the marked-slit polygon identity.

Source manuscript:
[official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cap-selected-amplitudes-and-triangle-chords-for-honeycomb-walks-September-26-2026/main.pdf).
