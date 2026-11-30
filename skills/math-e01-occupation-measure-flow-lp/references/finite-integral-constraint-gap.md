# Finite integral-constraint gap witness

Korda and Ríos-Zertuche, *The gap between a variational problem and its
occupation measure relaxation*, ESAIM: Control, Optimisation and Calculus of
Variations **32** (2026), Article 35, [DOI 10.1051/cocv/2026018](https://doi.org/10.1051/cocv/2026018).
The local arXiv:2205.14132v4 source has SHA-256
`1377aa658f9785aa0a5e64970e7e842e8134804ca3d2fde2492864e30605d3c8`.
Physical pp. 49--51 give two counterexamples.

For a connected domain, if a univariate polynomial constraint has precisely
the listed distinct rational roots, every continuous admissible curve is one
of those constant curves. The checker evaluates the objective and extra
integral polynomial at every root. It then checks a finite probability
mixture of their induced occupation measures. A feasible mixture with
objective below the least feasible constant-curve objective proves a positive
relaxation gap in that finite model.

~~~sh
python3 -B scripts/check_integral_constraint_gap.py examples/integral-constraint-gap-inequality.json
python3 -B scripts/check_integral_constraint_gap.py examples/integral-constraint-gap-equality.json
python3 -B scripts/check_integral_constraint_gap.py examples/integral-constraint-gap-rejected.json
~~~

The first source witness has roots 0 and 1, objective $L(y)=y$, and
$H(y)=1-10y\leq0$. The mixture $9\mu_0/10+\mu_1/10$ has constraint value
zero and objective $1/10$, while the only classical feasible constant curve
has objective 1. The equality witness on physical pp. 50--51 has roots
0, 1, 2 and gives a feasible half-half mixture at objective $1/2$, below the
classical value 2.

This certifies the displayed finite atomic witness. It does not certify
superposition, recovery, or a no-gap result for arbitrary occupation-measure
models.
