# Coordinate-root character support and Gale ranks

This is an exact finite arithmetic interface to the character-rank and Gale
bookkeeping in the cited source.  Supply an ambient coordinate count `m`, a
complete-intersection dimension `d`, a root order `n`, and a character as a
length-`m` integer vector modulo `n`.  The checker normalizes the vector,
requires its sum to vanish modulo `n`, and sets `s` to the number of nonzero
coordinates.

For a nontrivial character, Proposition 5.6 gives

\[
\dim W_{P,b}=\binom{s-2}{d},
\]

with value zero when \(s-2<d\).  This interface accepts only the nonzero
support range \(s\ge d+2\), where projection to the support is available.  It
also reports the projected Gale complementary dimension

\[
h=s-d-2.
\]

When `s = m`, Theorem 6.1 applies to the full-support character and gives a
perfect Gale tensor, so the reported full pairing rank is the same binomial
rank.  For proper support, the checker deliberately does **not** assert that
the ambient pair of character spaces has a perfect pairing: Proposition 6.2
instead uses the projected support and a correspondence to supply that one
character summand.

Run the finite certificate checker with:

```sh
python3 scripts/check_gale_character_support.py \
  examples/gale-character-full-support-positive.json
```

All operations are integer reductions and `math.comb`; no numerical rank
calculation or Hodge recognition is performed.

## Scope boundary

The caller must separately establish that its `P` lies in the source's
coordinate-general locus \(U_{d,m}\), that the supplied vector is the actual
deck character, and that its geometric spaces and correspondence are those in
the source.  This checker neither constructs the cover, verifies smoothness,
nor proves a Hodge or algebraic-cycle conclusion.  It is distinct from the
normalized-cobar screen: it checks finite support/rank data for coordinate-root
covers, not cobar weights or differential sparsity.

## Locally checked source copy

- *Abelian Covers, Gale Correspondences, and the Hodge Conjecture for Powers*,
  physical pp. 35--38, Proposition 5.6, Theorem 6.1, and Proposition 6.2.
  Local current PDF SHA-256:
  `3467c8077855a568ec75b4f4c025fa50024cc9944df46346c57fe499fae6c8e8`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf).
