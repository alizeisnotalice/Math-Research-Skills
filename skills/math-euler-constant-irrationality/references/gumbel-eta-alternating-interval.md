# Generalized Eta alternating interval

Let

\[
 \eta(r)=-r!\sum_{k=1}^{\infty}\frac{(-1)^k}{k^r k!}
 =r!\sum_{k=1}^{\infty}\frac{(-1)^{k+1}}{k^r k!},\qquad r\geq0.
\]

For each fixed nonnegative integer \(r\), the positive magnitudes
\(a_k=r!/(k^r k!)\) strictly decrease to zero.  Therefore the consecutive
partial sums bracketing any truncation form a strict rational interval for
\(\eta(r)\).  The script uses exactly that interval and no floating-point
arithmetic.

Powers writes this identity as equations (5), (7), and (8), and identifies
\(\eta(r)=\gamma(r)+\delta(r)/e\) in equation (9).  In particular
\(\eta(1)=\gamma+\delta/e\).  The source is Michael R. Powers,
*Transcendence Results for \(\Gamma^{(n)}(1)\) and Related Sequences of
Generalized Constants*, arXiv:2511.01849v7, physical pp. 1--2.  The local
15-page PDF has SHA-256
`d21affc210dfe9ba7d57c6233052be25f165b6ea305ad83f6c4e4cafea49d40b`.
No published version was located in this review.

The interval is an elementary consequence of the displayed alternating
series.  It does not use, endorse, or require the preprint's later
transcendence claims.  Since \(\eta(1)\) contains the additional constant
\(\delta/e\), it cannot enclose \(\gamma\) or prove anything about the
irrationality of \(\gamma\).

```sh
python3 -B scripts/gumbel_eta_interval.py --order 1 --terms 4 --candidate 4/5 --self-test
```
