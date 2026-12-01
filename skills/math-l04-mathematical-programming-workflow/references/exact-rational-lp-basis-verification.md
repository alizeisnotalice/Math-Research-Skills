# Exact rational LP basis verification

## Scope and interface

`scripts/verify_rational_lp_basis_certificate.py` verifies a **supplied**
certificate for the standard-form rational LP

\[
\min\{c^T x: Ax=b,\ x\geq0\},
\qquad
\max\{b^T y:A^T y\leq c\}.
\]

All entries must be exact integers or canonical fraction strings.  It checks
primal feasibility, nonnegative reduced costs, equality of the two exact
objectives, and (when `basis` is supplied) that the listed zero-based basis is
nonsingular, produces the claimed basic primal vector with all nonbasic
coordinates zero, and produces the claimed dual multiplier.  It does not find
a basis, solve an LP, handle inequalities without an explicit standard-form
conversion, or certify infeasibility or unboundedness.

```sh
python3 scripts/verify_rational_lp_basis_certificate.py --self-test
python3 scripts/verify_rational_lp_basis_certificate.py examples/rational-lp-basis-positive.json --require-valid
python3 scripts/verify_rational_lp_basis_certificate.py examples/rational-lp-basis-invalid-dual.json
```

The acceptance proof is direct weak duality: for primal-feasible `x` and
dual-feasible `y`, `c^T x - b^T y = (c-A^T y)^T x >= 0`; a zero checked gap
therefore proves optimality for the encoded finite LP.  This independent
identity, not a floating-point residual or solver status, is the certificate
argument implemented by the script.

## Source recheck

Applegate, Cook, Dash, and Espinoza, *Exact solutions to linear programming
problems*, **Operations Research Letters** 35(6) (2007), 693--699,
[DOI 10.1016/j.orl.2006.12.010](https://doi.org/10.1016/j.orl.2006.12.010), is
the published version.  The publisher record identifies the four authors,
volume/pages, and a simplex-based method that returns exact rational solutions
by combining floating-point speed with rational arithmetic.

The local six-page author manuscript has SHA-256
`8a00346086b977c8ff211b9c3c406147078fb8e464471fa23b4be5eb97836ad9` and is
version-linked to that published article by title, authors, DOI, journal,
volume, and pages.  Its Algorithm 1 / physical pp. 1--3 was rechecked for the
narrow dependency used here: a floating-point simplex basis is only accepted
after exact rational post-verification, otherwise precision is raised and the
basis is retried.  The manuscript's performance experiments do not give a
worst-case termination, complexity, or certificate-size claim, and none is
made by this checker.  Its basis implementation also has broader outcome
tests than this deliberately small standard-form optimality verifier.
