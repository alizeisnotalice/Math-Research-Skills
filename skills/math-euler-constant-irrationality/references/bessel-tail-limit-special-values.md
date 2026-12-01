# R91 Bessel tail-limit special values: a narrow audit note

## Pinned material and replay

This note audits only the R91 assertion in the pinned revision
`937d24a79b059287295909cba6c4d01137e1ec5d` (2026-12-01).  The relevant
Git blobs are the proof `12002834fc96915674b37f17a158f9d1680d8f9c`, the
validator `cd5b11e8edb3988fe08393dc4ff4b8077721da1c`, and its committed
output `4437c492c6c190bd65127918d0b56e7cf14a1063`.

The original validator was replayed with the requested supplied virtualenv
Python in no-bytecode mode: `python -B bessel_special_values.py | cmp -
bessel_special_values.json`.
It exited successfully with byte-identical JSON output.  This is exact finite
checking of four coefficient/determinant instances (scales 1, 2, 3, 7;
through 65 even coefficients) and twelve rational Farey-cut instances.  It
does **not** certify the differential-Galois or E-function argument.

## Exact theorem scope

Put
\[
Y(x)=I_0(2x)=\sum_{k\geq0}\frac{x^{2k}}{(k!)^2},\qquad
U(x)=\sum_{k\geq0}\frac{H_kx^{2k}}{(k!)^2},\qquad R(x)=U(x)/Y(x).
\]
The asserted theorem concerns every *finite* list of pairwise distinct
**positive algebraic** numbers \(c_1,\ldots,c_s\): the \(3s\) values
\(Y(c_i),\theta Y(c_i),R(c_i)\) are claimed algebraically independent over
\(\overline{\mathbb Q}\).  Positivity is material: it gives \(Y(c_i)>0\), so
division by \(Y(c_i)\) at the specialization is legitimate.  The argument
does not state a result for arbitrary complex or nonpositive algebraic scales.

For dyadic centers only, \(m=2^h\) with \(h\geq1\), this yields algebraic
independence of the finite subfamilies of
\[
 L_h=(h+1)R(2^h)-hR(2^{h+1}).
\]
The row-rank observation is elementary: in a finite selection, eliminate the
largest scale successively.  Hence each \(L_h\) is transcendental.

The Bessel identity used here gives
\[
 L_h=\gamma+(h+1)r(2^h)-h r(2^{h+1}),\qquad
 r(z)=K_0(2z)/I_0(2z).
\]
This does **not** imply any arithmetic assertion about \(\gamma\), nor its
independence from the \(L_h\), nor a uniform effective separation as
\(h\to\infty\).  A transcendental sequence can converge to a rational
number.

## Finite Farey use

For fixed \(h\) and denominator budget \(Q\), the prior rational tail bounds
enclose every sufficiently late rational truncation and their limit \(L_h\)
in an interval shrinking to \(L_h\).  Since a transcendental \(L_h\) is not
one of the finitely many rationals of reduced denominator at most \(Q\) in a
compact neighbourhood, some interval excludes them all.  The exact Farey
comparison therefore terminates.  This is a pointwise-in-\((h,Q)\) conclusion;
it supplies neither a common cutoff nor a common denominator bound across
infinitely many centers.

## Differential-Galois premise: checked reduction and remaining exposition

The proof writes, at scale \(c\),
\[
 \theta y=p,\quad \theta p=4c^2x^2y,\quad
 \theta u=v,\quad \theta v=4c^2x^2u+2p,
 \quad y(v-y)-pu=-1.
\]
The coefficient identities and determinant have finite exact checks in the
replayed validator.  The functions are E-functions, and \(x=1\) is a
nonzero ordinary point of the displayed first-order system.  Thus, *if* the
functional transcendence degree is \(3s\), the standard
Siegel--Shidlovskii specialization theorem applies exactly as claimed:

* F. Beukers, [A refined version of the Siegel--Shidlovskii theorem](https://annals.math.princeton.edu/2006/163-1/p08), *Annals of Mathematics* **163** (2006), 369--379, Theorem 1.1, DOI [10.4007/annals.2006.163.369](https://doi.org/10.4007/annals.2006.163.369).

The compressed premise to expand is the multiscale direct-product lemma.  A
concise rigorous route from the stated published inputs is:

1. After the constant rescaling from the ordinary Bessel equation, the
   order-zero modified Bessel module at scale \(c\) has differential Galois
   group \(\mathrm{SL}_2(\mathbb C)\).  The non-Liouvillian Bessel case and
   the \(\mathrm{SL}_2\) conclusion are the standard single-scale input; see
   J. J. Kovacic, [An algorithm for solving second order linear homogeneous
   differential equations](https://doi.org/10.1016/S0747-7171(86)80010-4),
   *J. Symbolic Computation* **2** (1986), 3--43, and M. F. Singer,
   [Introduction to the Galois Theory of Linear Differential Equations,
   Example 1.3.32](https://singer.math.ncsu.edu/papers/LMSlectures.pdf).
2. Inductively, a proper subdirect product of the previously obtained product
   and a new \(\mathrm{SL}_2\) has, by Goursat, a common nontrivial simple
   quotient.  Passing to \(\mathrm{PSL}_2\), commuting normal images force
   that quotient to factor through one earlier coordinate.  Since every
   algebraic automorphism of \(\mathrm{PSL}_2(\mathbb C)\) is inner, the two
   symmetric-square differential modules would be rationally gauge-equivalent.
3. Such a gauge cannot exist for distinct positive scales.  On the positive
   real ray, the maximum exponential rate in the symmetric square is \(4c\):
   it is attained by the square of the growing solution, while all products
   of growing/decaying solutions and their derivatives have at most that
   rate up to polynomial factors.  A rational gauge and its inverse preserve
   this rate.  The needed asymptotics for \(I_0,K_0\) and derivatives are in
   [DLMF §10.40](https://dlmf.nist.gov/10.40).

Steps 2--3 are the unexpanded proof obligation in R91, not something checked
by the Python replay.  In particular, a final write-up should explicitly
state the differential-module consequence of the Goursat quotient and why
the symmetric-square intertwiner is a rational gauge.  With that lemma
spelled out, adjoining \(\log x\) is harmless: a product of
\(\mathrm{SL}_2\)'s has no nontrivial additive quotient, and over
\(\mathbb C(x,\log x)\) the Bessel identity gives an invertible change of
variables.  The determinant identities give the matching upper bound
\(3s\), after which the specialization step above is valid.

Mahler's [Applications of a theorem by A. B. Shidlovski](https://doi.org/10.1098/rspa.1968.0111), *Proc. Roy. Soc. A* **305** (1968), 149--173, is useful
historical/single-order E-function background, but is not a citation that by
itself supplies the asserted multiscale direct-product lemma.
