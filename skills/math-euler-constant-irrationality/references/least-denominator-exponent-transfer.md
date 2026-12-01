# Least denominator exponents for shrinking intervals

Use the least reduced denominator to distinguish a strict rational
enclosure at one precision from a theorem about an unbounded sequence of
precisions. The denominator calculation itself uses the
[exact Farey certificate](minimum-denominator-interval.md).

## Symmetric intervals about a fixed number

Let \(N(t)\) be the least reduced denominator among rationals at distance
at most \(e^{-t}\) from \(\alpha\). For rational \(\alpha=a/b\) in lowest
terms, \(N(t)=b\) for all sufficiently large \(t\). There are finitely many
rationals with denominator at most \(b\) in a bounded interval, so after
shrinking the interval only \(a/b\) remains among them.

For irrational \(\alpha\), let \(\mu\) be its irrationality exponent.
Then
\[
\liminf_{t\to\infty}\frac{\log N(t)}t=\frac1\mu,\qquad
\limsup_{t\to\infty}\frac{\log N(t)}t=1-\frac1\mu ,
\]
with \(1/\infty=0\). These are natural logarithms.

- For finite \(\mu\) and any \(v>\mu\), all sufficiently large denominators
  satisfy \(|\alpha-p/q|\ge q^{-v}\), so \(N(t)\ge e^{t/v}\) eventually.
  Conversely, take fractions for which
  \(w=-\log|\alpha-p/q|/\log q\) tends to \(\mu\) and set \(t=w\log q\).
  The same step gives a zero lower limit when those exponents diverge.
- Dirichlet gives a reduced \(q\le X\) with error at most \(1/(qX)\).
  For finite \(\mu\) these denominators diverge, so the preceding error
  lower bound gives \(q\ge X^{1/(v-1)}\). Taking
  \(X=\lceil e^{(1-1/v)t}\rceil\) proves the upper bound on the limsup.
  For infinite \(\mu\), take a rational by rounding
  \(\alpha\lceil e^t\rceil\).
- For a good reduced approximation \(p/q\) with error \(e>0\), set
  \(t=-\log(e/2)\). Any admissible \(a/b\) is distinct from \(p/q\).
  The exact rational spacing bound gives
  \(1/(bq)\le|a/b-p/q|\le3e/2\), so \(N(t)\ge2/(3eq)\).
  Taking the same good sequence gives the reverse limsup bound.

## Comparable asymmetric intervals

Let \(J_m\) be intervals with least denominators \(Q_m\). Suppose that
for fixed \(0<c<C\) they contain
\([\alpha-c D_m,\alpha+c D_m]\) and are contained in
\([\alpha-C D_m,\alpha+C D_m]\). Put \(t_m=-\log D_m\).
If \(t_m\to\infty\), is eventually strictly increasing and
\(t_{m+1}/t_m\to1\), then both exponents carry over to
\(\log Q_m/t_m\). To see this, bracket \(Q_m\) between
\(N(t_m-\log C)\) and \(N(t_m-\log c)\). Each shifted grid preserves
both extrema for the nondecreasing \(N(t)\), by bounding it between
adjacent grid values and using the ratio condition.

For the consecutive Bessel intervals of R94, the radius has
\(-\log D_m=8m+(5/2)\log m+O(1)\) and the midpoint is within
\(O(D_m/m)\) of \(\gamma\), under the asymptotic hypotheses in that
construction. The exponent pair with denominator \(8m\) is therefore
\((0,0)\) in the rational case or
\((1/\mu,1-1/\mu)\) in the irrational case. In particular,
a limsup of \((\log Q_m)/m\) strictly between 0 and 4 would
contradict the stated construction. A finite plateau or a finite jump
does not justify either branch.

## Check a common minimum when the centre is enclosed

If \(\alpha\in[l,u]\) and the radius is \(s>0\), every possible centred
interval contains \([u-s,l+s]\) and is contained in \([l-s,u+s]\).
Use exact arithmetic and obtain a minimum in the outer interval.
If the returned rational lies in the inner interval, the same
denominator is certified for every centre in the enclosure.
Otherwise refine the centre enclosure or report the two different bounds.

The source R95 replay under CPython 3.13.18 matched the stored output
byte for byte. It covers twelve rational controls, six quadratic controls,
five growing partial-quotient transitions and ten Bessel cases. In the
quadratic control at radius \(2^{-768}\), the minimum denominator has
384 bits. For the last prescribed-exponent control the denominator
jumps from 257 to 771 bits. These are finite certificates for the
specified control inputs.

Source pins for R95. The proof SHA-256 is
bff26afa1d3c0e269513e4e2dec2d5972b050357df3bb8b7a47ccc5c73b262d3.
The replay SHA-256 is
0dad11df6ccd735ebeec1a3ef33fb448e167805011a4decffbf3da16b19a0875.
