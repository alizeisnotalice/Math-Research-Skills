# Diluted-spin-glass finite factor-tree interface

The paper defines a one-spin message `q_x`, a factor normalizer
`C_theta(x_1,...,x_p)`, and the one-leg factor contribution
`U_theta(x_1,...,x_{p-1};epsilon)` in equations (2.5)--(2.6), then uses
these local objects in the site and edge parts of its hierarchical cavity
functional (2.8)--(2.12).  The repository helper
`scripts/tree_factor_graph_cavity_certificate.py` is a deliberately smaller,
exact finite diagnostic: for supplied positive rational unary/factor weights
on a connected acyclic binary factor graph, it normalizes variable-to-factor
and factor-to-variable messages and compares the local product

`product_i Z_i * product_a Z_a / product_(i,a) Z_ia`

with an independent exhaustive sum over all spin assignments.  It is useful
for checking the finite local algebra represented by the source's `C_theta`
and `U_theta` terms.

Run it from the skill root, for example:

`python3 scripts/tree_factor_graph_cavity_certificate.py examples/spin-glass-factor-tree-positive.json`

It is not a claim that the source proves this implementation as a theorem,
nor does it establish a Poisson/diluted random-graph limit, the hierarchical
power-mean recursion, multioverlap concentration, an optimized trial law, or
the Mézard--Parisi variational formula.  Cyclic factor graphs are rejected
instead of being treated by a loopy-BP heuristic.

Source: *The Mézard--Parisi formula for diluted spin glasses*, SHA-256
`f415bacf0f91bf5aa188cb80f95e00fac1142996fe70d3d8c5c1372b3262a8e5`,
physical PDF p. 3, equations (2.5)--(2.12), and p. 4, Theorem 2.1.  The
theorem's model is a Poisson even-arity Ising model under its stated
factorization/positivity and first-moment hypotheses; its conclusion is an
asymptotic pressure formula and must retain all those assumptions.
