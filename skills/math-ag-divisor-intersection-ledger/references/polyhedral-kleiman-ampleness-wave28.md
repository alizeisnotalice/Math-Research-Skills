# Finite polyhedral Kleiman-positivity certificate

Source digest: `146466e3aa616985072493a7d0beb88514c122fccee9be5b7287cd6c75d36415` (31 physical pages; rehashed from the local PDF in Wave 28). Physical p.26 of *Canonical ampleness of compact hyperbolic Kähler manifolds* derives
\[(1+\eta m)K_X\sim_{\mathbb Q}N+\eta H\]
with `N` nef and `H` ample, then invokes Kleiman: the sum is positive on every nonzero point of the closed cone of curves and hence ample.

`scripts/check_polyhedral_kleiman_ampleness.py` isolates the finite, reusable part. Given an exact pairing matrix, a **supplied complete closed polyhedral curve cone** through its nonzero extremal rays, and exact coordinates satisfying `K = N + eta H` for positive rational `eta`, it checks every ray has
\[N\cdot C\ge0,\qquad H\cdot C>0,\qquad K\cdot C>0.\]
All arithmetic is `Fraction` arithmetic; decimal floats are rejected.

This is deliberately a conditional finite certificate. Its mandatory attestations carry the non-finite geometry: completeness of the listed cone, correctness of the pairing, nefness and ampleness on that cone, identification of the source divisor, and applicability of Kleiman. It neither proves that a cone is polyhedral/complete nor derives projectivity, bigness, absence of rational curves, the cone theorem, klt hypotheses, or any source-specific hyperbolicity and potential argument. Thus it is not a general-purpose ampleness prover.

Run the supplied positive and rejection cases:

```bash
python3 scripts/check_polyhedral_kleiman_ampleness.py examples/polyhedral-kleiman-ampleness-positive.json
python3 scripts/check_polyhedral_kleiman_ampleness.py examples/polyhedral-kleiman-ampleness-rejected.json
```
