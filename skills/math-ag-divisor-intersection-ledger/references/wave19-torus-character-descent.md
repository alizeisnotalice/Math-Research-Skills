# Finite torus-character and product-descent ledger

This is a finite integer-lattice interface, distilled from four connected
OpenAI Family 068 manuscripts.  It accepts a caller-supplied torus character
lattice, a finite section-weight table at one degree, a linearization shift per
degree, and characters of factors proposed for a product.  It checks only

\[
  \chi_{\mathrm{adjusted}}=\chi_{\mathrm{section}}+m\chi_{\mathrm{shift}}
  \quad\text{and}\quad
  \chi_{\mathrm{product}}=\sum_j\chi_j.
\]

Run the exact-integer checker with

```bash
python3 scripts/torus_section_character_ledger.py examples/wave19-torus-character-descent-positive.json
python3 scripts/torus_section_character_ledger.py examples/wave19-torus-character-descent-rejected.json
```

The first ledger has an invariant weight and a trivial product character.  The
second is deliberately rejected: degree-three weights `-3,...,3`, shifted by
three times the character `2`, become `3,...,9`, and its displayed product
character is `1`.

The source statements are accepted under their stated hypotheses.  The local
PDF copies were hash-checked against the Wave 15 inventory before this
distillation.

* *Cohomological transfer and equivariant anticanonical sections*, physical
  pp. 2, 8--9; SHA-256
  `6e231fa726d0f6b62052823b6f57488108d352d56c326c3aad1cd59a126fc53c`.
  It distinguishes a natural linearization from a character-shifted one and
  maintains the character in the three-index relation for invariant sections.
* *Invariant anticanonical indices and conversion of twisted differentials*,
  physical pp. 1--2, 7--8; SHA-256
  `c40b47629aa1aa95cbb7b6f5d4bd9d4b14ef61616326923c36a17e1f4759599f`.
  It identifies the invariant index as the zero-character coefficient and
  records why the natural linearization is essential.
* *Anticanonical nonvanishing from smooth semipositivity*, physical pp. 25--26;
  SHA-256 `ff5a08aaa3d9ad2315fa2e8afac88e60f1764b27b17609ee321a4a3d0e14b796`.
  Its final product section is invariant before geometric descent through a
  finite cover.
* *Bounded anticanonical metrics on klt pairs and torus quotients*, physical
  pp. 17--18; SHA-256
  `2420934378c18da636bae46c45903c4029b88121cebe88a8402117e148838d64`.
  It descends finite-slice-invariant weights and gives the shifted
  linearization warning on \(\mathbb P^1\).

The checker does **not** construct a group action, prove that listed weights
are cohomological weights, average a compact group, construct a quotient,
check semipositivity/klt/rank/ratio-field hypotheses, or prove that an
invariant section geometrically descends.  A failed finite witness is only a
failure of this supplied ledger, not a general non-descent theorem.
