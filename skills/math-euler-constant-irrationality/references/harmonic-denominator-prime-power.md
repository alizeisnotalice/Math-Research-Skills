# Prime-power detector for finite harmonic shifts

For an integer polynomial \(P(t)=\sum_{k=0}^{d}c_k t^k\), write
\[
B=-\sum_{k=0}^{d}c_kH_k,\qquad H_0=0.
\]
Fix a prime \(p\), and let \(e\) satisfy \(p^e\leq d<p^{e+1}\).  In the
denominator of \(H_k\), the terms with exact maximal \(p\)-power denominator
are precisely \(1/(jp^e)\), where \(1\leq j\leq d/p^e\).  Multiplying by
\(p^e\) and reducing modulo \(p\) therefore gives the exact finite identity
\[
p^eB\equiv-
\sum_{1\leq j\leq d/p^e}j^{-1}\sum_{k\geq jp^e}c_k\pmod p.
\]
Here every \(j\) is nonzero modulo \(p\), so the inverse is defined.

Use `scripts/certify_harmonic_denominator_prime_power.py` when the arithmetic
denominator of this finite harmonic shift matters.  A nonzero residue proves
\(v_p(B)=-e\).  A zero residue proves only cancellation of the leading
\(p^{-e}\) layer; it must never be advertised as a full valuation result.
The default is a modular-only \(O(d)\) tail scan: it does not construct a
harmonic `Fraction`.  Set `include_exact_diagnostic: true` to compute the
fully reduced value of \(B\) by an \(O(d)\) recurrence and label its valuation
as a separate finite-arithmetic diagnostic.

Set `require_original_log_cancellation` only when the input polynomial is also
intended for the Guillera--Sondow original kernel.  That optional check uses both
the finite log map and `original_linear_form`, so it deliberately performs exact
rational work even when `include_exact_diagnostic` is false.  It does not supply
positivity, an approximation estimate, or an irrationality proof.
