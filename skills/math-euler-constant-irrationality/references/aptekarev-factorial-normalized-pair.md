# Factorial-normalized Aptekarev finite pair

For the Euler-constant integer pair `(P_n,Q_n)` in the public specialization,
the exact diagnostic defines

\[
 F_n=Q_n/n!,\qquad G_n=(P_n-3H_nQ_n)/n!.
\]

`scripts/aptekarev_factorial_normalized.py` independently evaluates the
explicit binomial/harmonic finite sum and the already shared third-order
recurrence.  For every emitted index (and every optional direct-check prefix)
it proves equality of the two raw pairs, exact integrality of `F_n,G_n`, and
agreement after normalization.
It builds one harmonic prefix and advances factorial/binomial weights by
exact integer products, so a single index such as 512 does not require an
array of duplicated \(n^2\) terms.

Optional `prime,power` input only reports residues of these two finite
integers modulo \(p^{\mathrm{power}}\).  It does not assert a p-adic formula,
limit, valuation pattern, or irrationality criterion.

```sh
python3 scripts/aptekarev_factorial_normalized.py \
  examples/aptekarev-factorial-normalized-positive.json
python3 scripts/aptekarev_factorial_normalized.py \
  examples/aptekarev-factorial-normalized-large.json
```

The source formulas and recurrence are the Euler-constant specialization in
Kh. Hessami Pilehrood and T. Hessami Pilehrood, *Rational approximations for
the quotient of gamma values*, arXiv:1010.0429v2, pp. 5 and 14; the local
archive record is SHA-256
`66e1b1a2fee570a7e4f7d40543f1f630fc2dba2e40e451a18de3a272202eb437`.
The bibliographic record is *Indagationes Mathematicae* **20** (2009),
583--601.  This component uses no unpublished project result.
