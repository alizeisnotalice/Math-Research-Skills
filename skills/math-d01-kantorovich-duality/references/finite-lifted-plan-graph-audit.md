# Finite lifted-plan graph audit

Source. Beiglböck, Pammer, Riess and Schrott, *The Fundamental Theorem of
Weak Optimal Transport*, arXiv:2501.16316v1, physical pp. 14--15,
equations (2.16)--(2.18) and Theorem 2.15. The local PDF has SHA-256
`cf4106429915f4a29b6b5d433c53028694884c472785b9c70cb8c0c9cccb7553`.
The official record remains the [arXiv preprint](https://arxiv.org/abs/2501.16316).

For finite source and target supports, a lifted plan is an exact mixture of
atoms `(x,rho)`. The checker verifies its first marginal and the intensity
of its second marginal. It then forms

\[
  \pi(x,y)=\sum_{\rho} P(x,\rho)\rho(y).
\]

This is an ordinary coupling with the prescribed marginals. The lifted plan
equals `J(\pi)` precisely when every positive-mass source fibre is
concentrated on one target law, which then equals
`\pi_x=\pi(x,\cdot)/\mu(x)`. Distinct listed atoms with the same law are
merged before this graph test.

```sh
python3 -B scripts/check_finite_lifted_plan.py examples/lifted-plan-ordinary-positive.json
python3 -B scripts/check_finite_lifted_plan.py examples/lifted-plan-not-ordinary.json
python3 -B scripts/check_finite_lifted_plan.py --self-test
```

The first example reconstructs an ordinary coupling. The second has
`X={*}`, target law `(1/2,1/2)`, and a lift that chooses the two point
masses with equal probabilities. It has the correct intensity but is not
the graph lift of its barycentric ordinary coupling, so its asserted graph
claim fails.

The audit does not evaluate `C`, establish relaxed duality, construct an
optimizer, or infer a reconstruction beyond the displayed finite lift.
