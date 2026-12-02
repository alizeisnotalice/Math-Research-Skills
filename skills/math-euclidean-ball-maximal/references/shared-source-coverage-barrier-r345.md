# Shared-source coverage barrier

Use this checker to quantify the R345 obstruction only after a proposed
finite Euclidean construction has supplied its geometry and a whole family of
R343-compliant marked rows.  It is a warning against replacing real
observation volume by a count of independently feasible marking rows.

Fix \(1/2<\eta\le1\), \(1/\eta<t<2\), and
\(1/(\eta t)<q<1\), and set
\(\beta=\eta tq-1\).  In the R345 construction there are
\(L=\lceil(6/5)^n\rceil\) equal, disjoint observation pieces.  If each
touched piece has a selected \(\eta\lambda\)-marked R343 row, the actual
core-width hypothesis is
\[
  0\le\delta\le1-\sqrt3/2,\qquad 0\le h<1.
\]
For a rational upper enclosure \(\bar\delta\ge\delta\) and rational
\(\bar R\ge(2/(\eta t))^{1/n}\), the packing argument gives
\[
 M_0\le
 \frac{(1+2\bar\delta\bar R/(7/5))^n+2/\beta}{\beta}.
\]
Thus the portion of the equal-piece observation region touched by the marking
centres is at most \(M_0/L\).  The script checks all displayed numerical
premises with `Fraction`, returns the exact integer touched-piece cap and its
relative-volume cap (while keeping the exponentially large raw rational as a
compact expression), and requires four explicit attestations for facts that
cannot be inferred from those numbers.

The enclosure need only dominate the supplied actual \(\delta\); it need
not lie above \(1-\sqrt3/2\).  Thus it may be a tighter rational envelope.
If its packing base is below \(6/5\), the returned cap is in the stated
exponential-decay regime.  A wider conservative envelope can make that test
false.  The same finite inequality still holds, and the checker returns its
cap after truncating at all \(L\) pieces, which may simply be `1`.

```sh
python3 -B scripts/check_shared_source_coverage_barrier.py \
  examples/shared-source-coverage-barrier-r345-positive.json
python3 -B scripts/check_shared_source_coverage_barrier.py \
  examples/shared-source-coverage-barrier-r345-small-n-trivial.json
python3 -B scripts/check_shared_source_coverage_barrier.py \
  examples/shared-source-coverage-barrier-r345-tight-enclosure.json
python3 -B scripts/check_shared_source_coverage_barrier.py \
  examples/shared-source-coverage-barrier-r345-conservative-nondecay.json
python3 -B scripts/check_shared_source_coverage_barrier.py \
  examples/shared-source-coverage-barrier-r345-attestation-rejected.json
```

The first run uses \(n=1024\), \(\eta=3/4\), \(t=3/2\),
\(q=15/16\), \(\bar\delta=67/500\), and
\(\bar R=1+1/n\).  The latter is certified by
\(\bar R^n\ge2/(\eta t)\).  Here `67/500` is a uniform rational enclosure
for every permitted \(\delta\), while the tight-enclosure input uses
\(\bar\delta=\delta=1/10\).  The checker separately proves the supplied
actual \(\delta\) satisfies the irrational width threshold through
\((1-\delta)^2\ge3/4\).  The rejected input demonstrates that a missing
whole-family R343 envelope attestation rejects the claim.  The small-
dimension input and the deliberately over-wide `1/5` enclosure both return a
valid relative cap `1`; the latter reports `exponential_decay_gate: false`.

This is a conditional counterexample certificate, not a universal coverage
theorem.  In its source construction the omitted observation volume has
normalized original-threshold mass of order \(n^{-3/2}10^{-n}\).  Therefore
the checker must not be used to claim an unrestricted Euclidean-ball weak-type
bound or lower bound, nor to infer that every omitted volume materially
contributes to a weak-type ratio.

## Local source and replay

Distilled from `Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/345/`
at committed source revision
`36739fb1ca2376bb34b6b461694f85e747248cbf`.  SHA-256 values are
`418b7096170d47adf6628b34e92c594e698e3ae472abb0c96573dc958cd5c146`
for `report.md` and
`5fb1fd4a2e02094eb3b8ce1d5ec1927bcdb9d52026e2792dc5368f1adbd2bd6c`
for `verify.py`.  The original verifier was replayed with Python 3.15 and
reported the rational relative upper bound below `0.013930` at \(n=1024\).
That replay verifies its selected finite parameter inequalities and shell
identity; it does not replace the analytic construction proof.
