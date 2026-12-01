# Far-direction entropy budget for finite atomic centered balls

Use `scripts/enclose_ball_far_direction_budget.py` for a finite rational atomic **probability** input when its ordinary centered Euclidean-ball maximal weak-type ratio is to be bounded at every radius through the Round 228 direction-union argument.

This is a new all-scale mechanism, not a replacement for the older affine-plane-support certificate. `certify_ball_affine_support.py` proves an exact input rank and invokes a separate plane-supported weak-type estimate with a dimension-dependent constant. This checker proves the same finite input rank directly, then applies the R228 star-volume/entropy inequality to get a dimension-sensitive ratio that tends to one in the stated low-rank regime.

## Exact statement implemented

For a finite atomic probability `P`, put

\[
H(P)=\sum_y p_y\log(1/p_y).
\]

Round 228 proves, for every finite critical witness family and every dimension,

\[
T\leq1+\sum_y p_y A_y\log(1/p_y),\qquad
A_y=\mathbb E_\theta\min\{1,2\max_{v\in V_y}(\theta\cdot v)_+\}^n .
\]

`V_y` is the **union** of the far-partner directions at source `y`: a direction occurring at several radii is charged once, rather than once per partner or scale. The checker uses every nonzero atom-to-atom displacement from each source. Thus every possible `V_y` is in its certified affine direction span; no guessed critical-ball list is required.

Choose an exact rational `q_ceiling=q0` with \(0<q_0<1/4\). **This helper implements only this Chernoff branch:** it rejects \(k/n>q_0\), even though a finite integer-parameter Beta integral can evaluate some individual angular volumes outside that range. If the exact affine rank is \(k\le q_0n\), set \(b=(q_0+1/4)/2\). For \(k>0\), the script encloses

\[
A_y\le (2\sqrt b)^n+
\left[\left(\frac bq\right)^k
\left(\frac{1-b}{1-q}\right)^{n-k}\right]^{1/2},\qquad q=k/n,
\]

with directed dyadic square-root rounding, and caps it at one. The second term is the optimized chi-square Chernoff estimate for the squared projection. It first merges coincident rational support points, so `atom_count` and \(H(P)\) are canonical, then proves a rational upper bound for `H(P)` using the positive `atanh` series for \(\log(1/p)\) and a geometric tail. The output is consequently a fully rational certificate for `T` for this finite input.

For `k=0` the output is exactly `T <= 1`: all atoms are at one point, so there is no nonzero far-partner direction. The checker does **not** claim a common `q` for unrelated inputs, sharpness at `q=1/4`, or any unrestricted full-dimensional all-scale weak-type bound.

## Run and read the result

```sh
python3 -B scripts/enclose_ball_far_direction_budget.py --input examples/far-direction-budget-rank-zero.json
python3 -B scripts/enclose_ball_far_direction_budget.py --input examples/far-direction-budget-rank-two.json
python3 -B scripts/enclose_ball_far_direction_budget.py --input examples/far-direction-budget-rank-rejected.json
python3 -B scripts/enclose_ball_far_direction_budget.py --self-test
```

The third invocation must exit 1: rank two in dimension eight violates its declared `q0=1/5`. Invalid JSON or nonexact/unnormalized masses exits 2. `far_direction_volume_upper` is an upper bound for every source's direction-star volume, while `weak_type_ratio_upper` is the R228 consequence after the displayed entropy enclosure. The self-test additionally compares its rank-two bound with the exact integer-Beta angular integral in dimension 16. The output is not a numerical measurement of a level-set volume.

## Limits and extension boundary

The R228 proof also permits a different `k`-plane at each source, and a union of at most `M` such planes at a source at an additional factor `M`. This checker deliberately certifies only the stronger, directly checkable one-common-affine-space situation forced by the supplied finite atom coordinates. Do not insert an `M` factor or apply the result to a direction list unless a separate exact witness establishes completeness and the stated per-source subspace cover.

## Source and verification status

- Primary local source: `Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/228/report.md`, commit `79cc1b0`, SHA-256 `517e013a75c49ed362d2eb2a4b000b1b1f6e2b91f436bebb597c8f88916e7a8d`.
- Source verifier: `rounds/228/verify.py`, SHA-256 `9cde646019c2f56cfa2dd5e64c95eb7ecd16b66c05f1c75cf2ee5d31edc72e08`; it performs exact integer-parameter Beta integrals and rational far-row lens checks.
- This helper independently checks finite-input rational rank, normalization, entropy enclosure, Chernoff algebra, and upward root rounding. It does not replace the R228 geometric proof.
