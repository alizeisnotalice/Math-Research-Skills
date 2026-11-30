# exact finite transport witnesses

**Sources.** *A universal group of type F∞*, physical pp. 4--7,
Proposition 4.1; *An integral counterexample to Gersten's conjecture*,
physical pp. 4--5, Lemmas 2.1--2.2; and *An integral degree-three Gersten
counterexample*, physical pp. 5--8, Lemma 4.2.

## What the executable checks

`scripts/finite_transfer_witness.py` implements three exact finite tests.

1. `--envelope` builds the source's maps
   \(j_E(g)=(I-E)\otimes1+E\otimes g\) for two orthogonal diagonal
   idempotents in \(M_3(\mathbb F_2)\otimes\mathbb F_2[C_3]\). It checks
   homomorphism, commuting-image, and same-element orthogonal-sum identities
   by exhaustive group-ring multiplication. This is a finite faithful-model
   sanity check for the identities in Proposition 4.1 only.
2. `--coefficient FILE` checks a submitted pair of matrices
   \(A\xrightarrow{i}C\xrightarrow{d}B\) over \(\mathbb F_\ell\):
   `d*i=0`, `i` is injective, `d` is surjective, and
   \(\ker d=\operatorname{im}i\). It models finite linear algebra of the
   coefficient exact sequence; it never identifies these vector spaces with
   K-groups on its own.
3. `--norm FILE` checks the arithmetic gate
   \(v_L(N_{E/L}u)=[k_E:k_L]v_E(u)\pmod\ell\) for submitted integer witness
   data. It requires every competing residue degree to vanish modulo the
   prime and a nonzero distinguished norm valuation. It does not compute a
   field norm or prove transfer compatibility.

The first and third tests concern finite identities used by the cited
manuscripts; the middle test is a reusable exact-sequence presentation check
motivated by the coefficient sequence. None proves a paper's global
construction, convergence claim, or nonvanishing theorem.

## Input files

For a coefficient presentation:

```json
{"prime": 5, "injection": [[1], [0]], "boundary": [[0, 1]]}
```

Rows represent the target of each matrix. For a norm-congruence gate:

```json
{"prime": 5, "contributors": [{"residue_degree": 5, "valuation": 2}], "distinguished_norm_valuation": 1}
```

Run `python3 scripts/finite_transfer_witness.py --self-test` for bundled
positive and rejection checks. Preserve source-specific ring, field,
coefficient, residue, norm, and localization hypotheses outside this script.

## Fixed sources

- Physical pp. 4--7 of *A universal group of type F∞*, Lemma 3.1 and
  Proposition 4.1, SHA-256
  `67e7907dc8afc00512ff80ba196072860e0d237e5703d9f013af4dbfde835733`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-universal-group-of-type-F-infinity-September-23-2026/paper.pdf)
- Physical pp. 4--5 of *An integral counterexample to Gersten's conjecture*,
  Lemmas 2.1--2.2, SHA-256
  `c2fa194c832cce8cadb81dd45dfc1910bd385a1aa6456cdcac48315edbe04d61`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026.pdf)
- Physical pp. 5--8 of *An integral degree-three Gersten counterexample*,
  Proposition 3.1 and Lemma 4.2, SHA-256
  `c411abf2a5b4f0dd47ce13d1d22c79eca53abbcf1097c0b9e195ddf8b7856f7c`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/paper.pdf)
