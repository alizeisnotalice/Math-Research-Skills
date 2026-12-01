# Fixed-bandwidth Gaussian mixtures: centre moments and ray transport

## Scope and status

This note distils rounds 295--299 of the Euclidean-ball-maximal research
repository at source pin `bd3dfbd0707adf371b4e3fcc6cffd3d326176026`.  It is
an actionable *input-family restriction*, not a solution of the general
endpoint problem.  Statements labelled **source analytical claim** are the
arguments recorded in those rounds, not independently re-proved here; this
audit ran the small, bounded source verifiers but did not turn their finite
numerical checks into proof certificates.

For a finite positive mixture write

\[
 P=W\int \mathcal N(a,\tau^2I_n)\,d\Pi(a,\tau),\qquad
 T_o(a,\tau)=\frac{|a-o|}{\tau}.
\]

The most important special case is the unit-bandwidth equal-weight mixture
`P = W N^{-1}\sum_j N(a_j,I_n)`.  Its centres may repeat (or be perturbed to
be distinct without changing the weak limit used below).

## What fixed bandwidth does and does not reduce

**Source analytical claim (R295).**  At each fixed dimension, the optimal weak `(1,1)`
constant over finite, equal-weight, unit-covariance Gaussian translates is
the full optimal constant over all `L^1` inputs.  The recorded argument
approximates an arbitrary probability density by empirical measures, smooths
at a vanishing scale, rescales to unit covariance, and passes strict ball
inequalities through weak convergence.

Thus a putative lower-bound construction may be sought among fixed-bandwidth
translate mixtures.  This is an equivalence of *suprema at a fixed n*; it
does not supply a finite mixture with large weak norm, nor a cross-dimensional
lower bound.

R295 also gives a safe simplification: convolution with a radial decreasing
probability kernel cannot increase the centered-ball maximal function.  Hence
isotropic smoothing of one source is free.  For genuinely different source
groups, the recorded generic combination bound is controlled by the entropy
of the group masses; splitting one already-payable group is not a geometric
gain.

## The ray-transport estimate

After the ball-to-Gaussian comparison and a change to a ray `x=rho theta`,
the source reduces a component to a transport envelope of the form

\[
 {1\over n}\int_{S^{n-1}}
 \sup_{y>0,\,0\le t\le L}y^n\phi(y\theta-te)\,d\theta.
\]

Here `t` is a centre displacement measured in the smoothed bandwidth.  The
R297 source proof bounds this by `C(1+L)/sqrt(n)` (for `n >= 8`).  It uses the
best displacement for fixed `y`, a one-dimensional spherical-coordinate
calculation in the untruncated region, and radial-derivative control for the
two endpoint envelopes.  Crucially, this pays the volume of a ray superlevel
set even when that set is disconnected; it is not merely a pointwise bound.

R298 combines the same ray estimate with a noncentral residual bound for a
single ball average,

\[
 A_r(x)\le C\min\{\sqrt n,\sqrt{1+p^2}\}\,
 \phi_h(x-a),\quad p={r\over\tau\sqrt n},\quad
 h=\tau\sqrt{1+p^2}.
\]

The useful feature is the `sqrt(1+p^2)` coefficient, rather than the older
uniform `sqrt(n)`: on a dyadic `p` band it cancels the effective displacement
`T_o/2^j`.  Summing the remaining bands is exactly where the `log(n+1)` loss
appears.

## Centre-moment gates

The following are source-claimed upper bounds, with absolute constants and
all thresholds included:

| Round | Recorded bound for `sup_alpha alpha |{M_nP>alpha}|/W` | Consequence for a divergent unit-bandwidth family |
|---|---|---|
| R296 | `C[1 + E T_o + n^(-1/2) E T_o^2]` | bounded relative second moment rules out divergence |
| R297 | `C[1 + n^(-1/4) E T_o]` | necessarily `n^(-1/4) inf_o E|a-o| -> infinity` |
| R298 | `C[1 + log(n+1)/sqrt(n) E T_o]` | necessarily `log(n+1)/sqrt(n) inf_o E|a-o| -> infinity` |

The R298 condition is the strongest of these necessary first-moment gates:
for a divergent sequence its mean centre distance must outgrow
`sqrt(n)/log(n+1)`, after optimizing the reference point.  It is not
sufficient: the estimates are upper bounds, and no construction in these
rounds certifies new superlevel volume from such centre growth.

There is **no independent third-centre-moment transport theorem** in R295--
R299.  A bounded third moment is only a stronger, derivative consequence of
the R296 second-moment gate (`E T_o^2 <= (E T_o^3)^(2/3)`).  Conversely, the
R298 first-moment obstruction implies by Jensen that divergence forces
`(log(n+1)/sqrt(n))^3 E T_o^3` to be unbounded, but this is not an improved
ray estimate and should not be presented as one.

The gates also do not reverse.  For example, the source notes that centres
on a fixed low-dimensional affine plane can have arbitrarily large separations
yet remain payable by the earlier affine-support and radial-smoothing bounds.
Growing centre count, growing entropy, or a large first/second/third moment
therefore cannot by itself establish a lower bound.

## How to use this in a construction or audit

1. Normalize every candidate component by its own bandwidth and compute
   `T_o=|a-o|/tau`; optimize or at least report the choice of `o`.
2. Apply the R298 first-moment gate before expensive geometry.  If
   `(log(n+1)/sqrt(n)) E T_o` is uniformly bounded, this mixture family cannot
   witness divergent weak constants.
3. If the gate permits a candidate, it only licenses a geometric search.  To
   claim lower-bound progress, fix one threshold and certify the measure of
   the **actual union** of its ball-witness superlevel regions, including
   overlaps between radius bands and between components.
4. Do not add dyadic-band contributions as though they were disjoint.  The
   R298 logarithm is precisely the cost of that coarse independent-band
   payment.  Removing it requires a joint same-threshold/observation-point
   constraint, or an example proving genuinely new volume band by band.

## R299 is a validation plan, not a result

The pin contains no `rounds/299` report or verifier.  Its only R299 change is
a research-plan revision.  It proposes (rather than proves) testing unit
three-point and uniform spherical shells on a positive-volume observation
domain, comparing ball and heat averages at neighbouring radii, and then
testing whether two shared-source windows control their true union.  The
stated acceptance rule is appropriate: a one-point ball/heat ratio, a change
in a discrete cost, or a radius-wise numerical scan is not enough; the same
threshold must have a certified union-volume estimate which is summable over
the relevant bands.  Treat R299 as a checklist for the missing overlap step,
not as a transport or mixture theorem.

## Bounded verification actually run

Using the requested isolated Python interpreter with bytecode writing
disabled, the pinned source scripts for R295--R298 were hash-matched to
`bd3dfbd` and completed successfully:

* R295: 36 Gaussian scaling, 6 interval-kernel monotonicity, and 3 truncated
  layer-cake budget checks.
* R296: 36 finite-difference mixed-derivative checks; two-dimensional
  ray-envelope quadrature stayed below its displayed analytic budget at
  `T=0,0.5,2,5`.
* R297: 112 sampled envelope-versus-grid comparisons and 24 dyadic
  scale-sum checks.
* R298: 100 sampled Poisson-representation ball-kernel comparisons and 12
  scale-budget checks.

Those checks detect local formula and bookkeeping errors in the sampled
regimes only.  They do not certify the all-parameter inequalities, the
asymptotic constants, or any general lower-bound construction.
