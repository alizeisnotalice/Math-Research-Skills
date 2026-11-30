# Generic-orbit order and invariant character product

Source. OpenAI, *Exact orders and invariant anticanonical linear systems*,
SHA-256 `f93f24f5a8ef95cfb95fd1e52a4315e43cc3931c13ebaf1c2c25330013427dd0`,
physical pp. 13--15, Lemmas 6.1--6.2 and their use in Section 7. [Pinned
PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-orders-and-invariant-anticanonical-linear-systems-September-26-2026/main.pdf)

For a supplied cocharacter, source-fiber character and eigensection character,
the generic-orbit order is the source-fiber weight minus the section weight.
For supplied nonzero eigensections in positive degrees `r_i`, a rational convex
combination of `alpha_i/r_i` equal to zero yields nonnegative integer exponents
`n_i` after clearing denominators. Their product has character zero and degree
`sum_i n_i r_i`.

```bash
python3 scripts/check_orbit_character_products.py examples/orbit-character-product-positive.json
python3 scripts/check_orbit_character_products.py examples/orbit-character-product-rejected.json
```

The first input gives orbit order 5 and product exponents `(3,2,1)` of degree
18. The second fails because its declared convex weights do not put zero in the
normalized character hull. The checker assumes the torus action, source
component, linearization and nonzero eigensections. It neither constructs these
sections nor verifies semipositivity, valuation attainment, fixed-point geometry,
or invariant nonvanishing.
