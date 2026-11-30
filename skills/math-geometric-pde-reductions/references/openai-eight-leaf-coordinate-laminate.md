# Exact eight-leaf coordinate-laminate certificate

Source. OpenAI, *Nonuniqueness for bounded measurable scalar conductivities in
three dimensions*, physical pp. 5--6, SHA-256
`35017573c88b681f3f029ffb443091aa6fd55d31f6bc7a1b3566e5a6675aa7bb`.

For positive target coordinates \(\alpha_i<M\), page 6 sets
\(d_i^2=1-\alpha_i/M\) and starts from the eight scalar leaves
\(M t_1t_2t_3 I\), where \(t_i=1\mathbin\pm d_i\).  Equal-weight joining in
coordinates one, two, then three has harmonic mean in the joined coordinate
and arithmetic mean in the other coordinates.  It ends at
\((\alpha_1,\alpha_2,\alpha_3)\).

`check_eight_leaf_coordinate_laminate.py` is intentionally restricted to
rational supplied \(d_i\), so every equality and every strict leaf-interval
check is exact.  A pass certifies this finite coordinate-join tree only.  It
does not construct the paper's measurable scalar field, prove the open-class
or Baire-limit steps, or imply equality of any Dirichlet-to-Neumann map.

## Fixed source

- Physical pp. 5, 6. Theorem 3.1 and Lemma 3.2, especially equation (3.4)
  and its three consecutive coordinate joins. SHA-256
  `35017573c88b681f3f029ffb443091aa6fd55d31f6bc7a1b3566e5a6675aa7bb`.
  [Nonuniqueness for bounded measurable scalar conductivities in three dimensions](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-Bounded-Measurable-Scalar-Conductivities-in-Three-Dimensions-September-23-2026/paper.pdf)
