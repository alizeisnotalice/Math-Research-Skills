---
name: math-matrix-carleson-embedding
description: Certify finite rational matrix-valued Carleson tests and a direct block embedding inequality on a rooted atomic filtration.
---

# Finite Matrix Carleson Embedding Certificates

Use this skill for a **finite, rooted atomic filtration** with real rational
positive-semidefinite (PSD) matrix leaf weights and PSD matrices
\(\widetilde A_I\). It produces exact finite algebra certificates. It is not a
transfer principle for a continuous filtration and does not prove the analytic
matrix Carleson embedding theorem.

First read [the finite method and input schema](references/finite-matrix-carleson-embedding.md).
Then run the included checker with the target JSON:

```bash
python -B scripts/certify_finite_matrix_carleson_embedding.py --input INPUT.json
```

The checker accepts only a genuine finite rooted tree: one root, every other
node has one parent, and precisely the childless nodes carry leaf weights. It
uses exact rational arithmetic and symmetric Schur elimination for PSD tests. It
checks both the nodewise Loewner Carleson condition and the independently
assembled block quadratic inequality; report their outcomes separately.

There is no dimension cap. The exact checker eliminates only strictly positive
diagonal pivots; a negative residual diagonal or a nonzero off-diagonal in an
all-zero residual yields a concrete negative principal-minor witness. Do not
silently replace a failed exact check by a floating-point eigenvalue test.

For a singular-weight regression example, use
`examples/positive-singular-two-leaf.json`. The rejected root-bound example is
`examples/reject-root-carleson.json` and deliberately exits with status 1.
