# Exact FK two-pairing cap change

`scripts/fk_cap_change_certificate.py` evaluates, with no floating-point
comparison, the two-pairing change-of-boundary identity

`G(p) = p / (p + sqrt(2) (1-p))`.

Here `p` is the open-cap probability of the primal pairing.  Under separate
primal closure the alternative pairing receives one extra loop factor
`sqrt(2)`, so the identity follows by reweighting its two finite pairing
classes.  The full-configuration density ratio is bounded by `sqrt(2)`.

```bash
python3 scripts/fk_cap_change_certificate.py examples/fk_cap_change.json
```

For `p=2/5`, the bundled `1/4` lower claim passes.  The bundled `1/3` claim
fails exactly (the program compares rational expressions of the form
`a+b*sqrt(2)`, not decimal approximations).

## Source fit and limits

*Quenched SLE Universality for Weakly Disordered FK–Ising Interfaces*, physical
p. 22, Lemma 5.1, proves this cap-change formula for arbitrary positive FK
edge odds and after any exploration history revealing only encountered
switches.  The finite pairing weights are the whole input to this certificate.
The paper's subsequent four-point limit, polygon approximation, and moving
test arguments require their separate disorder, geometry, arm, and compactness
inputs.  This finite identity alone proves none of those statements.

## Fixed local original

- [Quenched SLE Universality for Weakly Disordered FK–Ising Interfaces](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE-Universality-for-Weakly-Disordered-FK-Ising-Interfaces-October-5-2026/quenched-fk-ising.pdf), SHA-256 `c054f7856b32267e12bd228b3a510739f9d8c7a00eb1bd7e549093745866c45d`; physical p. 22.
