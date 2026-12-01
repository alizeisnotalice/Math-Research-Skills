# Finite orthogonal-cube support and local mass accounts

`scripts/certify_orthogonal_cube_support.py` recognizes a finite positive
atomic measure on labelled vertices of a translated, scaled orthogonal cube
in an ambient rational Euclidean space.  The input supplies the cube origin,
equal-length pairwise orthogonal edge vectors, and a point, bit label and mass
for each occupied vertex.  The support may be sparse and the masses may be
arbitrary positive rationals.

If (e_1,ldots,e_q) are the edges and (a,bin{0,1}^q), the checker
verifies directly that

\[
  |x_a-x_b|^2=d_H(a,b)|e_1|^2.
\]

For every radius (h), it also evaluates the mass (T_{a,h}) of the
Hamming ball about every one of the (2^q) cube vertices, including anchors
having no atom.  This makes the exact charging identity explicit:

\[
  \sum_{a\in\{0,1\}^q}T_{a,h}
  =\left(\sum_{j=0}^h {q\choose j}\right)W.
\]

The identity is an elementary double count.  It supplies finite source-mass
data for a separately proved Euclidean-ball geometric estimate.  It neither
gives an intersection-volume estimate nor a weak-type inequality.

The default enumerates every cube anchor and accepts (q\le16).  For a
high-dimensional sparse support, pass `--support-only`.  It accepts any cube
dimension at most the supplied ambient dimension, evaluates local masses only
at occupied anchors, and records (A_hW) from the displayed exact double
count as `analytic-double-count`.  It deliberately does not claim that it
enumerated all (2^q) anchors in this mode.

```sh
python3 scripts/certify_orthogonal_cube_support.py \
  --input examples/orthogonal-cube-support-rotated.json
python3 scripts/certify_orthogonal_cube_support.py \
  --input examples/orthogonal-cube-support-bad-point.json
python3 scripts/certify_orthogonal_cube_support.py --self-test
```

The first example is a two-dimensional rotated cube in ℚ³ with three
occupied vertices and masses (1/2,1/3,1/6).  The second has a labelled
point that differs from its displayed cube vertex and is rejected.  The
self-test also generates a 24-dimensional two-vertex sparse input and checks
the support-only accounting path without storing a large input or output.
