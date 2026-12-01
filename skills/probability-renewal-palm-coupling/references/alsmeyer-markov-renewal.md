# Alsmeyer (1997): Markov-renewal applicability contract

This note is a **conditional route**, not an accepted general queueing or
renewal interface.  Apply it only after the proposed model is explicitly
identified with the Markov random walk (MRW) in the cited source and every
gate below is checked.  In particular, it does not turn an arbitrary renewal
input, an age-augmented stationary-ergodic input, or a path coupling into a
Markov-renewal theorem.

## Source and version boundary

Gerold Alsmeyer, *The Markov Renewal Theorem and Related Results*, *Markov
Processes and Related Fields* **3** (1997), 103--127.  The author’s official
[publication list](https://www.uni-muenster.de/Stochastik/en/alsmeyer/Publications/)
gives that bibliographic record and links the 22-page
[author-hosted PDF](https://www.uni-muenster.de/Stochastik/alsmeyer/Publikationen/MRTheorem2.pdf).

The frozen local input is the 22-physical-page author manuscript
`Alsmeyer_1997_Markov_Renewal_Theorem_Related_Results_author_manuscript.pdf`,
SHA-256
`18ba5fdd197d4a007d7b4f50b4f4570f7a169fdf2e12682c19dd89d708e326cd`.
Its title, author, pagination, Theorems 1--2, and displayed source locations
agree with the author-hosted PDF.  This supports an **author-copy/official
author-hosted statement mapping** and the journal citation; it is not a
page-by-page equivalence claim for a publisher version of record, and no DOI
has been established here.

Locators in the author-hosted copy: setup and arithmetic convention, physical
pp. 3--4, (2.8); Theorem 1, p. 5, (3.1)--(3.4); Theorem 2, pp. 7--8;
the source’s internal reductions, pp. 8--10 and Appendix pp. 19--20.

## Intake: identify the exact MRW

Supply a countably generated measurable state space `(S, S)`, a temporally
homogeneous Markov chain `(M_n,X_n)` on `S × R`, and its MRW

`S_n = X_0 + ... + X_n`.

The source writes the transition through a kernel `P(x, A × B)` and requires
that, conditional on the whole modulating path, the increments have the
specified transition-pair kernel.  State this kernel rather than merely
asserting that a queue or renewal process is “Markov-modulated.”  The source
uses `P_{x,y}` for `(M_0,X_0)=(x,y)` and abbreviates `P_x=P_{x,0}`.  A proposed
application must therefore say which start it controls; Theorem 1 concludes
for `xi`-almost every deterministic `x` under `P_x`, not uniformly for all
states and not automatically for an arbitrary initial distribution.  An
initial-mixture conclusion needs its own integration/dominance argument.

Before calling the theorem, check all of the following.

1. **Driver and stationary measure.** `(M_n)` is Harris recurrent and has the
   stated stationary (possibly sigma-finite) measure `xi`.  Positive
   recurrence is not an interchangeable substitute unless the required
   stationary probability and normalization have actually been fixed.
2. **Drift.** With `mu(x)=E(X_1 | M_0=x)`, the source requires
   `mu = integral mu(x) xi(dx)` in `(0, infinity]`.  Do not replace this by a
   drift calculated under an unrelated initial law.
3. **MRW nonarithmeticity.** This is the source’s modulated condition: there
   is no `d>0` and measurable shift `gamma:S -> [0,d)` for which
   `X_1 in gamma(M_0)-gamma(M_1)+d Z` almost surely under `xi ⊗ P`.
   A scalar marginal “nonlattice” test does not by itself check this
   shift-function condition.
4. **The observable.** The renewal convolution uses a measurable
   `g:S × R -> R` for which `g(x, .)` is Lebesgue-a.e. continuous for
   `xi`-a.e. `x` and, for some `rho>0`,

   `integral_S sum_{n in Z} sup_{n rho <= y < (n+1)rho}|g(x,y)| xi(dx) < infinity`.

   This is the source’s direct-Riemann-integrability-type role: it controls
   the space/translation sum, not merely `g in L^1(xi ⊗ Lebesgue)`.

Theorem 1 then gives the renewal-convolution limit for
`g * U_x(t) = E_x[sum_{n>=0} g(M_n,t-S_n)]`, for `xi`-a.e. `x`.  The familiar
set/interval consequence requires the stated finite-`xi` set and a finite
interval.  It is a renewal-measure asymptotic, not a total-variation bound,
stationary-queue existence result, or an epoch-change identity.

## Arithmetic and auxiliary-strength boundary

Theorem 1’s stated intake is the modulated **nonarithmetic** condition above.
It does not ask the user to assume the proof’s stronger, auxiliary
“completely nonarithmetic” conditional-characteristic-function condition.
The paper obtains that stronger form after geometric sampling (and also
obtains strong aperiodicity for an auxiliary chain).  Consequently:

- do not demand “complete” nonarithmetic merely because it appears later in
  the proof;
- do not replace source nonarithmetic by ordinary nonlattice increments;
- if the proposed MRW is `d`-arithmetic, retain the source shift function and
  use the arithmetic formulation rather than importing the nonarithmetic
  limit unchanged.

## Theorem 2: ladder-route gate

Theorem 2 is a structural reduction, not a free convergence conclusion.  For
a MRW with Harris-recurrent driver and `E_xi X_1>0`, it gives the level-`a`
excursion-chain and ascending-ladder-process facts used in the source:

- the excursion chain is Harris; its positive recurrence is equivalent to
  that of the original driver, and compatible regular regeneration epochs
  can be chosen;
- the ladder driver is Harris, and becomes positive recurrent when the
  original driver is positive recurrent;
- the embedded ladder processes retain the appropriate lattice type (and the
  same shift function in the arithmetic case);
- the stated ladder-height and ladder-epoch finiteness equivalences have
  their exact `xi`/`xi*` hypotheses.

Thus an application that needs ladder heights must identify the level,
excursion coordinate, ladder epochs, and stationary measures before it can
invoke the reduction.  Theorem 2 does not remove Theorem 1’s observable or
nonarithmetic gates, and it does not show that a partially augmented queue
state is Harris recurrent.

## Finite-state checkable example

Let `S={0,1}`, let `M_n` be the irreducible chain with every transition
probability `1/2`, and, independently, set `X_n=1+E_n` with iid
`E_n~Exp(1)`.  Take `xi=(1/2,1/2)`.  Then the driver is positive Harris
recurrent, the conditional-increment kernel is explicit, the continuous
increment law makes the source’s shift-arithmetic condition fail, and
`mu=E_xi X_1=2`.  For `g(m,y)=1_{m=0} h(y)` with continuous compactly
supported `h`, both test-function conditions hold.  Therefore the displayed
Theorem-1 conclusion applies for both start states and has right-hand side
`(1/4) integral_R h(y) dy`.

This verifies an intake instance only.  It does not certify a transfer to a
queue, a rate, or any theorem not stated in the source.
