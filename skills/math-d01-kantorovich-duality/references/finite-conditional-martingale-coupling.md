# Exact finite conditional martingale coupling

For finite scalar source and target laws indexed by a shared finite label
`z`, a supplied rational plan `pi_z(i,j)` is a conditional martingale coupling
when it has the stated conditional marginals, carries no mass between distinct
labels, and satisfies

\[
 \sum_j y_j\pi_z(i,j)=x_i\mu_z(i)
\]

at every source atom.  Conditional Jensen then gives
\(E[\phi(X)\mid Z=z]\le E[\phi(Y)\mid Z=z]\) for every convex function for
which these finite expectations are defined.  In one dimension, equality of
the stratum means together with stop-loss inequalities at the finite union of
support knots is also a complete diagnostic for conditional convex order; the
checker reports it but does not manufacture a coupling from it.

Run:

```sh
python3 scripts/finite_conditional_martingale_certificate.py \
  examples/finite-conditional-martingale-positive.json
```

The component is a finite specialization motivated by Leskelä and Vihola,
*Conditional Convex Orders and Measurable Martingale Couplings*,
arXiv:1404.0999v3 (2015), Theorems 1.3--1.4 and proof pp. 8--13.  Their result
works with probability kernels on an arbitrary measurable parameter space,
finite first moments, the Wasserstein Borel structure, and a measurable-selection
argument.  This finite checker does not certify those hypotheses, measurable
selection, regular conditional distributions, multidimensional convex order, or
increasing-convex/submartingale order.
