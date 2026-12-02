# Clique-window volume and weighted graph degree

Take a finite undirected simple graph with positive masses \(w_y\),
total mass \(W\), and fixed threshold \(u>0\). For a nonempty clique
\(S\), use the intersection of the open balls about its vertices,
each with radius \((w(S)/(u\omega_n))^{1/n}\). Select any finite
family of such windows. The normalized union volume is
\(T_{\rm cl}=u|\bigcup_S K_S|/W\). With
\(D=\sum_y w_y\deg(y)/W\), round 316 gives
\[
 T_{\rm cl}\le 1+3t^{n/2}\sqrt{1+D}
     +\frac{4D}{1+t}\kappa_n(\sqrt{1+t}),\qquad 0<t<1 .
\]
Here \(\kappa_n\) is the intersection volume of two unit balls at
the given separation divided by \(\omega_n\).

To see why the degree is mass-weighted, order the windows by
decreasing radius and assign each point to its first window.
For the part assigned to a clique containing source \(y\), scale
by that clique's radius and use
\(m_y=\sum_{z\in N[y]}w_z\). Every source in the clique belongs
to \(N[y]\). The near term first costs
\(3t^{n/2}\sqrt{m_y/w_y}\) at source \(y\), while the far term
charges at most \(\deg(y)\) partners. The exact undirected
double-counting \(\sum_y m_y/W=1+D\) and Cauchy–Schwarz
produce the displayed near bound. This argument controls the
union volume with varying radii.

## Reproduce the conditional bound

Supply a rigorously checked upper bound on \(D\).
The script reuses the [directed two-ball lens routine](near-far-atomic-count-bound.md)
and the directed dyadic square root. Every occurrence of \(D\)
in the upper bound is monotone, so its certified upper value
is sufficient. The finite graph, its masses and the clique
hypothesis must already be available.

~~~sh
python3 -B scripts/check_clique_weighted_degree_budget.py --input examples/clique-weighted-degree-budget-positive.json
python3 -B scripts/check_clique_weighted_degree_budget.py --input examples/clique-weighted-degree-budget-rejected.json
~~~

The tool addresses the union of clique windows. When using it on the
full strict maximal level set, first control the discarded observation
set, charge small atoms, and account for the lowered threshold.
Use the [weighted near-neighbour graph](weighted-near-neighbour-graph.md)
for the geometry. In a same-scale subgraph use its degrees only for
the clique bound. Small-atom estimates still consume the original
graph's coloring information.

For the R317 same-scale orientation, \(D_H\le (1+b^n)k\).
With \(t=1/2\), the far term contains \(b^n(5/8)^{n/2}\).
Choose \(5b^2<8\) as well as \(b^3<s\) to make both exponential
bases smaller than one before allowing growth of \(k\).

If deleting a fraction \(\beta\) of the total mass, assign the retained
part threshold \((1-\theta)\lambda\) and the removed part
\(\theta\lambda\). Their reciprocal factors in a global normalized
upper bound are \((1-\beta)/(1-\theta)\) and \(\beta/\theta\).
The removed contribution uses a separate general weak-type bound.
The near-neighbour graph for the retained part must be justified at
its new threshold.

Source R316, revision 142a5890fbae2547c585f006cdabb53494913494,
equation (3). Its finite verifier checks clique-window samples of a
4-cycle. The analytic estimate applies to the continuous union.
