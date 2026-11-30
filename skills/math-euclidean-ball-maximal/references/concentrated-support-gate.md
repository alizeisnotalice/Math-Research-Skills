# Concentrated-support gate

This reference records a proved conditional branch from the Euclidean-ball
maximal project, Round 67 (2026-10-10), sections 1--3.  It is not a proof of a
general dimension-free weak-(1,1) inequality.

Let `Q` be a finite positive Radon measure on \(\mathbb R^n\), with mass
\(q>0\), supported in \(B(c,\rho)\).  For \(\alpha>0\), put
\[
r^n=\frac{q}{\alpha\omega_n}.
\]
Round 67 proves
\[
 \alpha\,|\{M_nQ>\alpha\}|\leq
 2q(1+\rho^2/r^2)^{n/2}.
\]
Consequently, if \(n\rho^2/r^2\leq\kappa\), then
\[
 \alpha\,|\{M_nQ>\alpha\}|\leq2e^{\kappa/2}q.
\]
The dimension-free specialization is \(\kappa=1\), giving \(2\sqrt e\,q\).

## Exact finite-support predicate

The script accepts a finite atomic `Q` and the normalized threshold
`alpha_omega_n = alpha * omega_n`.  This avoids treating \(\omega_n\) or
roots as rational.  Since all terms are nonnegative, its exact predicate
\[
n^n\rho^{2n}(\alpha\omega_n)^2\leq\kappa^nq^2
\]
is equivalent to \(n\rho^2/r^2\leq\kappa\).  Here \(\rho^2\) is computed
as the largest squared distance from the supplied cluster center to an atom.
Coordinates, masses, `alpha_omega_n`, and `kappa` are parsed as Python
`Fraction` values.

For a finite input an atom may lie exactly at the reported radius, so the
script checks containment in the *closed* ball.  This is still a valid gate:
apply the Round-67 statement with \(\rho+\varepsilon\), for every positive
\(\varepsilon\), and take the decreasing numerical bound to its limit.  This
explains why equality is accepted in the positive boundary fixture; it is not
a replacement of a strict support proof by floating-point tolerance.

The result only certifies this premise and reports the conditional analytic
bound.  It does not calculate a level-set volume, establish sharpness, or
turn a failed premise into a counterexample to any maximal inequality.

For a non-atomic or otherwise general Radon measure, the caller must first
supply a separate rigorous proof of `supp Q subset B(c,rho)` and verify the
same displayed inequality.  The finite-input script does not accept a claimed
support radius as a substitute for that proof.

## Exterior integral and units

Let \(R>\rho\) and \(y\) belong to the source support. Inversion at \(y\)
identifies the weighted exterior integral with the volume of a ball of
radius \(R/(R^2-|y-c|^2)\), giving
\[
 \int_{|x-c|>R}|x-y|^{-2n}\,dx
   =\frac{\omega_nR^n}{(R^2-|y-c|^2)^n}.
\]
On this exterior, write \(\nu=Q/q\). Each centered ball average divided
by \(\alpha\) is at most
\(\int (r/|x-y|)^n\,\nu(dy)\). Jensen bounds the square by the
average of \((r/|x-y|)^{2n}\). Integrating the exterior contribution
and paying for the full interior ball at \(R^2=r^2+\rho^2\) yields the
stated inequality. The threshold in the code is \(\alpha\omega_n\).
The equation \(r^n=q/(\alpha\omega_n)\) has units of length to the
power \(n\).
