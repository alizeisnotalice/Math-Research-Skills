# Common-radius variation and witness-local Laplacian budget

Use this card only after fixing the ambient dimension `n`, the centered
**open-ball** maximal operator

\[
 Mf(x)=\sup_{r>0}\frac{1}{\omega_n r^n}\int_{B(x,r)}f,
\]

and one fixed threshold `lambda>0`.  It packages two different conditional
estimates.  The first is a common-radius envelope for a plane-supported mixed
source.  The second is a full-dimensional theorem for an `L1` density with a
finite distributional Laplacian.  Neither is a bound for arbitrary measures
or a way to choose witnesses from a numerical grid.

## Plane-supported common-radius variation budget

Let `1<=d<n`, let

\[
 P=f\,du+\sum_i w_i\delta_{a_i}
\]

be supported on one `d`-dimensional affine plane in \(\mathbb R^n\), where
`f>=0` is integrable on that plane, the atom list is finite, and `w_i>0`.
Put

\[
 W=P(\mathbb R^n),\qquad
 L=\left(\frac{W}{\lambda\omega_n}\right)^{1/n},\qquad
 l_i=L\left(\frac{w_i}{W}\right)^{1/n},
\]

\[
 B(n,d)=\frac dn\frac{\omega_d\omega_{n-d}}{\omega_n}
 \left(\frac dn\right)^{d/2}
 \left(1-\frac dn\right)^{(n-d)/2},\quad A=nB(n,d),
\]

and \(c_n=2\omega_{n-1}/((n+1)\omega_n)\).  If `Df` is a finite
gradient measure, or the plane Laplacian `Delta_d f` is a finite
distributional measure,
then respectively

\[
 \lambda|\{M P>\lambda\}|
 \le W+A\sum_iw_i\log\frac{L}{l_i}
 +\frac{L c_n}{2}|Df|(\mathbb R^d),
\tag{1}
\]

\[
 \lambda|\{M P>\lambda\}|
 \le W+A\sum_iw_i\log\frac{L}{l_i}
 +\frac{L^2}{4(n+2)}|\Delta_d f|(\mathbb R^d).
\tag{2}
\]

Take the smaller continuous-source term when both hypotheses hold.  In the
pure-density case the same variation calculation permits `d=n`; in the mixed
statement above, the plane codimension is positive.  A failed regularity
hypothesis means that its corresponding displayed cost is unavailable, not
that the cost is zero.

The mechanism is genuinely common-radius.  For the projected ball kernel
`K_r`, combine the whole continuous source before taking a positive scale
increment:

\[
 \int_0^L\!\int (\partial_r(K_r*f))_+\,du\,dr.
\]

Its two bounds are \(Lc_n|Df|/2\) and
\(L^2|\Delta_d f|/(4(n+2))\).  The latter uses
\(\partial_r(K_r*f)=r(K_r^{[n+2]}*\Delta_d f)/(n+2)\).  Each atom enters at
`l_i` and subsequently costs at most \(w_iA\log(L/l_i)\).  Thus one must
not discretize `f` and charge it artificial atomic entropy, nor move the
positive part inside a decomposition of `f`.

This is a fixed-`lambda` estimate: `L` changes when `lambda` changes.  It
does not supply a simultaneous all-threshold or all-input-class bound.

## Full-dimensional witness-local Laplacian budget

Now let `f>=0` be in \(L^1(\mathbb R^n)\), let \(W=\int f>0\), and assume
\(\mu=\Delta f\) is a finite signed Radon measure.  This is a
full-dimensional input hypothesis; do not infer it from the plane-supported
statement above.  Set

\[
 E=\{Mf>\lambda\},\qquad
 L=\left(\frac{W}{\lambda\omega_n}\right)^{1/n},
\]

and define the measurable local radius

\[
 \ell(y)=\sup\left\{t>0:
 \int_{B(y,2t)}f>\lambda\omega_n t^n\right\},
\tag{3}
\]

with supremum zero for the empty set.  Then \(0\le\ell\le L\) and

\[
 \boxed{\quad
 \lambda|E|\le\int_{\mathbb R^n}\min(f,\lambda)
 +\frac{1}{2(n+2)}\int\ell(y)^2\,d\mu^+(y).\quad}
\tag{4}
\]

The denominator in (3) is the volume factor for the original radius `t`.
Although its numerator uses `B(y,2t)`, replacing the denominator by
\(\lambda\omega_n(2t)^n\) changes the condition and invalidates (4).

Here is the witness-localization point that must be retained.  On
\(G=E\cap\{f<\lambda\}\), choose a measurable **strict** witness
`t(x)>0`, for example by enumerating positive rational radii.  It satisfies

\[
 \int_{B(x,t(x))}f>\lambda\omega_n t(x)^n.
\]

If `K_s` is the probability kernel obtained by projecting the uniform ball in
dimension `n+2` to \(\mathbb R^n\), then

\[
 J(y)=\int_0^L s\int_{G\cap\{x:t(x)>s\}}K_s(x-y)\,dx\,ds
\]

obeys the signed identity/inequality

\[
 \lambda|E|\le\int_E\min(f,\lambda)
 +\frac{1}{n+2}\int J\,d\mu.
\tag{5}
\]

For every contributing pair, `s<t(x)` and `|x-y|<s`, so
\(B(x,t(x))\subset B(y,2t(x))\).  The **same selected strict witness**
therefore proves \(t(x)\le\ell(y)\), and hence
\(0\le J(y)\le\ell(y)^2/2\).  Discarding the negative part in (5) gives
(4), including its factor \(1/[2(n+2)]\).  A merely approximate maximizing
radius, a non-strict equality, or a radius that is not known to witness the
whole interval `0<s<t(x)` cannot replace this step.

## Conditional rational accumulator

For an atomic positive-Laplacian certificate, or for a finite measurable
partition on which one has independently proved rational upper radii
\(\ell(y)\le\widehat\ell_j\le L\) on each part, (4) permits the
checkable charge

\[
 \frac{1}{2(n+2)}\sum_j q_j\widehat\ell_j^2,
\tag{6}
\]

where `q_j` is the exact \(\mu^+\)-mass at a certified atom or in the
certified part.  The certificate must state the strict threshold `lambda`,
the `t`-denominator in (3), the localization proof producing every
\(\widehat\ell_j\), and why these parts cover \(\mu^+\)-almost all of the
mass.  Rational arithmetic checks (6) once those facts are supplied; it
does not establish them from sampled centers, a finite list of candidate
radii, or arbitrary positive weights.

## Refuse when

- the threshold changes with the radius or the claimed `L` is not computed
  from the same fixed `lambda` and total mass;
- a `2t` capture ball is paired with the denominator for a `2t` ball;
- the proposed radius is not a strict witness, or the interval
  `0<s<t(x)` has not been justified from that witness;
- the R303 plane-supported hypotheses are used for an arbitrary
  full-dimensional measure, or the R304 theorem is used for a singular input;
- a proposed local-radius ledger has no external proof that its radii are
  upper bounds for (3) on the positive-Laplacian mass.

## Verification status

The [rational ledger tool](local-laplacian-rational-accumulator.md) checks the arithmetic in the conditional charge once the external premises have been supplied.


The source basis was independently audited at pinned R303 revision `510d649`
and R304 revision `e04ebb4`.  Their two source checkers were replayed.  The
common-radius checker completed 40 exact projected-ball moment identities and
the interval-envelope calibration \(35/32\).  The witness-local checker
completed 275 exact signed-kernel identities and its separated-tent
local/global charges.  These are consistency checks for the displayed
identities and examples, not a numerical proof beyond the stated hypotheses.
