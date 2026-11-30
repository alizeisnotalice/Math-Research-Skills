# Exact finite restriction of a Hodge tensor

This is a finite-dimensional rational replay of the displayed identity in
Lemma 9.1 of the Kuga--Satake source below.  It is also the bookkeeping
interface used when the Abelian-covers source transports admissible character
projectors and Hodge isomorphisms through algebraic degree-one operations.

## Supplied finite certificate

Fix bases and supply matrices over `Q` for

\[
i:W_T\longrightarrow W_U,\qquad p:W_U\longrightarrow W_T,
\qquad E_U:W_U\longrightarrow W_U^\vee,
\qquad E_T:W_T\longrightarrow W_T^\vee,
\]

together with each requested ambient endomorphism `J`.  The checker first
requires \(pi=I\), forms

\[
b=E_T^{-1}i^\vee E_U,
\]

and then uses tensor coordinates
\(\iota_{J,E}=J(E^{-1})^{\mathsf T}\) to verify exactly

\[
p\,\iota_{J,E_U}\,b^{\mathsf T}
 = (pJi)(E_T^{-1})^{\mathsf T}
 =\iota_{pJi,E_T}.
\]

Run it with:

```sh
python3 scripts/check_hodge_tensor_restriction.py \
  examples/kuga-satake-tensor-restriction-positive.json
```

All coefficients are parsed as `fractions.Fraction`; there is no floating
point arithmetic.  An optional `asserted_second_slot_map` must equal the
computed \(b\), which catches a wrongly normalized correspondence before the
identity is replayed.

## Scope boundary

The JSON certificate records only the finite linear-algebra conclusion.
The caller must separately establish that `i`, `p`, `E_U`, `E_T`, and `J` are
the stated rational Hodge maps/polarizations, and must separately supply the
algebraic correspondences.  In particular, this checker neither recognizes a
Hodge class nor proves a correspondence algebraic.  The source's quadratic
locus, exact period, and source-tensor hypotheses are not machine checked.

## Locally checked source copies

- *Algebraic Kuga--Satake Correspondences and Hodge Conjectures on a K3
  Quadratic Locus*, physical pp. 59--61, Lemma 9.1 and Propositions 9.2--9.4.
  Local current PDF SHA-256:
  `c9fde2b758f255059c3aa153c73971330b18ed67ddd24d3272a1c793cc16dffd`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf).
- *Abelian Covers, Gale Correspondences, and the Hodge Conjecture for Powers*,
  physical p. 31, Lemma 4.14 and the proof of Proposition 4.2 / Theorem 1.1.
  Local current PDF SHA-256:
  `3467c8077855a568ec75b4f4c025fa50024cc9944df46346c57fe499fae6c8e8`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf).
