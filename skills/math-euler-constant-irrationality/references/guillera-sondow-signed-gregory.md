# Signed polynomial Gregory enclosure

Use this tool for a signed rational polynomial in the Guillera–Sondow integral. For the original identity and its scope, see the [source notes](guillera-sondow-positive-kernel.md).

\[
 I(P)=\int_0^1P(t)w(t)\,dt
 =P(1)\gamma+\sum_{k\geq0}c_k(\log(k+1)-H_k),
 \qquad w(t)=\sum_{j\geq0}|G_{j+1}|(1-t)^j,
\]

For \(P(t)=\sum c_kt^k\), the checker accepts signed rational coefficients in the power basis or the Bernstein basis.
Both bases have nonnegative basis functions on \([0,1]\), so the tool splits
the supplied coefficients coefficientwise as \(P=P_+-P_-\).

For \(N\) displayed Gregory coefficients, write

\[
 A_N=1-\sum_{j=0}^{N-1}|G_{j+1}|,
 \qquad M_N(Q)=\int_0^1Q(t)(1-t)^Ndt.
\]

The exact finite partial sum \(S_N\) then has the directed enclosure

\[
 S_N-A_NM_N(P_-) < I(P) < S_N+A_NM_N(P_+)
\]

whenever \(P\ne0\).  The strictness follows because every nonzero
nonnegative polynomial in either basis is positive on a set of positive
measure and the Gregory tail contains orders strictly larger than \(N\).
The zero polynomial has the exact integral zero.

It expands the polynomial exactly only for the linear-form identity.  Each
remaining logarithm is represented by its prime-exponent vector.  If those
vectors vanish and \(C=P(1)\ne0\), it converts the interval into one for

\[
 q\gamma-p,
 \qquad \gamma-p/q=I(P)/C,
\]

sorting the two endpoints after multiplication by \(q/C\).  Thus a negative
\(C\) cannot silently reverse the conclusion.  The output only labels this
integer form nonzero when its strict interval resolves its sign.  The case
\(C=0\) is separately reported as an integral with no gamma coefficient.

From the skill directory, run the sign-changing example.

```sh
python3 -B scripts/guillera_sondow_signed_gregory.py --input examples/guillera-sondow-signed-gregory-sign-changing.json
```

For \(P(t)=-1+6t-3t^3\), the logarithms cancel and \(I(P)=2\gamma-1/2\). The strict interval certifies \(4\gamma-1>0\).
The example with \(P(t)=-1+2t-t^3\) certifies the exact rational integral \(-1/6\) with \(P(1)=0\).
Applying the method to irrationality still requires an infinite family with a proved nonzero integer-form decay bound.
