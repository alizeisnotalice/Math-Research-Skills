# Pólya simplex coefficient certificate

For a homogeneous rational form \(f\) of degree \(d\) in \(n\) variables, the
checker accepts a proposed nonnegative integer \(N\), expands

\[
 (x_1+\cdots+x_n)^N f(x)
\]

with exact rational arithmetic, and checks the requested sign for every
multi-index of total degree \(d+N\).  This deliberately includes coefficients
that cancel to zero and hence are absent from a sparse expansion.  A
`strict_positive` result is a finite certificate on the nonnegative orthant;
the optional `nonnegative` mode is useful only when a weak sign is the stated
goal.  There is no sparse-support shortcut or default coefficient-count cap:
the workload is exactly \(\binom{d+N+n-1}{n-1}\) coefficient comparisons, so
large requests should be chosen with that finite workload in mind.

The optional `lower_bound_certificate` is independent of the main multiplier.
For a supplied rational \(\lambda>0\) and exponent \(K\), it checks that every
coefficient of

\[
 (x_1+\cdots+x_n)^K\bigl(f-\lambda(x_1+\cdots+x_n)^d\bigr)
\]

is nonnegative.  On the standard simplex this proves \(f\geq\lambda\): the
certificate does **not** use a floating-point minimizer.  If
`powers_reznick_bound` is `true`, the checker only proceeds after this lower
certificate passes, computes
\(L=\max_{|\alpha|=d}|a_\alpha|/\binom d\alpha\) (with absent coefficients
equal to zero), and returns the least nonnegative integer strictly above
\(d(d-1)L/(2\lambda)-d\).  This is the paper's stated homogeneous-simplex
sufficient bound, not a necessary multiplier or an optimization result.

## CLI receipts

```sh
python3 scripts/certify_polya_simplex.py examples/polya-simplex-positive-negative-coefficient.json
```

This accepts \(f=x^2-xy+y^2\), whose original `[-1]` cross coefficient is
negative.  It checks that \((x+y)^3f\) has six strictly positive coefficients;
the separate exact array check at \(K=5\) certifies \(f\geq1/8\) on the
one-simplex.  The JSON receipt exposes coefficient records as arrays of
`exponents` and exact rational `coefficient` strings, including zero and
negative failure arrays if any.

```sh
python3 scripts/certify_polya_simplex.py examples/polya-simplex-rejected-nonhomogeneous.json
python3 scripts/certify_polya_simplex.py examples/polya-simplex-rejected-implicit-zero.json
python3 scripts/certify_polya_simplex.py examples/polya-simplex-rejected-invalid-lower-bound.json
```

The first command exits 2 because the form is not homogeneous.  The latter two
exit 1 and print exact `failing_coefficients` arrays: the second has implicit
zero coefficients after multiplying by \(x+y\), so it cannot certify strict
positivity; the third has a negative \(\lambda=1/4\) lower-bound coefficient.
More strongly, no nonzero multiplier can
make the coefficients of \((x+y)^K(f-\tfrac14(x+y)^2)\) all nonnegative: that
nonzero polynomial vanishes at \((1,1)\), whereas a nonzero polynomial with
nonnegative coefficients is positive there.  A success only verifies the supplied finite identity.  It
does not prove positivity for an arbitrary polynomial, search for a multiplier,
or extend the published theorem beyond a homogeneous form on the simplex.

```sh
python3 scripts/certify_polya_simplex.py examples/polya-simplex-powers-reznick-bound.json
```

For the same form, the independently passing \(\lambda=1/8,K=5\) certificate
gates the source-bound calculation.  The exact receipt has \(L=1\), strict
threshold \(N>6\), and least integer `7`; it separately verifies the supplied
`N=7` coefficient array.

## Source and checked scope

Powers and Reznick, *A New Bound for Pólya's Theorem with Applications to
Polynomials Positive on Polyhedra*, **Journal of Pure and Applied Algebra**
164 (2001), 221--229, DOI
[10.1016/S0022-4049(00)00155-9](https://doi.org/10.1016/S0022-4049(00)00155-9).
The held published PDF is 8 pages and has SHA-256
`3a5ed8e0c3fa268b2b668c8a06bf6a0dd54291c8540234449d3b53c4c76e7f85`.
The paper is cited here only for the homogeneous-simplex Pólya context and its
published version/identity; this implementation independently verifies only
the finite coefficient arrays specified in its JSON input.
