# Finite planar two-point normalization certificate

Source: OpenAI, *The canonical massive continuum limit of the two-dimensional O(3) model*, SHA-256 'e75bfb353c2d3374503bbb899eb01dc21c94ed49fede6b3eb48f7ffce64527b2', physical pp. 116--117, equations (14.22)--(14.25) and Lemma 14.7.

Use this only for a finite nonnegative relative two-point measure
nu = sum_i w_i delta_{z_i} on R^2, with rational weights and rational
|z_i|^2.  Put

m = sum_i w_i > 0, Q = sum_i w_i |z_i|^2 > 0, ell^2 = Q/m.

For the two-dimensional scaling in the source,
nu' = b^2 ell^2 (D_{1/ell})_* nu.  Taking b^2 = 1/Q makes the
relative-measure multiplier b^2 ell^2 = 1/m.  Consequently nu' has total
mass one and second moment one, so its second-moment length squared is one.
The checker performs these identities with exact rational arithmetic; it
reports squared scales and does not need to choose a square-root branch.

~~~sh
python3 -B scripts/check_finite_planar_two_point_normalization.py \
  examples/finite-planar-two-point-normalization-positive.json
python3 -B scripts/check_finite_planar_two_point_normalization.py \
  examples/finite-planar-two-point-normalization-rejected.json
~~~

The positive fixture has m=4, Q=100, ell^2=25, b^2=1/100, and normalized
mass and second moment both equal to one.  The rejected fixture has zero
second moment.  Failure establishes only that this finite normalization
interface cannot be applied.

This is distinct from the common-parameter GHP and center/empirical-measure
certificate: it compares neither two metric-measure spaces nor a sample with
a target law.  It does not establish finite-volume positivity, a moment or
tail estimate, convergence of a field, a continuum limit, O(3) symmetry, or
the source's uniqueness theorem.

## Fixed source scope

- Physical pp. 116--117: equations (14.22)--(14.25) and Lemma 14.7.  These
  pages give the positive susceptibility/second-moment hypotheses, the
  two-dimensional change of relative measure, and its unique positive
  normalization.  They are used here solely as the finite conditional
  algebra above.  [OpenAI PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf)
