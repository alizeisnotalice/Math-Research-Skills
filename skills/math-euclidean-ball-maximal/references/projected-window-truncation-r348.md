# Projected-window truncation at one hyperplane base

Use this card in dimension \(n\ge2\) after reducing a finite positive atomic
input on \(\mathbb R^{n-1}\times\{0\}\) to a fixed base point \(u\).  For a captured
set \(S\), let \(w(S)\) be its mass, \(d_S\) its largest horizontal distance,
and \(\tau=\lambda\omega_n\).  Its critical squared radius is
\[
t_S^2=(w(S)/\tau)^{2/n},\qquad
h_S=(t_S^2-d_S^2)_+^{1/2}.
\]

At fixed \(u\), sort atoms by squared horizontal distance and keep complete
tie groups.  A subset with a given furthest distance is dominated by the
whole prefix. Its mass is at least that of the subset, so it preserves any strict
activity and any surviving \(L\)-trimming test.  The checker therefore uses
only whole prefixes and enforces the strict gate
\[
 d_S^{2n}<(w(S)/\tau)^2.
\]
If \(w_*\) is the greatest mass of an active prefix, the R348 near-window
condition is exactly
\[
 t_S>t_*/L \quad\Longleftrightarrow\quad w(S)L^n>w_*.
\]
Both tests require strict inequality. The reported heights are outward
dyadic enclosures obtained with integer comparisons.

Run the finite checker on the supplied pruning example:

```sh
python3 -B scripts/check_projected_window_truncation_r348.py \
  --input examples/projected-window-truncation-r348-prune.json
```

The boundary fixture exits 1 because \(d_S^{2n}=(w(S)/\tau)^2\) fails
the strict activity test.

```sh
python3 -B scripts/check_projected_window_truncation_r348.py \
  --input examples/projected-window-truncation-r348-boundary-rejected.json
```

## Global theorem and boundary

Round 348 proves, for a finite hyperplane-supported positive atomic input and
its **same-input** extremal quantity \(T(P)\), that for every
\(\lambda>0,L>1,B>0\), deleting all active windows with \(t_S\le t_*/L\) loses at most
\[
 [\sqrt e\,B/L+\sqrt2e^{-B^2/4}]T(P).
\]
For \(L=32,B=4\), this is less than \(T(P)/4\).  The script verifies the finite reduction at one fixed base. The global
inequality uses integration over base points. Bounding repeated use of
one source among retained windows remains a separate estimate.

The Euclidean-ball project Round 348 report has SHA-256
`125c5f4b8e5e6859101c7155126f4ca22ca83f9fda154cbcacb56812dc92af59`.
Its original verifier has SHA-256
`9df6b218611b84a20e38918564ca4c7c48fed3e228f10bac6fc9d0f06dc6dbb9`.
The original verifier was independently replayed with CPython 3.13.18:
1,212 base/threshold checks, 650 active cases, 52 positive trims, five exact
moving-threshold values, and 1,026 unequal-weight rectangle checks all passed.
