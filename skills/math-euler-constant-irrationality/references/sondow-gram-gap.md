# Uniform gap for squared Sondow kernels

Use this check for a nonzero family of polynomials (P_j) with
(P_j(1)=0), where the numerator of the Sondow double integral is
(sum_j P_j(x)P_j(y)). With (u_i) the vector of coefficients at
degree (i), put (G_{ij}=langle u_i,u_jangle) and
[
 B=sum_i G_{ii},qquad A=sum_i H_iG_{ii},qquad
 L=-2sum_{i<j}rac{G_{ij}}{j-i}lograc{j!}{i!}.
]
The integral is (I=Bgamma-A+L). On the real half-line its integrand
is ((lfloor tfloor+1)lVertsum_i u_i/(t+i+1)Vert^2).
The coefficient sum gives integrability, and the pole residues certify
strict positivity for every nonzero input.

If (L/Bleq1/256), then (I/B>1/2430). The proof uses
(gamma+1/256<7/12) and positivity to deduce
(B<(12/5)lVert u_0Vert^2). On (0leq tleq 1/8), the (i=0)
term has norm at least (8lVert u_0Vert/9) and the remaining sum
has norm less than (4lVert u_0Vert/5) by weighted
Cauchy–Schwarz. Integrating the squared difference gives the claimed
constant. When the prime-log rows vanish, every such normalized
approximation has (gamma-A/B>1/2430) at any degree and coefficient size.

Provide ascending rational coefficient rows, each with sum zero.
The script checks the exact prime logarithms and uses outward rational
log intervals for the threshold. Increase `log_terms` if the interval
straddles the threshold. For bounded degree with multiple factors, test
the sum because the individual log rows can cancel only after summing.

```sh
python3 -B scripts/check_sondow_gram_gap.py examples/sondow-gram-gap-exact.json --require-gap
```

Here (B=16), (A=7), and the sum cancels all the log rows. The example
`sondow-gram-gap-above-threshold.json` gives (L/B=log 2), so the
gap flag exits one even though its squared-kernel integral is positive.
When using a rational kernel with only a half-line sign certificate,
use [signed-cell interpolation](sondow-cell-todd-corrections.md) or
the applicable sign and residue certificate.

The quantitative gap is a local-project extension of Sondow's integral
identity, fixed at Euler project Round 69, commit
`d89b398939524752b44432aa13c414e67320919e`.
[Sondow's original identity, §3](https://arxiv.org/pdf/math/0209070v2)

Source `proofs/sondow-gram-gap.md` has SHA-256 `7ac6bb325fc4e960249bfdda4eaf454197aae4643a4337a50338a5fd5da21c38`.

Source `computation/formal/sondow_gram_gap.py` has SHA-256 `ea785e40613e354125d58e1bcff93206c8fea243782290207bd4a1137f4acb6f`.
