# Exact spherical coordinate-cap intervals

For \(U\) uniform on \(S^{m-1}\), the first coordinate has density
\[
 c_m(1-u^2)^{(m-3)/2},\qquad c_m=\frac{\Gamma(m/2)}{\sqrt\pi\,\Gamma((m-1)/2)}.
\]

`scripts/spherical_cap_mass_interval.py` certifies rational lower and upper bounds for \(\Pr\{U_1>t\}\). It handles endpoint and symmetry cases exactly. For odd \(m=2\ell+1\), it integrates the polynomial density term by term. For even \(m\), it starts from
\[
 \Pr\{U_1>t\}=\frac{2\arctan\sqrt{(1-t)/(1+t)}}{\pi}
 \quad(m=2,\ 0<t<1),
\]
then applies integration by parts for successive even dimensions. Directed dyadic square-root bounds, the alternating arctangent series, and Machin's identity \(\pi=16\arctan(1/5)-4\arctan(1/239)\) keep every endpoint rational. `bits` controls the dyadic resolution and series truncation.

Use this only for normalized rotational-orbit masses or an independently justified spherical-coordinate law. It supplies neither a distributional reduction nor a weak-type assertion for a maximal operator. The density is the beta-integral marginal of normalized surface measure. [DLMF beta integral](https://dlmf.nist.gov/5.12.E1)

## Reproduction

```sh
python3 scripts/spherical_cap_mass_interval.py --input examples/spherical-cap-mass-interval-m4.json
python3 scripts/spherical_cap_mass_interval.py --self-test
```
