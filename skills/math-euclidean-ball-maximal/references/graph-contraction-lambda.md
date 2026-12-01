# Optimize the graph contraction parameter

For a specified positive semidefinite \(H\), the admissible parameters
satisfy \(\lambda>0\), \(I-\lambda H\succ0\). The squared Jacobian of the
graph contraction is
\[
 J^2(\lambda)=\frac{\lambda}{1+\lambda}\det(I-\lambda H).
\]
If \(H\ne0\), its log derivative is
\[
 \frac{1}{\lambda(1+\lambda)}
 -\sum_i\frac{h_i}{1-\lambda h_i},
\]
where \(h_i\) are the eigenvalues of \(H\). This expression decreases
strictly from positive to negative infinity. The implementation
differentiates the exact rational Schur pivots instead of computing
eigenvalues. It brackets the sole maximizer of \(J^2\) with exact signs and
selects a rational candidate. If \(\lambda_*\in[\ell,u]\), then
\[
 J^2(\lambda_*)\le \frac{u}{1+u}\det(I-\ell H),
\]
which gives a lower bound for the best squared inverse Jacobian.
The selected candidate gives an upper bound. At \(H=0\) the infimum of
the squared inverse Jacobian is \(1\) and is approached as
\(\lambda\to\infty\).

~~~sh
python3 scripts/optimize_graph_contraction_lambda.py \
  --input examples/graph-contraction-lambda-rank-one.json
~~~

Use the graph transfer input with the parameter and its claimed cap
omitted. An output path saves the selected parameter and exact cap
in the graph transfer input format. This stage minimizes the volume
distortion for the supplied matrix. The candidate is then
replayed through the graph transfer checker on the supplied query and
its captured mass. Effects of a change in base
density require a separate estimate.
