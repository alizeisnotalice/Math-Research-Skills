# High-dimensional strong-type ball comparison

Let \(\mathcal B_*\) be the centred Hardy--Littlewood maximal operator over
Euclidean balls in \(\mathbb R^d\), normalized by ball volume, and let
\(\mathcal G_*^\sigma\) be the Gaussian maximal operator whose kernel at
scale \(t\) has coordinate variance \(\sigma^2t^2\). The subscript \(*\) on a difference takes the supremum over \(t>0\) of the absolute difference at the same scale. Ciccone–Wróbel prove
that, for every fixed \(1<p<\infty\),
\[
 \bigl\|(\mathcal B-\mathcal G^{1/\sqrt{d+2}})_*\bigr\|_{L^p(\mathbb R^d)
 \to L^p(\mathbb R^d)}\leq C_p d^{-\alpha_p}.
\]
Consequently \(\|\mathcal B_*\|_{L^p(\mathbb R^d)\to L^p(\mathbb R^d)}\)
has the same limit \(\lambda(p)\) as the Gaussian maximal norm as
\(d\to\infty\).  This is Corollary 1.2, obtained from Theorem 1.1 by taking
the normalized indicator of the Euclidean ball, which is radial and log-concave and
has covariance \(I_d/(d+2)\).  The theorem's proof is short only after
the substantive spherical-average comparison: archive pp. 11--14 prove
Theorem 1.5 (via Proposition 3.1 and the multiplier transference theorem),
and p. 14, Section 4.1 deduces Theorem 1.1 and the ball corollary.

## Applicability gate

Use this source only when all of the following are the requested conclusion.

- The operator is the **centred, volume-normalized Euclidean-ball** maximal
  operator on Lebesgue \(L^p(\mathbb R^d)\).
- \(p\) is fixed in \((1,\infty)\), and the assertion is an asymptotic one as
  \(d\to\infty\); the displayed decay has unspecified positive constants
  \(C_p,\alpha_p\).
- For the general comparison before the ball specialization, the density must
  be radial, log-concave, a probability density, and isotropic with the stated
  variance normalization.  Replacing it by an arbitrary symmetric
  log-concave density is not licensed: the paper gives a cube counterexample
  immediately after the proof mechanism (archive p. 14, Remark 3.4).

## Boundary

This is a strong \(L^p\) operator-norm comparison.  It gives neither a finite-
dimension exact constant nor any weak-\((1,1)\) estimate.  The paper also
studies spherical maximal averages, but those results must not be read as a
Euclidean-ball Lebesgue weak-endpoint result.

## Source and version disposition

The checked local artifact has 27 physical pages and SHA-256
`a2ca99777c151286c4c7a4d8cd25288b71e12a6cabcbd747b6d00876365349af`.
Its title, authors, theorem numbering, and proof structure match the
authoritative preprint record, Ciccone–Wróbel,
[*High-dimensional limits and extremizers for maximal functions associated
with log-concave densities*](https://arxiv.org/abs/2607.06041v1), posted 7 July
2026.  This is a preprint; no journal version is asserted here.  The theorem statement and the operative proof pages in the local PDF were
checked against arXiv v1 on 1 December 2026.
