# Positive transfer, parity, and clock interfaces

These three conditional interfaces have a common finite spectral core, but are
not interchangeable.  A positive transfer operator, a parity involution, and a
lazy Markov clock each carry different premises.

## 1. Positive trace tails and square-box doubling

For the compact, self-adjoint, positive semidefinite row-transfer operator of
the stated periodic O(4) model, write its eigenvalues as
`lambda_1 > lambda_2 >= ... >= 0`, and set
`s_n = sum_{i>=2}(lambda_i/lambda_1)^n`.  Closing the time direction gives
`Z(n,w)=Tr(K_w^n)`, hence

\[
p(n,w)=2\log Z(n,w)-\log Z(2n,w),\qquad
e^{-p(n,w)}=\sum_i t_i^2.
\]

The source proves `s_n <= exp(p(n,w))-1`; when `p(n,w)<=1/4`, it proves
`(lambda_2/lambda_1)^n <= 2p(n,w)` and
`p(2n,w)<=4p(n,w)^2`.  Together with the exact two-direction rectangle
identity, its *model-specific* square defect obeys the quoted doubling route
from `Delta(n)<=2^-10` to transfer-ratio and local-observable gap bounds.

`scripts/certify_positive_transfer_tail.py` is a finite, rational diagnostic.
It checks a deliberately stronger exact gate `s_n<=1/4`, avoiding a numerical
logarithm, and emits the source consequences justified by
`log(1+x)>=x/(1+x)`.  It does **not** certify a trace-class operator from a
finite eigenvalue list, a rectangle identity, a thermodynamic limit, or an
infinite-volume mass gap.

Source: OpenAI, *Sharp mass bounds for the two-dimensional O(4) model*,
SHA-256 `e87f407df77777cadabcce10347533a68e7744be365ecd40c9602acc1129baac`
(102 PDF pages), physical pp. 9--12, Lemma 2.1 and Proposition 2.2.

## 2. Parity detector from a positive transfer cone

For the different O(4) Wilson/OS construction, the source uses a strictly
positive row kernel, nonnegative spectral support, and commuting component
reflections.  Its odd first excitation has a bounded sign detector `F`, while
the centered even sector is bounded by the square of the odd transfer ratio.
Under those premises the cylinder correlation satisfies

\[
 \omega(F(F\circ\vartheta^n))\geq {\tau\over1+\tau}\tau^n.
\]

`scripts/certify_parity_transfer_detector.py` checks an explicitly supplied
*finite rational matrix* and a finite list of time indices: exact symmetry,
positive entries, positive semidefiniteness, a commuting reflection, supplied
positive ground vector and odd eigenvector, and the displayed detector lower
bound.  This is a finite witness checker, not a proof of the source's
even-sector spectral bound, its Edwards--Sokal visibility comparison, or a
plane limit.  Do not apply it merely because a reversible Markov kernel has a
negative or parity-labelled eigenvalue: the source relies on a positive cone
and nonnegative transfer spectrum.

Source: OpenAI, *Exact mass asymptotics for the two-dimensional O(4) lattice
model*, SHA-256
`4eb3ab28f756532217d79b66690587de12f732cf71286ede8011f5397994a14c`
(109 PDF pages), physical pp. 10--12, Proposition 2.3 and Lemmas 2.4--2.5.

## 3. Shifted-Poisson to lazy-binomial clocks

The bounded-array clock lemma is a separate asymptotic transfer.  Given a
common bound, a fixed `q in (0,1)`, `M_n -> infinity`, and convergence for
every *fixed real* Poisson shift, it transfers to the binomial lazy clock.
Its proof fixes one finite signed Gaussian-translate approximation before it
tests any array.  This signed approximation is not positivity, and this lemma
does not give a spectral gap or mixing estimate.  Use
[the shifted-Poisson interface](openai_shifted_poisson_clock.md) for the full
contract.

Source: OpenAI, *Cutoff throughout the high-temperature
Sherrington--Kirkpatrick phase*, SHA-256
`d99d391c8c3ed79f0dc70c9db4135300006e83dc4e09f9f3d7c5f71cda6230d5`
(158 PDF pages), physical p. 10 and Appendix I, pp. 154--156, Lemma 2.3.

## Deliberate non-transfer

*Critical mixing in the Sherrington--Kirkpatrick model* (SHA-256
`3ac6296cc238bae9bab78ede1147cf4cf465d69e3fbe17c192f0f9059a9ff8a6`,
190 PDF pages) uses finite-cube localization identities, support profiles, and
spectral-cap inductions (physical pp. 7--9, 104, 120, 138).  It does not supply
a portable finite transfer-matrix, cone, or clock certificate beyond the
separate already-scoped SK interfaces.  In particular, a finite covariance or
cap calculation is not an all-environment critical mixing proof.
