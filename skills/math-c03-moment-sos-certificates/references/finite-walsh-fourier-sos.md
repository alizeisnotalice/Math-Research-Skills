# Exact finite Walsh--Fourier square certificates

## Checked source and its boundary

The archived input has SHA-256
`296ad388648fff6fb9ff43fc458e315ce5c8e6f17e3d32b3850e5bda737ed941`.
It is the 10-page preprint *Lower Bounds of Functions on Finite Abelian
Groups*, Yang--Ye--Zhi, arXiv:2302.02188v1 (4 February 2023).  The local
reading covered physical pp. 2--6: the finite-group Fourier setup and FSOS
definition (pp. 2--3), the exact lower-bound/Gram equivalence (Lemma 3.1 and
Lemma 3.2 on p. 4), and the residual/eigenvalue estimate (Theorem 3.5 on
pp. 5--6).  The bibliographic record is a published COCOON 2023 chapter,
*Computing and Combinatorics*, LNCS 14465, pp. 157--170, DOI
[10.1007/978-3-031-49193-1_12](https://doi.org/10.1007/978-3-031-49193-1_12).
The local 10-page object is the preprint, not the 14-page version of record;
only title, authors, venue and cited page range are used from the published
record here.

This component deliberately does **not** reimplement the paper's numerical
SDP, approximate support selection, rounding, or Theorem 3.5's lower bound
from a residual and a numerically obtained least eigenvalue.  A decimal SDP
output is not an exact witness.  It accepts instead the narrow special case
in which the supplied data prove the FSOS identity directly.

## Certificate contract

The group is exactly \(G=(\mathbb Z/2\mathbb Z)^n\).  Encode both a group
point and a character by an integer in \(0,\ldots,2^n-1\), with

\[
 \chi_s(x)=(-1)^{\operatorname{popcount}(s\mathbin{\&}x)}.
\]

The JSON input supplies exact rational sparse coefficients for
\(f=\sum_s\widehat f(s)\chi_s\), a rational `lower_bound` \(L\), and
positive rational weights \(w_i\) with sparse real Walsh polynomials
\(q_i=\sum_s a_{i,s}\chi_s\).  The checker reconstructs all coefficients
of

\[
 L+\sum_i w_iq_i^2,
 \qquad
 [\chi_s](q_i^2)=\sum_{u\mathbin{\mathtt{xor}}v=s}a_{i,u}a_{i,v},
\]

and compares them with every supplied coefficient, including implicit zeros.
It then evaluates the same identity at every group point with `Fraction`
arithmetic.

## Why a passing result is rigorous

For a passing input, coefficient equality gives
\(f-L=\sum_iw_iq_i^2\) as functions on the finite Walsh group.  Since every
`weight` is strictly positive and every \(q_i(x)\) is real, the right side is
nonnegative at every \(x\).  Thus the reported conclusion
\(f(x)\ge L\) holds for every group point.  In Gram language, each term
contributes \(w_i a_i a_i^T\succeq0\), and the supplied weighted factors are
an exact PSD factorization rather than an asserted floating-point eigenvalue.

The checker is not a search or optimization routine.  It neither proves a
lower bound for an unprovided function nor extends to \(C_m^n\) for \(m>2\),
complex characters, arbitrary finite abelian groups, or a rounded numerical
Gram matrix.

## Relation to the installed C03 routes

The existing `certify_polya_simplex.py` route checks signs of a homogeneous
polynomial expansion on a simplex; the biquadratic and structured-PSD routes
check different real polynomial or matrix hypotheses.  None accepts a finite
Walsh character table and verifies XOR Fourier convolution.  This component
therefore shares the exact-certificate discipline but has a disjoint input
domain and does not broaden any existing C03 conclusion.
