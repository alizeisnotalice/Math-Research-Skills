# Frozen-direction short Hilbert transforms on the plane

For a globally Lipschitz unit field $v$ on the plane and $0<\epsilon<R$, use
the straight line with direction fixed at the receiver $x$:
$H_{\epsilon,R}f(x)=\int_{\epsilon<|t|<R} f(x-tv(x))\,dt/t$.
Page 3, Theorem 1.1 and its dilation in OpenAI release 083 give absolute
constants $a_*,C_*>0$. If $L=\operatorname{Lip}(v)>0$, the norm of
$H_{\epsilon,a_*/L}$ is at most $C_*$ independently of the inner cutoff.
The source obtains the symmetric principal-value bound by a limit on
Schwartz functions and then extends to $L^2$. The source supremum is over
operator norms. The pointwise maximal truncation requires further analysis.

If $0<\epsilon<R<a_*/L$, subtract the operator with inner cutoff $R$
from the one with inner cutoff $\epsilon$, both at outer length $a_*/L$.
This gives $2C_*$ for each such pair. Preserve this factor in a derived
estimate. For $L=0$, use rotation, Fubini and the one-dimensional constant
direction theory. The numerical value of $a_*$ is left symbolic.

## Exact finite field certificate

Input defines $u(x)=\operatorname{clip}(a\cdot x+b,[l,h])$ with rational
data and $v(x)=(1-u(x)^2,2u(x))/(1+u(x)^2)$. This map has unit length.
For $a\ne0$ and $l<h$, the exact squared Lipschitz norm is
```text
4 (a_1² + a_2²) / (1 + dist(0,[l,h])²)².
```
Indeed the stereographic curve has speed $2/(1+u^2)$. The chain rule and
integration on the line give the upper bound. Along the direction $a$ the
scalar affine function traverses the entire unclamped interval, so directional
difference quotients approach the largest derivative. This also covers a
maximum at a clamp endpoint. The constant cases have Lipschitz norm zero.
The output checks $(R/a_*)^2L^2\le1$ in exact rational arithmetic.

Use `inner_to_a_star` and `outer_to_a_star` for the ratios of the two
radii to the source constant. Launch the boundary example from the skill
directory.

```sh
python3 -B scripts/certify_clamped_slope_radius.py --input examples/clamped-radius-boundary.json
```

The downloaded primary PDF is the September 25, 2026 version, 87 pages,
SHA-256 `38d5c48b4d83500390195f5c177d2b3d2b7eb80aa9a732ad30a49db51f46e8a4`.
The tool independently checks the finite field and scale calculations.
The analytic $L^2$ estimate is the cited source theorem.
[Fixed original PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf)
· [Current OpenAI catalog](https://github.com/openai/math/blob/main/CONTENTS.md)

OpenAI publishes a Lean scope and comparator for this result, including an explicit short radius. The exact rational field checker uses the PDF radius parameter. [Official Lean scope and comparator](https://github.com/openai/math/blob/main/lean/docs/083.md)
