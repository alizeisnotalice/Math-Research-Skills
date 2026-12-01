# Exact finite log-cancelled Euler--Maclaurin combinations

## Contract

For supplied positive integers \(n_i\), integer weights \(c_i\), and
independently chosen finite truncation orders, this component first computes
the prime factorizations exactly.  It accepts a logarithm cancellation only if

\[
  \sum_i c_i v_p(n_i)=0
\]

for every occurring prime \(p\).  Unique factorization then gives
\(\sum_i c_i\log n_i=0\) without numerical logarithms.

The companion finite Euler--Maclaurin module returns strict rational bounds
\(L_i<\gamma+\log n_i<U_i\).  Signed interval arithmetic gives strict bounds
for \(C\gamma\), where \(C=\sum_i c_i\); the component rejects \(C=0\).
After division by the signed integer \(C\), the default rational candidate is
the weighted sum of the exact selected-order truncations (not a sign-sorted
enclosure endpoint).  It reduces that rational to \(p/q\) and reports exact
strict intervals for \(p/q-\gamma\) and \(q\gamma-p\).  The two explicitly
named interval-endpoint candidates are retained for diagnostics.

## Boundary of the claim

The calculation uses only finitely many rational operations and an exact
prime-valuation check.  It does **not** establish an asymptotic rate, an
irrationality criterion, a nonvanishing result, or a statement about a
sequence of such combinations.  A rejected input means only that this exact
log-cancellation interface does not apply to that input.

## Source boundary

The enclosure API is the finite harmonic/digamma Euler--Maclaurin expansion
recorded by the companion component; its public normalization source is the
[NIST Digital Library of Mathematical Functions, §5.11](https://dlmf.nist.gov/5.11).
This wrapper adds no external theorem: its log identity is unique
factorization and its remaining operations are rational interval arithmetic.
