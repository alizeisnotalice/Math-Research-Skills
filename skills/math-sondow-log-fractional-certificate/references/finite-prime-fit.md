# Finite exact Sondow prime fits

`scripts/sondow_finite_prime_fit.py` takes the exact positive coefficient
table from `sondow_prime_moments.py` and solves one prescribed weighted
least-squares problem. The `n` input fits individual integers in one window.
The alternative `indices` input uses one row per listed index, whose feature
is the exact Sondow-weighted valuation mean. `index_weights` supplies the
strictly positive rational outer weights and defaults to one. For a finite
prime list \(P\), a target vector \(y\) and positive row weights \(w_r\), it
minimizes
\[
 \frac{\sum_r w_r\left(y_r-\sum_{p\in P}c_p x_{r,p}\right)^2}{\sum_r w_r}.
\]
Choose either the raw valuation features or the features centered at
\(1/(p-1)\). The row \(r\) is an integer in the support of a single
Sondow window or an index with its own Sondow-weighted valuation means.
The result includes the unnormalized weighted residual sum as well.

All quantities are rational. The program outputs the Gram matrix solution
implicitly through its coefficients, verifies every normal equation, and
checks the exact Pythagorean identity
\[
 \|y\|_w^2-\langle X^TWy,c\rangle=\|y-Xc\|_w^2.
\]
For this finite design, a nonsingular Gram matrix gives a unique coefficient
vector and the minimum. A singular Gram matrix reports exit code 2. Retain
an independent basis of columns when the original list is dependent.

```sh
python3 scripts/sondow_finite_prime_fit.py examples/finite-prime-fit-positive.json
python3 scripts/sondow_finite_prime_fit.py examples/finite-prime-fit-multi-index.json
python3 scripts/sondow_finite_prime_fit.py examples/finite-prime-fit-singular.json
```

The Sondow integer weights come from the finite coefficient formula in Sondow,
*Criteria for Irrationality of Euler's Constant*, Theorem 1, arXiv:math/0209070v2,
physical p. 6. The script does not establish a lower bound uniform in \(n\),
does not admit unbounded prime support, and has no irrationality implication.
