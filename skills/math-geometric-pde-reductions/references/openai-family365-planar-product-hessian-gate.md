# Family-365 planar product-Hessian strict-margin gate

This exact-arithmetic gate isolates the finite two-dimensional-factor instance of the strict geometric hypothesis used in the local product-continuation arguments of two Family-365 manuscripts. It is deliberately a premise checker, not a PDE solver.

## Input and certificate

In caller-supplied *adapted orthonormal frames* `(n1,t1,n2,t2)`, each factor has dimension two, `n_i` is the unit normal direction corresponding to `a_i`, and `t_i` is its unit tangent direction. Supply the symmetric product Hessian matrix `H` in that ordered frame. The verifier checks, exactly,

\[
 H((n_1,-n_2),(n_1,-n_2)) + H((0,s,0,t),(0,s,0,t)) > 0,
 \qquad (s,t)\in\{(1,1),(1,-1)\}.
\]

The other two sign choices give the same quadratic values. Therefore, in this special two-planar-factor setting, the two reported inequalities are equivalent to the universal tangential-vector condition (3.7). All comparisons use Python `Fraction`, so a positive reported `strict_margin` is an exact certificate for this finite reduction.

```sh
python3 scripts/check_planar_product_hessian_gate.py \
  examples/planar-product-hessian-gate-valid.json
```

The adapted-frame assertion is caller-supplied: this utility does not differentiate a metric, normalize a gradient, or prove that an entered matrix is a geometric Hessian.

## Fixed local-original sources

1. OpenAI, *Smooth anisotropic uniqueness in the Calderón problem from one boundary patch*, physical pp. 13--15, especially Proposition 3.3 and (3.7)--(3.9), SHA-256 `1ec46ed64206d12d8fdca42ae7454db52571c0ba1eb458aaf234a6ddea061d39`. The local original was re-hashed and these physical pages were extracted on 2026-11-30. [Official archived PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-Anisotropic-Uniqueness-in-the-Calderon-Problem-from-One-Boundary-Patch-September-24-2026/paper.pdf).
2. OpenAI, *Determination of a metric and a unitary connection from one boundary patch*, physical pp. 13--15, especially Proposition 3.2 and (3.7)--(3.9), SHA-256 `8e1bdd3a9067234842406dba45efc9e8efae5be0cd72a6c09f6dceee8793badb`. The local original was re-hashed and these physical pages were extracted on 2026-11-30. [Official archived PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Determination-of-a-metric-and-a-unitary-connection-from-one-boundary-patch-October-5-2026/paper.pdf).

## Boundary of the result

A `pass` verifies only the displayed pointwise strict inequality in this two-by-two tangent specialization. It does **not** construct the separating forms `P_i`, the constant `K`, strict weights, compact observation sets, a Carleman estimate, a product solution, or any extension. In particular, it establishes neither same-patch Calderón uniqueness nor recovery of a metric or unitary connection.
