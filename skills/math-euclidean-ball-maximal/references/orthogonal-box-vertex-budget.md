# Orthogonal rectangular-box vertex support

Use `scripts/check_orthogonal_box_vertex_support.py` when a finite positive atomic measure is asserted to lie on an arbitrary subset of vertices of one full-dimensional orthogonal rectangular box. The input supplies its actual rational translation, all `n` pairwise orthogonal edge vectors, and the occupied vertices. Unequal positive edge lengths are accepted.

The checker verifies each labelled point, every orthogonality relation, and the identity

\[
 |x_a-x_b|^2=\sum_{i:a_i\ne b_i}|e_i|^2.
\]

It also replays the rational numerical gates in Round 231. The one-dimensional Gaussian grid has 601 points and gives the source upper bound below \(0.406\). The retained projection and radial constants give a repeated-radius contraction below \(0.69\), whose square is below the source scale-window lower bound \(0.49\). These checks are independent of the individual edge lengths.

Run:

```sh
python3 -B scripts/check_orthogonal_box_vertex_support.py \
  --input examples/orthogonal-box-vertex-support-unequal.json
python3 -B scripts/check_orthogonal_box_vertex_support.py --self-test
```

Round 231 proves that every nonzero finite positive Borel measure supported on a subset of the vertices of an \(n\)-dimensional orthogonal rectangular box has ordinary centered Euclidean-ball weak-type ratio

\[
 T\le 2+C\exp(-cn)
\]

for absolute positive constants \(C,c\). The proof permits arbitrary selection of vertices, masses, position, orthogonal orientation, and edge-length ratios. The source does not give numerical values for \(C,c\), so the checker records theorem eligibility instead of returning a numeric weak-type bound.

The result does not cover a union of separate boxes, nonorthogonal parallelepipeds, or a claim that the leading constant \(2\) is sharp. The equal-edge [orthogonal cube support](orthogonal-cube-support.md) tool remains useful for exact Hamming local-mass accounting.

Source: local Euclidean-ball project Round 231, commit `dc23f62`, `rounds/231/report.md`. Its verifier, replayed with CPython 3.13.18, checks the 601 rational Gaussian grid, the geometric gates, and six unequal-edge chord cases. The source verifier SHA-256 is b3674b5e19f210d752f6e095a3e26aec1a7ab2b54284b4bf2df5d03521076f36.
