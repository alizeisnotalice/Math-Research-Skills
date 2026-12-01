# V22 shared-product slot: exact finite valuation checker

## Source-specific statement

This note distils the shared-product extraction in
`quartic_v22.tex`, lines 490–578 (the frozen Wave 42 source copy).  Write
`v(c)=-mu` with positive odd `mu`.  The four source factors are

```
F0 = 1+c^5 N^4+c^2 B1^2-c^7 E1^4+c^4 DH^4,
F1 = 1+c^5 E4^4+c^2 A3^2-c^7 H^4+c^4 B2^4,
F2 = 1+c^5 E3^4+c^2 B4^2-c^11 (E2*)^4+c^4 A2^4,
F3 = 1+c A1^2+c^2 B3^2-c^3 A4^2+c^4 B0^4.
```

For every finite reciprocal-abscissa input `DH,A1,...,A4,B0,...,B4`, the
source assumes an even valuation.  With `mu` odd, the nonconstant terms in
each factor occupy distinct nonzero classes modulo 4; the fourth-power
reciprocal term is also separated from the constant term modulo 8.  Thus the
minimum term is unique and its valuation is the factor valuation.  The script
computes every displayed term exactly; `null` means a zero term and hence
valuation `+infinity`.

## Conditional gate and conclusion

The source separately supplies: the pole-obstruction inequalities
`v(D)>-mu/4`, `v(c-q)>-3mu/4`, the reciprocal parity premise, and the shifted
norm/trace gate for the two shared slots.  The checker requires the caller to
declare that gate rather than claiming to prove it.  It then checks the
source-side `v(F_i)<=0`, chooses the supplied slot with maximal
`v(W)=sum_i v(F_i)`, and verifies `v(W)>-mu/4`.

At such a slot all four factor valuations exceed `-mu/4`.  The exact strict
integer consequences calculated by the checker include

* `v(E2*) > 43 mu/16`, hence `v(E2*) >= floor(43 mu/16)+1` (at least 3);
* `v(E1),v(E3),v(E4),v(H) > 27 mu/16` or `19 mu/16` as their displayed
  exponents dictate (each at least 2);
* each reciprocal test has an explicitly reported positive even lower bound.

This is only a finite valuation certificate conditional on supplied data and
declared source premises.  It neither verifies that the data comes from an
elliptic-curve point nor proves the global V22 proposition or an irrationality
result.

## Synthetic regression cases

Run `scripts/test_shared_product_slot.py`.  It checks: a conditional pass
(including `null` for a zero term), rejected odd reciprocal valuation,
rejected undeclared norm/trace gate, and rejected equal term minima.  The last
case is deliberately a direct unit test because valid V22 parity data rules
out that equality structurally.
