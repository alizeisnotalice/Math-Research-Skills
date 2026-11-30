# Finite Gibbs bridge for the 2026 perceptron manuscripts

This card records a shared, finite component of three scoped OpenAI manuscripts. It is deliberately narrower than their limiting-pressure theorems: it checks a **finite normalized Gibbs tilt** and its variational gap. It neither constructs a Ruelle cascade nor establishes a thermodynamic limit.

## Fixed local source versions and inspected pages

| Manuscript | Local SHA-256 | Physical pages used | Reusable, bounded claim |
| --- | --- | --- | --- |
| *The free energy of the Ising random perceptron* (24 Sep 2026) | `4d848ece0b215a2b147e282fbf0ba44df3501470b8c2d78b6c6052ca3b00090d` | 4–7 (Definitions 2.1–2.2, Theorem 2.3, Lemma 3.1) | With the uniform probability measure on `{-1,1}^N`, the finite pressure is `N^{-1} log Z_N`; finite step recursions and their stated first variations are setup for the limiting formula. |
| *The free energy of the spherical random perceptron* (24 Sep 2026) | `f7aaf46c793f8a8e81f524092432be10b469cea2536f5ebc2b0c70689f3c6756` | 1–2, 4–7 (model/Theorem 1; finite cascade and marked-cascade law) | The spherical prior is a probability measure and the finite log partition is normalized accordingly. A finite cascade requires its ordered weights and the stated fractional-moment recursion; it is not replaced by arbitrary finite Gibbs weights. |
| *The spherical perceptron with bi-orthogonally invariant disorder* (24 Sep 2026) | `9c819fab2884b68bb15c28e88172a972331559ec4a0cb5c7c839ee44505b859c` | 3–5 (Theorems 2.1–2.2; (2.3)–(2.8)) | The angular pressure and the auxiliary outer/inner normalized tilt keep their own sphere/Stiefel probability measures, block proportions, positive exponent, and eligible matrix-path conditions. |

The paper PDFs were checked against those local SHA-256 values. The catalogue links point to the corresponding fixed OpenAI source snapshot; this card does not treat the links as a substitute for the checked local files.

## Callable finite component

For a finite state space, require a reference probability `Q_i > 0`, finite real energies `H_i`, and a candidate probability `R`. Set

`Z = sum_i Q_i exp(H_i)` and `Q_H(i) = Q_i exp(H_i) / Z`.

Then the finite identity is

`log Z - (E_R[H] - D(R || Q)) = D(R || Q_H) >= 0`.

It is valid solely under the displayed finite hypotheses. In particular, it does **not** establish the manuscripts' variational formulas, replacement of a sphere by a finite state space, cascade identities, convergence in probability, or interchange of an `N` limit with an infimum/supremum.

Run the executable numerical witness with:

```bash
python3 scripts/finite_gibbs_variational_witness.py \
  --input examples/finite-gibbs-variational-witness.json --digits 70
```

The output labels its quantities as a decimal numerical witness. It checks the two sides of the displayed identity for the supplied finite instance and reports their residual; it is not a directed-rounding proof. For general measurable spaces, use the finite-integrability gates in the parent skill before expanding `D(P || Q_H)`.

## Routing boundary

Use this component to debug a proposed **fixed finite** normalization or Gibbs tilt before applying a limiting argument. Then route to [`probability-variational-limits`](../../probability-variational-limits/SKILL.md): that skill requires the actual convergence, recovery/tightness, order-of-limits, and optimizer-identification hypotheses. Do not use a small residual here as evidence for those hypotheses.
