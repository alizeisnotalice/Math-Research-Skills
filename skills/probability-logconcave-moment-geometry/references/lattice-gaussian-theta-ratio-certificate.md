# Rank-one lattice-Gaussian theta-ratio certificate

This is a bounded executable consequence of Lemma 2.1 in `BKT universality
for height and planar spin fields`, physical PDF pp. 11--12.  For
`L=Z`, precision `t>0`, and

\[
 w_t(a)=\sum_{n\in\mathbb Z}\exp[-t(n+a)^2/2],
\]

the source states

\[
 w_t(0)^2w_t(x+y)w_t(x-y)\geq w_t(x)^2w_t(y)^2.
\]

`scripts/check_rank_one_theta_ratio.py` accepts a rational `t,x,y`.  It
reduces each shift modulo `Z`, bounds the finite central sum with rational Taylor
enclosures for `exp(-q)`, and bounds both Gaussian tails by a geometric majorant.  It
accepts only when the resulting rational intervals prove a strict instance of the
displayed inequality.  It keeps endpoints as exact fractions internally.  Its
JSON reports short decimal diagnostics together with the exact sign decision
and numerator/denominator bit lengths, rather than emitting unwieldy rational
integers.

The certificate covers a supplied one-dimensional lattice instance.  It does
not prove the source's general finite-dimensional comparison, covariance
ordering, precision monotonicity, graph quotient conditions, or a BKT
statement.

Source SHA-256
`5e6a8df09e021c4a114360d4bda50622ccac64d51150045a3df299565b133152`.
The source is an OpenAI manuscript dated 2026-09-24.  Its Lemma 2.1 derives
the comparison using the `L/2L` coset identity and Cauchy--Schwarz.

Run a supplied certificate with:

```sh
python3 -B scripts/check_rank_one_theta_ratio.py examples/theta-ratio-positive.json
```
