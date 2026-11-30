# Exact finite distance-pattern audit

This interface consolidates four compatible finite-data steps from current
OpenAI manuscripts.  It takes rational coordinates, so every squared distance
and every separator value is computed in `fractions.Fraction`, never by a
floating-point tolerance.

* In *The higher-dimensional Erdos distinct-distances conjecture*, Lemma 3.1
  (physical p. 15) gives, for a finite Euclidean point configuration, the
  separators

  \[
  s_p(x)=\prod_{\rho\in\Delta(P)}
       \frac{\lVert x-p\rVert^2-\rho^2}{-\rho^2}.
  \]

  The script verifies their values on the supplied finite sample and reports
  the degree bound (2|\Delta(P)|=2(M-1)).  It does **not** solve the common
  zero system (3.3), prove the variety bound, or prove a distinct-distance
  lower bound.
* In *The Euclidean plane is not five-colorable*, the proof of Theorem 1.3
  (physical p. 26) uses a proper coloring of each finite unit-distance graph
  as one premise of a compactness transfer.  The optional `colors` field checks
  just that finite graph condition.
* In *A power saving for planar unit distances*, Lemma 2.2 and Proposition 2.3
  (physical pp. 5--6) use that two unit circles meet in at most two points and
  two points lie on at most two unit circles.  For the *supplied* finite point
  and distinct-center lists, the script counts these two incidences exactly.
  It does not sample circles, construct cells, establish a crossing bound, or
  prove the paper's power saving.
* In *The weak pinned planar distance theorem*, Proposition 2.2 (physical
  p. 6) transfers a complete finite equality/disequality pattern of squared
  distances to real algebraic coordinates.  The script records that finite
  equality pattern for rational input; it does not perform real-closed-field
  transfer, produce algebraic coordinates, or establish any fibre estimate.

Run the tool on a JSON object containing `points` (nonempty, pairwise distinct
coordinate vectors of integers or rational strings such as `"3/2"`).  `centers`
is optional and defaults to `points`; it must also be distinct.  `radius_squared`
defaults to `1`.  If `colors` is supplied, it must contain one label per point.
The prescribed-radius graph is built on `points`; point--center incidences are separately
reported.  The pair-incidence assertions are meaningful in the planar case;
the script reports `null` for them in another dimension.

## Fixed sources

- Physical p. 26, Proof of Theorem 1.3, SHA-256
  `607c2601b5ae655c7c116272840e260f71f637aacf611453186e0a1c65111d36`:
  [The Euclidean plane is not five-colorable](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf).
- Physical p. 15, Lemma 3.1, SHA-256
  `37f6355365a18510e75d897dc9ab6d29305d7ff132cf148845b6f16d080ee1bf`:
  [The higher-dimensional Erdos distinct-distances conjecture](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf).
- Physical pp. 5--6, Lemma 2.2 and Proposition 2.3, SHA-256
  `72bfa9153772b2124385cf4e53a5557320ab92e29fe4bdcb35a05a34481aede0`:
  [A power saving for planar unit distances](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf).
- Physical p. 6, Proposition 2.2, SHA-256
  `6350959db2b8310fdad1792ad04d4f8d64d6c030808cb6d00b29eb66513789f0`:
  [The weak pinned planar distance theorem](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf).
