# FK--Ising finite multigraph graph-energy interface

Source: OpenAI, *Random Walks on Critical FK--Ising Maps and Liouville Brownian Motion*, SHA-256 `17d701d41c4cfec4dc7bbb2776b9879177befad75dd722de8241c611a2230abc`, physical pp. 3--4, definition preceding Lemma 2.1, Lemma 2.1, equations (2.1)--(2.2).

Let `M_n` be a connected finite undirected multigraph with `n` edge occurrences.  A loop counts twice in `deg(x)`, so `sum_x deg(x)=2n`.  For its degree-stationary simple walk set
\[
  \mu_n(x)=\frac{\deg(x)}{2n},\qquad P_n(x,y)=\frac{\#\{\hbox{half-edges from }x\hbox{ to }y\}}{\deg(x)},
\]
and define the nonnegative self-adjoint accelerated operator
\[
  G_n=n(I-P_n).
\]
For real vertex functions `u,v`, choose one orientation of every edge occurrence and write
`d_e u=u(e^+)-u(e^-)`.  The finite interface is
\[
 \langle u,G_nv\rangle_{L^2(\mu_n)}
   =\frac12\sum_{e\in E(M_n)}d_eu\,d_ev. \tag{2.1}
\]
Every parallel edge is a separate summand; loops have zero difference (but remain in the degree and hence in the holding probability).  Connectedness makes the kernel precisely the constants.  The companion convention is `B_n=2G_n=-2n(P_n-I)`; do not silently exchange an inverse or a time scale between `G_n` and `B_n`.

Run `scripts/check_fk_ising_graph_energy.py` on a finite rational fixture before using the identity computationally.  It checks the stationary law, detailed balance, the bilinear identity, the constant kernel witness, and the loop/parallel-edge convention exactly.

**Scope.** This fixes a finite multigraph clock and normalization only.  It neither proves convergence of resolvents/eigenvalues nor identifies Liouville Brownian motion, supplies tightness, or permits a transfer from stationary to arbitrary initial vertices.

## Fixed source

- Physical pp. 3--4; Lemma 2.1 and equations (2.1)--(2.2); source SHA-256 `17d701d41c4cfec4dc7bbb2776b9879177befad75dd722de8241c611a2230abc`. [Random Walks on Critical FK--Ising Maps and Liouville Brownian Motion](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/fk-ising-walk-limit.pdf)
