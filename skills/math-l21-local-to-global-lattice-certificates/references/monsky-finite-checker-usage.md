# Exact finite Monsky 2-descent data checker

Run from the repository root:

```bash
python3 -B \
  skills/math-l21-local-to-global-lattice-certificates/scripts/check_congruent_monsky_certificate.py \
  skills/math-l21-local-to-global-lattice-certificates/examples/monsky-d21-source-positive.json
```

The input supplies a positive squarefree `D == 5 (mod 8)` and its complete, increasing list of distinct odd prime factors.  The checker verifies this factorization exactly before computing off-diagonal `A[p][q]=[q/p]`, then its diagonal from `A*1=0`, together with `y[p]=[-1/p]` and `z[p]=[2/p]`.

`claimed_pair`, when present, consists of bit vectors `a` and `b` in that prime order.  The output uses variables `(a,b)` and tests the two rows of (2.2) as `A*a + D_y*b = 0` and `D_z*a + (A+D_y)*b = 0` over `F_2`.  `expected_squareclass` compares with `d(a)`.  A supplied rational `point` is checked independently against `y^2=x^3-D^2*x`, nonzero `y`, and the exact condition `x/d(a)` is a positive rational square.

Exit status is `0` for a finite-data certificate, `1` for a well-formed rejected claim, and `2` for invalid input.  In particular, passing this check does not make a kernel vector a rational point and does not prove any global rank or existence assertion.
