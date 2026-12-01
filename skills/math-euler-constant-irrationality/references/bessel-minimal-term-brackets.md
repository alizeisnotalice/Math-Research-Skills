# R93 least-term Bessel brackets: exact finite Farey certificates

This is a narrowly scoped finite checker for the R93 construction. It is useful when a proposed dyadic Bessel bracket needs a reproducible, exact denominator certificate at a specified cutoff. It is **not** an irrationality criterion and it does not assert that the observed denominators grow over different centres.

For an integer \(z\geq1\), define

\[
 R_K(z)=\frac{\sum_{j=0}^K H_jz^{2j}/(j!)^2}{\sum_{j=0}^Kz^{2j}/(j!)^2},
 \qquad Y_K(z)=\sum_{j=0}^K\frac{z^{2j}}{(j!)^2}.
\]

The last included product term and the rational R93 coefficient are

\[
 t_z=\frac{((4z)!)^3}{4z((2z)!)^4(16z)^{4z}},\qquad
 b(z)=\frac5{12}+\frac{373}{8640z}-\frac{61681}{2903040z^2}.
\]

Let \(P_z\) be the corresponding product sum with its last term included. The checker forms the rational midpoint and radius

\[
 c_K(z)=R_K(z)-\frac{P_z-b(z)t_z}{Y_K(z)^2},\qquad
 r_K(z)=\frac{t_z}{z^2Y_K(z)^2}.
\]

At \(m=2^h\) and \(K\geq8m\), its R93 candidate bracket is

\[
 [L,U]=[(h+1)c_K(m)-h c_K(2m)-\rho,
          (h+1)c_K(m)-h c_K(2m)+\rho],
\]

where \(\rho=(h+1)r_K(m)-h r_K(2m)\). These formulas use only integers and rationals. The Paris/Demailly least-term analysis explains why this is the relevant two-sided construction asymptotically; the program makes its finite claim only after a separate exact Euler--Maclaurin enclosure proves \(L<\gamma<U\).

## What the program certifies

It calculates the Bessel ratios by the integer recurrence

\[
 D_j=j^2D_{j-1}+z^{2j},\qquad B_j=j^2B_{j-1}+jD_{j-1},\qquad R_j(z)=H_j-B_j/D_j.
\]

It independently bounds \(\gamma\) using the Euler--Maclaurin series for \(H_n-\log n\), with a rational atanh-series enclosure of \(\log n\). No decimal expansion of \(\gamma\) is read. The Bessel endpoints are rounded outward to a requested dyadic interval \([A,B]\). Determinant-one Farey parents \(a/q<A\leq c/d\leq B<e/f\) certify that \(c/d\), their mediant, is the rational in that closed dyadic interval with least positive denominator. The checker also gives a strict positive interval for \(q\gamma-a\).

This proves a fact about the one supplied finite bracket. It does not prove that the least-denominator statistic is unbounded as \(h\to\infty\), nor does it prove \(\gamma\) irrational.

## Replays

Run from `skills/math-euler-constant-irrationality` with CPython 3.13.18:

```sh
python3.13 -B scripts/check_bessel_minimal_term_brackets.py \
  --input examples/bessel-minimal-term-brackets-r93-positive.json
python3.13 -B scripts/check_bessel_minimal_term_brackets.py \
  --input examples/bessel-minimal-term-brackets-r93-m16.json
python3.13 -B scripts/check_bessel_minimal_term_brackets.py \
  --input examples/bessel-minimal-term-brackets-r93-rejected.json
python3.13 -B scripts/check_bessel_minimal_term_brackets.py --self-test
```

The first and \(m=16\) fixtures replay genuine R93 cases at source revision `98f01cf`; the latter has the practical cutoff \(K=128\). The rejection fixture is deliberately one dyadic bit below the required outward precision and must exit with status 2. The self-test checks the small genuine replay and this precision rejection.

## Provenance

The formulas and selected invariants are a compact, standalone replay of `euler-gamma-irrationality/computation/formal/bessel_minimal_term_brackets.py` and `proofs/bessel-minimal-term-brackets.md` at pinned revision `98f01cf`. The program deliberately replaces that source's shared interval helper with its own exact Euler--Maclaurin/log enclosure, so strict containment is an independent computational cross-check rather than a reuse of the Bessel calculation.
