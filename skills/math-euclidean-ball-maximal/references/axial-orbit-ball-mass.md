# Axial rotational-orbit open-ball mass

Write the ambient point as \((y,\rho U)\in\mathbb R^k\oplus\mathbb R^m\),
where \(U\) is uniform on the unit sphere \(S^{m-1}\).  For an open ball
centred at \((x,r e_1)\) with squared radius \(R^2\), membership is exactly

\[
 |x-y|^2+r^2+\rho^2-2r\rho U_1<R^2.
\]

When \(r\rho>0\), this becomes \(U_1>t\), where
\[
 t=\frac{|x-y|^2+r^2+\rho^2-R^2}{2r\rho}.
\]
For \(m=1\), the orbit is the two points \(U_1=\pm1\), and strictness is
checked directly.  For every odd \(m\ge3\), write \(m=2h+3\).  The first
coordinate has a density proportional to \((1-s^2)^h\), so its cap fraction
is the exact rational polynomial quotient
\[
 \frac{\sum_{j=0}^{h}(-1)^j\binom hj(1-t^{2j+1})/(2j+1)}
 {\sum_{j=0}^{h}2(-1)^j\binom hj/(2j+1)}.
\]

`scripts/certify_axial_orbit_ball_mass.py` accepts finitely many rational
orbits and adds their certified mass lower bounds.  It treats \(r\rho=0\)
as a fixed-distance atom.  For an interior cap with even \(m\), it calls the
adjacent directed spherical-cap interval at 32 binary digits.  The resulting
strict lower and upper mass bounds remain rational.  Such a row is retained
as interval evidence, so its `exact` field is false even though its lower
bound is valid.

The certificate proves only the stated open-ball mass comparison.  Passing a
mass threshold does not establish a weak-type estimate for a maximal operator.

## Reproduction

```sh
python3 scripts/certify_axial_orbit_ball_mass.py \
  --input examples/axial-orbit-ball-mass-positive.json
python3 scripts/certify_axial_orbit_ball_mass.py \
  --input examples/axial-orbit-ball-mass-even-directed.json
python3 scripts/certify_axial_orbit_ball_mass.py --self-test
```
