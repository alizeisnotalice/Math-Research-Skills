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

## Cancellation through several powers

Set `precision_digits=m` to work modulo \(p^m\). Write \(j=p^{v_j}u_j\)
with \(p\nmid u_j\), and \(T_j=\sum_{k=j}^d c_k\). Interchanging the two finite
sums gives
\[
 p^e B\equiv -\sum_{j=1}^d T_j p^{e-v_j}u_j^{-1}\pmod{p^m}.
\]
Only multiples of \(p^{\max(0,e-m+1)}\) contribute. The script accumulates the
tails modulo \(p^m\) and inverts the units in that ring.

For a nonzero residue \(r\), the exact valuation is \(v_p(r)-e\). A zero
residue proves \(v_p(B)\ge m-e\). Taking \(m=e\) for \(e\ge 1\) decides the
exponent of \(p\) in the reduced denominator, including local integrality
when the residue is zero. For \(e=0\), the denominator is already prime to
\(p\). The zero residue also occurs for \(B=0\), so in that case the certificate
reports a lower bound for the valuation. The original leading-residue
output remains available alongside the higher-precision certificate.

Run the [log-free example](../examples/harmonic-denominator-lifted-p3.json)
with `--input`. It uses \(b_{10}-b_{12}\), where \(b_n\) are the
[Guillera–Sondow kernel coordinates](guillera-sondow-log-kernel.md).
The leading remainder vanishes modulo 3 and \(9B\equiv 3\pmod 9\), so the
reduced denominator contains exactly one factor of 3. The
[integral-at-3 example](../examples/harmonic-denominator-integral-at-p3.json)
uses \(b_{10}+2b_{12}\) and certifies that the reduced denominator is prime
to 3. Both finite examples use only the modular path.
