# Bostan--Chamizo--Sundqvist: exact integral-identity certificate

## Source and version

- Alin Bostan, Fernando Chamizo, and Mikael P. Sundqvist, *On an Integral
  Identity*, arXiv:2002.10682v1 (25 February 2020), local archive SHA-256
  `89d557504cf688833e5c8795fedaca8a6f96a8869a92d0fca6c8b9180818c221`,
  physical PDF 6 pages. The archived source was hash-checked on 2026-12-01.
- The paper was published as *American Mathematical Monthly* **128** (2021),
  no. 8, 737--743, DOI
  [10.1080/00029890.2021.1944754](https://doi.org/10.1080/00029890.2021.1944754).
  The publication record was checked on 2026-12-01. The archived file is the
  one-version arXiv preprint, not asserted to be a byte-identical journal PDF.

## Adopted component

For real `a > b > 0` and `n` a nonnegative integer, identity (1) states

\[
 \int_0^1\frac{x^n(1-x)^n}{((x+a)(x+b))^{n+1}}\,dx
 =\int_0^1\frac{u^n(1-u)^n}{((a-b)u+(a+1)b)^{n+1}}\,du.
\]

Section 1 proves the statement (and a more general identity) under the wider
convergence assumptions `a,b>0` and `n>-1`, using
\(x=b(1-u)/(b+u)\).  Section 2 gives a generating-function proof for integer
`n`; its quadratics have the common discriminant

\[
 t^2-2(2ab+a+b)t+(a-b)^2
\]

and the same `B+2C=2ab+a+b-t`.

`scripts/verify_bostan_integral_identity.py` works wholly over rational
arithmetic. It checks cross-multiplied polynomial equalities in `Q[u]`, not
sampled values, for every requested finite `n` range, and emits the
generating-function coefficient recurrence. This makes the rational change of
variables reusable when a later project already has a concrete logarithmic
integral target.

## Boundary

This component is **not** a gamma-irrationality criterion. The paper neither
specializes (1) to Euler's constant nor supplies a denominator/integrality
ledger and a certified approximation remainder for gamma. A caller must derive
those layers separately before making any irrationality claim.

## Reproduction

```sh
python3 scripts/verify_bostan_integral_identity.py \
  --input examples/bostan_identity_positive.json
```

The positive fixture checks `a=3`, `b=1`, and all `0 <= n <= 6`; the second
fixture deliberately violates strict `a>b` and must reject.
