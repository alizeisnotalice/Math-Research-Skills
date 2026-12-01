# Two-scale Bessel truncations: exact rational tail gate

This is a narrowly scoped R88--R90 gate for a single dyadic center.  It is useful when a proposed log-free Bessel construction has a common finite cutoff and one needs to rule out small reduced integer forms at that center.  It is not an irrationality criterion.

For an integer (z\geq1), put

\[
 u_j(z)=\frac{z^{2j}}{(j!)^2},\qquad
 R_K(z)=\frac{\sum_{j=0}^K H_j u_j(z)}{\sum_{j=0}^K u_j(z)}.
\]

At (m=2^h), the common-cutoff combination

\[
 V_K=(h+1)R_K(m)-hR_K(2m)
\]

has no logarithm: the Brent--McMillan identity is

\[
 R_\infty(z)=\log z+\gamma+\frac{K_0(2z)}{I_0(2z)}.
\]

Thus the two (log) terms cancel.  With (K\geq6m), the positive-series increment comparison gives that (V_K) decreases to (L_h), and the elementary integral estimates used here give

\[
 \frac{(4/11)^{4z}}{6z}<\frac{K_0(2z)}{I_0(2z)}<10(3/8)^{4z}.
\]

Consequently the exact positive rational number

\[
 g_h=(h+1)\frac{(4/11)^{4m}}{6m}-10h(3/8)^{8m}
\]

is a lower bound for (L_h-\gamma) whenever it is positive.  The checker rejects a center if this displayed gate is not positive.

## Exact truncation tail

Write (D_K=(K!)^2\sum_{j=0}^Ku_j(z)), and compute it together with (B_K) using

\[
 D_j=j^2D_{j-1}+z^{2j},\qquad B_j=j^2B_{j-1}+jD_{j-1},\qquad
 R_K(z)=H_K-B_K/D_K.
\]

For (t=R_\infty(z)-R_K(z)), set

\[
 b=\frac{z^{2(K+1)}}{(K+1)^2D_K},\quad
 \rho=\frac{z^2}{(K+2)^2},\quad g=H_{K+1}-R_K(z).
\]

When (0<\rho<1), exact rational arithmetic gives

\[
 \frac{bg}{1+b/(1-\rho)}\leq t\leq
 b\left(\frac{g}{1-\rho}+\frac{\rho}{(K+2)(1-\rho)^2}\right).
\]

At (J=8m), the interval

\[
 \bigl(V_J-h t^+_{2m,J},\,V_J\bigr]
\]

contains every (V_K) with (K\geq J), by the monotonicity lemma.  The script rounds its endpoints outward to an explicitly requested dyadic precision.  It rejects a request below

\[
 9-\lfloor\log_2(h t^+_{2m,J})\rfloor,
\]

so the public finite fixture cannot silently reuse a coarser interval.

## Farey denominator gate

The script finds determinant-one Farey parents around the dyadic interval. Their mediant is the rational in the interval of least positive denominator (Q).  It also enumerates (6m\leq K<8m) using the integer recurrences and records the smallest reduced denominator there.  If both the finite-prefix denominators and (Q) satisfy (qg_h>1), then

\[
 A_K-q_K\gamma>1\qquad(K\geq6m),
\]

for the reduced form (V_K=A_K/q_K).  No decimal digits of (gamma) are read or used.

Replay the finite (h=4,m=16) certificate:

```sh
python3.13 -B scripts/check_gamma_bessel_truncation_tail.py \
  --input examples/gamma-bessel-truncation-tail-r90-m16.json
python3.13 -B scripts/check_gamma_bessel_truncation_tail.py --self-test
```

The result applies only to this center and its whole cutoff half-line.  It does not show that comparable gates hold for infinitely many centers, and therefore does not prove that (gamma) is irrational.

## Provenance and status

This implementation is a compact exact-arithmetic replay of the R88--R90 construction in the pinned source revision `151a4f2` (R90: infinite truncation-tail certificate).  Its output is a finite computational certificate conditional on the displayed Bessel remainder bounds and monotonicity lemma; it is not an independent proof of those analytic lemmas.
