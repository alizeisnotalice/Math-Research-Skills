# Ellipsoid graph same-radius transfer

## Certified finite statement

Let \(g:\mathbb R^m\to\mathbb R\), let \(H\) be symmetric positive
semidefinite, and suppose at each pair used below that

\[
 (g(u)-g(y))^2\leq (u-y)^T H(u-y).
\]

Choose \(\lambda>0\) for which \(A=I-\lambda H\) is positive definite,
and set \(s^2=\lambda/(1+\lambda)\).  If \(D^TD=A\), define

\[
 \Phi(x,t)=(Dx,\ s(t-g(x))).
\]

For an observation \((u,z)\) and graph source \((y,g(y))\), the source
becomes \((Dy,0)\), while the observation becomes
\((Du,s(z-g(u)))\).  Direct expansion gives

\[
 \begin{aligned}
 &\lVert u-y\rVert^2+(z-g(y))^2
  -\bigl((u-y)^TA(u-y)+s^2(z-g(u))^2\bigr)\\
 &=\lambda\bigl((u-y)^TH(u-y)-(g(y)-g(u))^2\bigr)
   +\frac{(z-g(y)-\lambda(g(y)-g(u)))^2}{1+\lambda}\geq0.
 \end{aligned}
\]

Thus every *strict* capture by an original radius-\(r\) Euclidean ball is
a strict capture by the displayed contracted metric with that same \(r\).
The script checks precisely this assertion for supplied rational pairs.

## Exact volume factor

The Jacobian of \(\Phi\), when the graph change of variables is legitimate,
has magnitude \(s\det D\).  Its reciprocal squared is the rational number

\[
 \frac{1}{s^2\det(D)^2}=
 \frac{1+\lambda}{\lambda\det(I-\lambda H)}.
\]

`certify_ball_graph_ellipsoid_transfer.py` verifies positive definiteness by
exact symmetric Schur pivots, reports the exact determinant, and checks an
optional rational upper budget for this squared loss.  It never needs to
choose, approximate, or represent \(D\).

## Input and scope boundary

The six required JSON fields are `base_dimension`, `lambda`, `H`, `query`,
`radius`, and `atoms`; all scalars are exact rational strings (or JSON
integers).  `query` records the base point, graph value, and ambient height;
each atom records an id, base point, graph value, and positive mass.  The
optional `claimed_squared_inverse_jacobian_cap` is an asserted loss budget.

If `affine_envelope` is supplied, it uses the public
`certify_affine_envelope_ellipsoid.py` contract verbatim, requires its
dimension and ellipsoid matrix to match this input, invokes its global
all-piece PSD gate, and binds every displayed graph value using that module's
public `envelope_value` API.  This turns the finite-pair envelope hypothesis
into the explicit max/min affine global envelope certified by that module.

The certificate checks the graph-envelope inequality only at the displayed
query--atom pairs.  For a generic graph claim, one must separately prove the
envelope for all relevant pairs and justify the required measurable/change of
variables facts.  A finite sample, a positive determinant, or a transferred
finite atomic capture does **not** establish a maximal-operator estimate,
nonatomic extension, or endpoint bound.

## Reproduction

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_ball_graph_ellipsoid_transfer.py --self-test
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_ball_graph_ellipsoid_transfer.py \
  --input examples/ball-graph-ellipsoid-transfer-positive.json
```

The independent test in `workers/ball-graph-transfer/independent_oracle.py`
uses principal minors rather than the production Schur-pivot checker.
