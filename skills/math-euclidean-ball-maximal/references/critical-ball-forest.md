# Finite critical-ball forest certificate

Use `scripts/check_critical_ball_forest.py` for a supplied finite family of
rational Euclidean balls whose atomic mass is exactly
\(\tau r^d\), with \(\tau=\omega_d\alpha\) for the usual maximal threshold \(\alpha\).
The JSON field `alpha` represents \(\tau\). Combine coincident atoms before constructing their critical balls.
The checker rebuilds the containment forest from the distinct centers and
radii.  Any two balls must be strictly nested or have disjoint open interiors.
Equality in the latter condition is a valid tangent pair.

The script checks the scale separation \(r_{\rm child}<r_{\rm parent}/H\),
marks a node dense exactly when the sum of the direct-child normalized volumes
is strictly greater than one half, and computes

\[
 \omega_d^{-1}\int F=\sum_I r_I^d,
 \qquad
 \omega_d^{-1}\int F^2=\sum_Ir_I^d(1+2\#\{\text{strict ancestors of }I\}).
\]

After removing dense nodes, nearest sparse descendants form a new forest.  The
certificate verifies their child-volume bound and the finite consequence
\(\int F_S^2\le3\int F_S\).  It also emits the coarser
\(q=B/H^d\) second-moment bound whenever \(q<1\), where \(B\) is the
actual maximum direct branching number.

These are exact structural facts about the supplied critical-ball family. A
weak-type conclusion for the centered Euclidean-ball maximal operator needs
the additional analytic hypotheses and arguments described in the project
reports.

The implementation follows the finite forest bookkeeping in the local
Euclidean-ball project. The consulted report revisions are
`1028200375c13e403ed8158e3a072678e5550c98` for round 190,
`2530fa2b023bbc3541515bceb057e87adf2647d3` for round 192, and
`73bffceeb525818edac8d89cba592056925b68c8` for round 193.
The consulted report SHA-256 values are `6edfa067f5a1834749cba21b7652579e49ec9ff81313086fee9776a5aecdac47`
for round 190, `db9767d763cfe24dbbd71979e1c9d3278d346674900a1af12702b420ce0ca813`
for round 192, and `be3c11ed901f0d319c17fa0cd55760b5bced3192ea0cebcb19a818d0b383bbfe`
for round 193.

Run from the skill directory.

~~~sh
python3 -B scripts/check_critical_ball_forest.py examples/critical-ball-forest-sparse-q.json
~~~
