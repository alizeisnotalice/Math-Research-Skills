# Signed finite ball envelopes

Use this certificate when a candidate observation region must capture some
finite source balls while avoiding other source balls. It extends the
capture-only minimum-radius certificate by allowing exclusions with their own
squared radii.

For capture centres \(p_i\) and radii \(r_i\), impose
\[
 |x-p_i|^2\le r_i^2.
\]
For exclusion centres \(h_j\) and radii \(b_j\), impose
\[
 |x-h_j|^2\ge b_j^2.
\]
Write the lifted coordinates in the affine span of all centres, after a translation if needed. Use variables
\((u,z)\) and the linear inequalities
\[
 z-2p_i\cdot u\le r_i^2-|p_i|^2,\qquad
 2h_j\cdot u-z\le |h_j|^2-b_j^2.
\]

## Exact certificate

Supply nonnegative capture multipliers \(\alpha_i\) and exclusion
multipliers \(\beta_j\), with
\(\sum_i\alpha_i-\sum_j\beta_j=1\). The checker forms
\[
 c=\sum_i\alpha_ip_i-\sum_j\beta_jh_j
\]
and
\[
 D=\sum_i\alpha_i(r_i^2-|p_i|^2)
 +\sum_j\beta_j(|h_j|^2-b_j^2)+|c|^2.
\]
An envelope claim requires a feasible lifted primal witness
\((u,z)=(c,D+|c|^2)\). Every positive multiplier must sit on an equality.
Then the feasible intersection lies in \(B(c,\sqrt D)\). Boundary capture
and exclusion constraints are allowed because both original conditions are
closed.

An empty claim has no primal witness and requires \(D<0\). It proves the
intersection is empty. A negative \(D\) with a supplied primal witness is
rejected.

If the affine rank of all centres is below the ambient dimension, the checker
also records the sharpness condition. Orthogonal lifts of \(c\) at squared
distance \(D\) preserve every constraint, so the enclosing radius is exact.
Full affine rank requires a separate check for feasibility and radius
sharpness in the original space. For example, on the line, captures with
centres \(-1,1\) and radii \(2,2\) restrict \(x\) to \([-1,1]\).
Exclusion of \(|x|^2<2\) makes the original intersection empty. The lifted
optimum is \(D=3\).

If the lifted system is feasible, the capture condition bounds all upper
level sets of \(z-|u|^2\), so the maximum is attained. At a maximizer
the objective gradient lies in the cone of active outward normals,
since a separating direction would maintain feasibility and improve the
objective. Retain a linearly independent subset of at most \(d+1\)
normals in \(d+1\) lifted coordinates. The resulting nonnegative
coefficients are geometric constraint multipliers. The underlying
maximal-operator input still has positive mass.

~~~sh
python3 -B scripts/check_mixed_ball_envelope.py \
  --input examples/mixed-ball-envelope-asymmetric.json
python3 -B scripts/check_mixed_ball_envelope.py \
  --input examples/mixed-ball-envelope-empty.json
python3 -B scripts/check_mixed_ball_envelope.py \
  --input examples/mixed-ball-envelope-lower-dimensional.json
~~~

The asymmetric example has two captures and one exclusion. Its multipliers
\((5/4,1/4;1/2)\) give \(c=(1/2,-1/2)\) and \(D=1/2\). The empty example
has the same centre as a zero-radius capture and unit-radius exclusion, with
dual value \(-1\). The lower-dimensional example has a singleton centre,
\(D=1\), and records the orthogonal-lift sharpness condition.

The certificate bounds a given finite observation region. A
maximal-operator application separately needs the admissible source patterns,
their strict success inequalities, and a bound after taking the union.

Source R328 is the Euclidean-ball research report at commit
`f04db8fd6ebeb8ae854568785424c6119d12718b`. The report hash is
`8c6f938e66a0dd97ae925ef5c4c3f53f013db616d8e5b9a5b1a970af9bea4d38`.
The finite rational replay script has SHA-256
`ca3f5eaad802ba050fd9d8d38d7df453408d284e3c5335fe91839920779823d2`.
