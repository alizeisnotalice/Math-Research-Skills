# Demailly-signed Brent--McMillan B3 enclosure

Use this route when a finite, directed enclosure of \(\gamma\) is needed and
the integer scale is large enough for the explicitly checked sign gate.  It
does **not** prove irrationality: finite digit certificates and finite
denominator exclusions need a separate arithmetic argument for an infinite
index family.

For integer \(n\), Demailly writes
\[
 I_0(n)=\sum_{j\geq0}\frac{n^{2j}}{(j!)^2},\qquad
 S_0(n)=\sum_{j\geq1}H_j\frac{n^{2j}}{(j!)^2},
\]
and retains the minimal asymptotic-product term:
\[
 P_n=\frac1{4n}\sum_{k=0}^{2n}
 \frac{((2k)!)^3}{(k!)^4(16n)^{2k}}.
\]
Equations (0.18)--(0.20) give
\[
 \Delta(n):=I_0(n)K_0(n)-P_n
 =-e^{-4n}\left(\frac5{24\sqrt{2\pi}\,n^{3/2}}+\epsilon(n)\right),
 \qquad |\epsilon(n)|<\frac{0.863}{n^2}.
\]
Thus, once the bracket is certified positive,
\[
 \frac{S_0(n)}{I_0(n)}-\frac{P_n}{I_0(n)^2}-\log n-\gamma
 =\frac{\Delta(n)}{I_0(n)^2}<0.
\]

The script keeps \(I_N,S_N\) through \(N=5n-1\).  Their positive tails are
bounded with the next-term ratio \(r=n^2/(N+2)^2\), giving the usable slack
\[
 0\leq Q_\infty-Q_N
 \leq \frac{S_0-S_N}{I_N}
 +P_n\left(\frac1{I_N^2}-\frac1{(I_N+(I_0-I_N))^2}\right).
\]
It then uses only rational relaxations: \(e>8/3\),
\(\pi<22/7\), and exact atanh-series bounds for \(\log n\).  In particular,
the lower endpoint is \(Q_N-\log^+n\), while the upper endpoint includes the
positive-series slack and the stated Demailly remainder bound.  This prevents
the finite Taylor cutoff from being silently treated as the infinite Bessel
sum.

```sh
python3 scripts/demailly_b3_directed_interval.py --n 138 --places 400
```

At \(n=138\), the script's entirely rational Demailly remainder budget is
strictly smaller than the \(24e^{-8n}\) radius used by the
[Brent--Johansson enclosure](brent-mcmillan-enclosure.md); they are independent
finite certificates for different product cutoffs and should not be mixed.

## Source and version

Jean-Pierre Demailly, *Precise error estimate of the Brent--McMillan algorithm
for the computation of Euler's constant*, *Moscow Journal of Combinatorics and
Number Theory* 7(4) (2017), 271--306.  The checked local source is
HAL `hal-01377144v2` (submitted 2016-10-08), SHA-256
`54e02390d45d08dd2962a57349c37bea8cee67d959dfe43c94f1618620c783d6`;
the theorem is on article p.4 / PDF physical p.6, equations (0.18)--(0.20).
It is a numerical-error theorem, not a Diophantine or irrationality criterion.
See the [HAL preprint](https://hal.science/hal-01377144v2) and the
[journal record](https://doi.org/10.2140/moscow.2017.7.271).

The exact Bessel/Taylor normalisation is checked against (0.1)--(0.6): the
paper explicitly uses the convention that conventional \(I_0(2n)\) is written
\(I_0(n)\).  Brent--Johansson's distinct \(24e^{-8n}\) symmetric result is
still the fallback when the directed sign gate is not met.
