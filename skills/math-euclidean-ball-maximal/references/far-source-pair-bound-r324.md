# Far-source pair lower bound

For a probability measure \(\nu\) on Euclidean space, fix \(r>0\) and
assume every **closed** ball of radius \(r/2\) has mass at most \(1/2\).
If \(0<t<1/\sqrt2\), choose the least integer \(m\ge2\) satisfying

\[
 \sum_{j=1}^{m-1}\frac j{j+1}>2(m-1)t^2 .
\]

Then

\[
 (\nu\otimes\nu)\{(y,z):|y-z|>tr\}\ge\frac1{32m}.
\]

The condition on \(t\) is \(t^2<1/2\), and pairs at distance exactly \(tr\)
are excluded from the far-pair event.

If the far-pair probability were below \(1/(32m)\), Markov's inequality
would give mass below \(1/8\) to the points whose far-neighbour mass
exceeds \(1/(4m)\). After choosing \(j<m\) good points, exclude the bad
points, the closed half-radius ball around their mean, and each chosen
point's far neighbours. The excluded mass is at most
\(1/8+1/2+j/(4m)<1\). The next point is within \(tr\) of all earlier
points and farther than \(r/2\) from their mean. The variance sum grows
at insertion by more than \(j r^2/[4(j+1)]\), yet the final sum is at
most \((m-1)t^2r^2/2\) by the pairwise formula for variance. This
contradicts the displayed inequality for \(m\).

The checker requires merged support points, positive rational masses summing to
one, rational \(r>0\), and rational \(t\) with \(t^2<1/2\). It enumerates
every affinely independent active set of at most \(d+1\) atoms, computes its
rational affine circumcentre, and measures the closed ball of radius \(r/2\).
This is complete. A maximum-mass closed ball has a minimum enclosing ball of
its captured finite set, whose centre is spanned by an affinely independent
subset of the active boundary. Replacing its centre by that
minimum-enclosing-ball centre can only retain captured atoms.

Run from the skill directory.

~~~sh
python3 -B scripts/check_far_source_pair_bound.py --input examples/far-source-pair-bound-accepted.json
python3 -B scripts/check_far_source_pair_bound.py --input examples/far-source-pair-bound-strict-boundary.json
python3 -B scripts/check_far_source_pair_bound.py --input examples/far-source-pair-bound-active-triple.json
python3 -B scripts/check_far_source_pair_bound.py --input examples/far-source-pair-bound-half-ball-fails.json
python3 -B scripts/check_far_source_pair_bound.py --self-test
~~~

The accepted two-dimensional example has closed-half-ball mass `1/3`,
far-pair probability `2/3`, and the R324 lower bound `1/96`. The
strict-boundary example has two ordered pairs at exactly \(tr\), which the
checker excludes, and returns probability `5/8`. The final example exits
`1` because its closed half-ball contains total mass one. The active-triple
example reaches the permitted half-mass boundary at the rational circumcentre
\((1,3/4)\) of three active atoms.

## Scope

The R324 route applies this lemma after a successful maximal-function witness
has no \(\lambda/2\) diameter witness. The checker does not establish that
connection, choose a measurable first witness radius, estimate the subsequent
cross-scale \(P^2\) integral, or prove a general weak \((1,1)\) estimate.
It is a single-witness geometric certificate only.

## Source record

Distilled from local source
Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/324/report.md
at source commit `325642d166fd5f822ab723458f6ce452072cce48`, read on 2026-12-02.
The report SHA-256 is
`99249d643d2163c6b0dbbf65cc8309ee2c4bedf6ec110234a496e41f2c991d60`.
The source checker SHA-256 is
`231b93e44bf5a482e6905139a7b9a4d568bd3a4150bda68fe528f911ec0e3346`.
