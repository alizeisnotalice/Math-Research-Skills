# Equal-radius pair-lens container

For centers (a,binmathbb R^d) and a common radius (r>0), every point
of the open lens (B(a,r)cap B(b,r)) satisfies

\[
 \left\|x-\frac{a+b}{2}\right\|^2
 =\frac{\|x-a\|^2+\|x-b\|^2}{2}-\frac{\|a-b\|^2}{4}
 <r^2-\frac{\|a-b\|^2}{4}.
\]

When the residual on the right is positive, the lens is contained in the
open midpoint ball. Relative to a radius-(r) ball its container volume is
at most

\[
 \left(1-\frac{\|a-b\|^2}{4r^2}\right)^{d/2}.
\]

The script compares this quantity to a requested rational cap (c) through
the rational inequality

\[
 \left(1-\frac{\|a-b\|^2}{4r^2}\right)^d\le c^2.
\]

This avoids an irrational square root in odd dimensions and remains valid as
an upper bound in every dimension. If (|a-b|ge2r), the open lens is
empty. Equality at (2r) is therefore certified as empty.

Run

```sh
python3 scripts/certify_pair_lens_container.py examples/pair-lens-positive.json
python3 scripts/certify_pair_lens_container.py examples/pair-lens-rejected.json
python3 scripts/certify_pair_lens_container.py examples/pair-lens-tangent.json
```

For a weighted finite input, apply this certificate to a specified pair only.
Summing pair bounds requires a separate verified accounting of which lenses
are present and how often they overlap. The certificate has no general
maximal-function conclusion.
