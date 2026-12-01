# One Gaussian with arbitrary covariance: all-radius budget

This card records the R292--R294 Gaussian branch for the centered Euclidean
ball maximal operator.  Its endpoint is deliberately narrower than an
all-input result: it proves an absolute weak-type bound for **one Gaussian
measure** with an arbitrary positive-semidefinite covariance matrix.  It does
not prove a bound for a mixture of Gaussians or an arbitrary measure.

For a finite positive Gaussian measure \(\mu=W\,N(m,\Sigma)\) on
\(\mathbb R^n\), R294 claims

\[
 \alpha\,\lvert\{x:M_B\mu(x)>\alpha\}\rvert\le C W
 \qquad(\alpha>0),
\]

with an absolute \(C\), uniformly in \(n\), the mean, the PSD covariance
\(\Sigma\), its rank, and its condition number.  Thus neither an invertible
covariance nor a bounded condition number is an analytic hypothesis.  The
singular case is obtained from \(\Sigma+\varepsilon I\) by weak convergence
and strict open-ball witnesses.

## What differs from the affine transport result

R291 begins with a measure supported on one affine \(k\)-plane.  Its
posterior transport makes the *tangential mixture* evolve with scale; an
independent normal \(\chi_{n-k}\) radius then supplies the comparison.  The
all-scale bookkeeping has a positive-codimension loss and only gives a finite
constant when \(k/n\le b<1\).  It is not a full-dimensional theorem.

R292 allows codimension \(m=n-k\) to shrink, provided
\(m\ge A\sqrt{n\log(n+1)}\), and pays \(C n/m\).  R293 adds an independent
normal Gaussian thickening \(\nu\otimes N(0,\tau^2I_m)\).  Its small-radius
comparison with the heat maximal function has a logarithmic loss, and its
intermediate-/large-radius argument still uses that product structure.

R294 is neither of those extensions.  It fixes a *single* Gaussian, diagonalizes
its covariance, and uses the deterministic scale dependence of that one
Gaussian.  It supplies no mechanism to replace an arbitrary Gaussian mixture
by one Gaussian, so the universal Euclidean-ball endpoint remains outside the
scope of this card.

## The R294 all-radius split

After translation and rotation, write the covariance as
\(\operatorname{diag}(v_1,\ldots,v_n)\), initially with \(v_i>0\), and let
\(p_t\) be the heat-smoothed Gaussian with coordinate variances \(v_i+t\).

1. **Heat levels.**  Each strict heat superlevel set is one ellipsoid
   \[
   E_t=\operatorname{diag}(\sqrt{v_i+t})B(0,\sqrt{h(t)}),\qquad
   h(t)=2\log\frac{(2\pi)^{-n/2}}{\alpha\prod_i\sqrt{v_i+t}}.
   \]
   Comparing consecutive ellipsoids with the old radius held fixed bounds
   the new volume by \(|E_t|\,d\log\det A_t\).  Since
   \(dh=-2d\log\det A_t\), the gamma integral gives cumulative normalized
   new volume at most one; the initial ellipsoid costs at most one more.
   Hence \(\alpha|\{\sup_{t\ge0}p_t>\alpha\}|\le2\).

2. **Small ball radii.**  Let \(u\) be the median coordinate variance and
   \(\sigma=r/\sqrt n\).  If \(\sigma^2\le u\), at least half the tilted
   residual coordinates have variance at least \(1/2\).  Fourier inversion
   bounds the squared-residual density by \(C/\sqrt n\).  This cancels the
   \(C\sqrt n\) factor in the exact ball-to-heat-kernel identity, so these
   ball averages are pointwise dominated by a constant times the heat maximal
   function.  This is a proof constant, not a computed numerical value.

3. **Remaining radii.**  For \(\sigma^2\ge u\), at least half the variances
   are no larger than \(\sigma^2\).  At a log-scale \(\ell=\log\sigma\), the
   normalized kernel has the exact distribution
   \[
   \log F_\sigma(X)=U_\ell-Y,\quad
   U_\ell=\sum_i\log\frac{\sigma}{\sqrt{v_i+\sigma^2}},\quad
   Y=\chi_n^2/2.
   \]
   Here \(U_\ell'\le3n/4\), whereas the reference threshold has derivative
   \(n\).  Log-scale windows of length \(n^{-1/2}\) therefore yield threshold
   locations separated by at least \(\sqrt n/4\).  The gamma density has
   peak and total variation \(O(n^{-1/2})\), so a separated-sampling bound
   makes the sum over every remaining window \(O(n^{-1/2})\).  It cancels the
   window normalization \(O(\sqrt n)\), without a scale-count or condition-
   number loss.

The displayed inequalities explain why the conclusion is uniform in the
eigenvalues, but they are analytic estimates; the exact checker below does
not certify them.

## Exact rational covariance gate

For small rational test data, the checker reuses the repository's exact
Schur-complement PSD routine and exact row rank.  It verifies \(\Sigma\succeq0\)
and, when rational \(0\le L\le U\) are supplied, the two Loewner statements
\(LI\preceq\Sigma\preceq UI\).  If \(L>0\), it reports the certified condition
number upper bound \(U/L\); if \(L=0\), it correctly allows a singular
Gaussian.  These are only data gates: R294 itself needs neither bracket.

```sh
python3 -B scripts/check_ball_gaussian_covariance.py --input examples/ball-gaussian-covariance-positive.json
python3 -B scripts/check_ball_gaussian_covariance.py --input examples/ball-gaussian-covariance-singular.json
python3 -B scripts/check_ball_gaussian_covariance.py --input examples/ball-gaussian-covariance-rejected.json
python3 -B scripts/check_ball_gaussian_covariance.py --self-test
```

The first two commands and the self-test exit zero.  The third exits one:
its matrix has a negative quadratic direction.  The tool never evaluates a
maximal-function level set or promotes a finite rational covariance check to
an analytic proof.

## Audit record

The source was pinned at commit `9282ba4` (R294).  The original R292, R293,
and R294 `verify.py` programs were replayed unchanged: their outputs report,
respectively, 25 parameter pairs and four selected radii; 18 Gaussian
convolution/inverse-tilt/derivative checks; and heat-level ratio
`0.45302135556694273` plus the listed Gamma-gap tests in dimensions 16, 64,
and 128.  R294's verifier SHA-256 was
`785e5aded7d92a18b03f54089ee1ccb20f9e6bbfc4f1068a23a1cc6f9230e61f`.
Those finite calculations check formulas and sample gates only.  The
dimension-free conclusion rests on the analytic heat-ellipsoid and
separated-Gamma-density arguments above.

Source: local Euclidean-ball project R292--R294, commits `7a5e0a4`,
`338d0f5`, and `9282ba4` (2026-12-01).
