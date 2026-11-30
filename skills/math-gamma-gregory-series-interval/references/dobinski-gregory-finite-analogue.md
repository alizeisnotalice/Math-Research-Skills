# Dobiński/Gregory finite-analogue recurrence

This is a narrow executable extraction from Toshiki Matsusaka, Taichi
Miyazaki, and Shunta Yara, *On finite analogues of Dobiński's formula and of
Euler's constant via Gregory polynomials*, arXiv:2604.01578v1, 2 April 2026,
local PDF pp. 1--3, Theorem 1.2.  The checked local file has SHA-256
`b8766f9be74d0a25c80b04e382449902c83a2c7f60641d746cb4974fd97fc6a4` and
14 physical pages.  An accepted-journal notice was located, but no final
paginated version was used: this component is pinned to the cited preprint.

For an integer \(r\geq1\), the theorem defines integer coefficients through

\[
b_{r,j}(n)=\delta_{j,n}\quad(0\leq n\leq r-1),\qquad
b_{r,j}(n+r)=\sum_{k=0}^{n}{n\choose k}b_{r,j}(k),
\]

for \(0\leq j<r\).  It expresses
\(D_r(n)=\sum_{k\geq0}k^n/(k!)^r\) as
\(\sum_{j=0}^{r-1}b_{r,j}(n)D_r(j)\).  The bundled script performs only the
integer recurrence and verifies every produced row against it.  With
`--rank 2 --through 9 --self-test`, it independently checks the source prefix

\[
(1,0),(0,1),(1,0),(1,1),(2,2),(5,4),(13,10),(36,29),(109,90),(359,295).
\]

The paper's real Euler-constant display is a Gregory-coefficient identity,
but its main finite objects and Theorem 1.1 are in
\(\mathcal A=(\prod_p\mathbb Z/p\mathbb Z)/(\bigoplus_p\mathbb Z/p\mathbb Z)\).
The source explicitly leaves the relevant nonzero and irrationality-type
questions open.  Therefore these coefficient rows must not be treated as
real rational approximants to \(\gamma\), a real remainder bound, or an
integer-linear-form irrationality certificate.

The local proof's relevant dependencies are the finite-multiple-zeta and
finite-gamma framework, Gregory-polynomial identities, and Fermat-quotient
finite logarithms.  They are prerequisites for the source's ambient
finite-ring identities, not runtime dependencies of this finite integer
recurrence.  Runtime requires Python's standard library only.
