# Finite common-line frame gate

`certify_ball_common_line_frame.py` receives a rational common origin, a
finite list of distinct unoriented rational directions and positive rational
atoms assigned to lines.  It first reconstructs each atom as

\[
x=o+t_i v_{\ell(i)}
\]

over the rationals.  It then computes the normalized frame operator

\[
S=\sum_i \frac{v_i v_i^{\mathsf T}}{\langle v_i,v_i\rangle}.
\]

For supplied rational \(B>0\), an exact symmetric Schur-complement recursion
checks \(BI-S\succeq0\).  A positive rational diagonal pivot is removed by
its Schur complement.  A remaining zero-diagonal block is accepted exactly
when every remaining entry is zero.  A nonzero off-diagonal entry then gives a
two-coordinate negative quadratic witness.  This is polynomial in the
ambient dimension and has no dimension cap.

This provides a finite, checkable entry condition for arguments that attach a
separate spherical counting or maximal-function estimate to a concurrent line
family.  No such analytic implication is asserted by this checker.  In
particular, a frame cap alone does not control arbitrary source supports or
establish a weak-(1,1) endpoint bound.

```sh
python3 scripts/certify_ball_common_line_frame.py \
  --input examples/common-line-frame-nonorthogonal.json
python3 scripts/certify_ball_common_line_frame.py \
  --input examples/common-line-frame-equality.json
python3 scripts/certify_ball_common_line_frame.py \
  --input examples/common-line-frame-cap-rejected.json
```
