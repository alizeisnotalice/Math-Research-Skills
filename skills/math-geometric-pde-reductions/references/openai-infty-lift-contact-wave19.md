# Affine lift of an infinity-Laplacian contact jet

The local manuscript *Uniform Interior \(C^{1,\alpha}\) Estimates for
Infinity-Harmonic Functions* has SHA-256
`8c01e0c934ce3ef1149a40ad953d7b64702ab4297a64f150de2de905842c87d4`.
Physical p. 5, Lemma 2.1, lifts an infinity-harmonic \(u(y)\)
to \(U(y,b)=u(y)+b\). The source uses viscosity testing.

Let \(\phi\) be an upper or lower test at a supplied touching point
with vertical derivative \(1\) and horizontal gradient \(p\).
For \(p\ne0\), choose an affine slice \(b=\ell(y)\) through the point
with \(p\cdot D\ell=1\). The pullback
\(\psi=\phi(y,\ell(y))-\ell(y)\) has horizontal gradient \(p\).
For \(H=D^2\phi\), the exact pullback gives
\[
 p^\top D^2\psi\,p=(p,1)^\top H(p,1).
\]
If \(p=0\), the right side is \(H_{bb}\), so the sign is obtained
from the vertical line. The upper test requires a nonnegative value
and the lower test a nonpositive one for the unnormalized infinity Laplacian.

```sh
python3 scripts/check_infty_laplace_lift.py examples/infty-lift-contact.json
python3 scripts/check_infty_laplace_lift.py examples/infty-lift-vertical-rejected.json
```

The positive fixture gives directional second derivatives \(8\) in both
coordinates. The vertical upper case with \(H_{bb}=-1\) exits 1. The
checker uses the caller's already specified rational jet and contact choice.
Verifying contact with a function, viscosity inequalities over all tests,
and the later quantitative flatness theorem requires their own arguments.

[固定原稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf)
