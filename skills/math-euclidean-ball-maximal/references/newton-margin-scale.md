# Choose the dilation of a Newton margin profile

The Newton volume checker accepts a finite atomic partition with support
radii \(A_i\), masses \(w_i\), and positive physical margins. To optimize a
prescribed relative profile \(s_i>0\), use margins \(h_i=t s_i\). Put
\(\tau=\alpha\omega_d\), \(W=\sum_i w_i\),
\(p=d/(d-2)\), and \(C=\tau^{-1}\sum_i w_i/s_i^2\). The bound to minimize is
\[
 \frac{\tau}{W}\left[\sum_i(A_i+t s_i)^d+(C/t^2)^p\right],\qquad t>0.
\]
The inner term grows with \(t\) and the exterior term decreases. The sum
is strictly convex, with derivative tending to opposite infinities at the
two ends. A sign comparison for its derivative uses only rational powers.
Writing \(D_+(t)=d\sum_i s_i(A_i+t s_i)^{d-1}\) and \(p=a/b\) in lowest
terms, compare
\[
 (tD_+(t)/(2p))^b \quad\text{and}\quad (C/t^2)^a.
\]
The derivative has the sign of their difference. Exact bisection brackets
the minimizing scale. An outward root bounds the selected value when the
exterior power is nonintegral. A lower bound for the minimum uses the
inner term at the left endpoint and the exterior term at the right
endpoint. The reported lower and upper bounds concern this fixed profile.

~~~sh
python3 scripts/optimize_newton_margin_scale.py \
  --input examples/newton-margin-scale-two-points.json
~~~

The input follows [the Newton volume checker](atomic-newton-volume-budget.md),
with the claimed budget optional. Add an output path to save the scaled
input. The script replays it through the independent exact volume checker
before reporting success. The two-point example has the objective
\(t^3+4t^{-6}\), with minimum 3 at \(t^3=2\). At the original scale its
value is 5. A small bracket proves accuracy for the displayed scale search,
with the blocks, support radii, and relative margins held fixed.
