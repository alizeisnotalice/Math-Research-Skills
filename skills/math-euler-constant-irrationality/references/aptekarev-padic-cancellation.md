# Finite rational p-adic cancellation

For exact rational terms \(x,y\) and a prime \(p\), the useful finite test is
to first compare \(v_p(x)\) and \(v_p(y)\).  Unequal valuations determine
\(v_p(x+y)\) immediately.  If their finite valuations equal \(m\), strip
\(p^m\), reduce both units modulo \(p^d\), and inspect their sum.  A nonzero
residue has valuation strictly below \(d\), so it certifies the corresponding
amount of cancellation.  A zero residue says only that all requested digits
cancel; the correct bounded output is unresolved at that precision.

`scripts/diagnose_padic_cancellation.py` implements this calculation using
only `fractions.Fraction` and integer modular inverses.  Its `aptekarev` mode
forms, at a requested finite index, the exact identity

\[
  3H_n+\frac{G_n}{F_n}=\frac{P_n}{Q_n},\qquad
  F_n=Q_n/n!,\quad G_n=(P_n-3H_nQ_n)/n!.
\]

The accompanying raw-common-denominator gcd audit is deliberately separate
from the finite-digit outcome.  It validates arithmetic reduction but does not
turn a precision-exhausted residue computation into an infinite p-adic
argument.  The tool is a finite diagnostic, not an irrationality criterion.

The Aptekarev integer pairs are obtained from the recurrence and direct finite
sum already documented in `aptekarev-reduced-prime-valuations.md`; no private
digit theorem is used.
