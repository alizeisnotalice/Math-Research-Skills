# Finite entropy and protected-conditioning ledger

This is a finite interface distilled from four OpenAI manuscripts.  It is not a replacement for any of their limiting, ergodic, or mixing arguments.

## Interface

Represent the available finite object as a rational joint law of a selector and named coordinates.  Before using an entropy estimate after conditioning, record the selector event \(E\) and verify \(P(E)>0\), and test the explicitly claimed protected marginals under \(P(\cdot\mid E)\).  A claimed pairwise or proper-subcollection law does **not** imply that the full joint law is unchanged.

For a finite word \(W\), retain its exact rational mass function.  At a probability cutoff (\tau\), the direct split is

\[
 P(B)\le P\{P(W)<\tau\}+\#\{w:P(W=w)\ge\tau\}\,q,
\]

when every likely-word contribution is contained in a deterministic event of probability at most \(q\).  The entropy relaxation uses Markov on \(-\log_2 P(W)\):

\[
P\{P(W)<\tau\}\le H_2(W)/(-\log_2\tau).
\]

The second inequality can be substantially weaker than the directly computed atypical mass.  It is a finite inequality, not a proof that \(H(W_n)=o(n)\), that its right side tends to zero, or that a source-specific selected law exists.

`tools/finite_entropy_conditioning.py` checks this ledger with exact rational tables.  Its entropy endpoints use the L03 rational-log enclosure.  It leaves source-specific analytic bounds such as the exponential-moment estimate as an input `per_likely_word_bad_event_upper`; it does not certify that input from a floating-point exponential.

## What the four sources contribute

1. *Arithmetic classification and non-Pisot singularity for Bernoulli convolutions*, SHA-256 `d7c67b840e4422308a315ddebfa30f7eaddf8dde07affa3954afa84ac63034a2`, physical pp. 3--5 and 9--10.  For a fair binary prefix \(u\in\{0,1\}^n\), the source writes \(X_\lambda=s_u(\lambda)+\lambda^n Z\), with the tail law arising from the remaining independent bits.  It also turns finite prefix-neighbour counts into a finite covering/mass bound.  Here that supports keeping the prefix/selector and tail or geometric claim separate; the checker does not prove its algebraic-root realization or singularity criterion.
2. *Pointwise Multiple Ergodic Averages for Mixing Transformations*, SHA-256 `b9d8fcffac455475a2d846d1e28904f920e10b73dff498b718783023524f7d77`, physical pp. 7--8, Proposition 3.2.  Its selected joining is a probability law with prescribed one-slot marginals and functorial projections.  A finite table can only verify an asserted marginal identity, not construct the ultrafilter selected joining.
3. *Pointwise convergence of fourfold ergodic averages for mixing transformations*, SHA-256 `dbb86e1a3da44a8bcccb1b8ab6bd0b8083ebfbebd64c67f880db59f8ddbada7e`, physical pp. 14--16, Definition 5.1 and Proposition 5.3.  It explicitly distinguishes proper-group product laws preserved after a selected-length event from a three-group law that need not remain product.  The parity fixture is the finite analogue of that bookkeeping distinction only; it is not the proposition.
4. *Rokhlin's multiple-mixing problem for one transformation*, SHA-256 `45000cec6bcec95daede6af976803b7fc2ea995c5953cc2448ec48218db2b86d`, physical pp. 34--35, Lemma 6.3.  Its proof uses deterministic-word exponential estimates, a likely-word union bound, and \(H_n=o(n)\), explicitly without conditioning the character law on the word.  The finite entropy budget retains precisely that union-bound shape, while requiring the deterministic per-word event estimate as supplied evidence.

## Fixtures

```bash
python3 tools/finite_entropy_conditioning.py examples/finite-conditioned-law-parity.json --interval-terms 80
python3 tools/finite_entropy_conditioning.py examples/finite-word-entropy-budget.json --interval-terms 80
```

In the parity fixture, selection preserves every singleton and pair marginal but not the full three-coordinate distribution; the conditioned triple is therefore not product.  In the word fixture, the exact atypical mass is \(1/4\), while the entropy-Markov relaxation is recorded only as a closed interval.
