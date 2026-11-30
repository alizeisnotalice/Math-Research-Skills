# Single-chain path Poincare certificate

For a finite irreducible reversible row kernel \(P\), set
\(Q(x,y)=\pi(x)P(x,y)\).  For every ordered pair \(x\ne y\), choose one
oriented path \(\gamma_{xy}\) along positive-conductance edges.  Define
\[
 |\gamma_{xy}|_Q=\sum_{e\in\gamma_{xy}}Q(e)^{-1},\qquad
 \kappa=\max_e\sum_{\gamma_{xy}\ni e}|\gamma_{xy}|_Q\,\pi(x)\pi(y).
\]
Then Proposition 1 of the source gives
\[
 1-\beta_1\ge \kappa^{-1},
\]
where \(\beta_1\) is the second-largest eigenvalue.  This is a direct
same-chain Poincare certificate.  It is distinct from the two-kernel
Dirichlet comparison in [method notes](method.md).

Before reporting the result, verify exact row sums, positive stationary
weights, detailed balance, irreducibility, each selected path edge, and the
directed-edge convention in the displayed maximum.  The conclusion concerns
the Poincare gap only: it does not bound the bottom of the spectrum, the
absolute gap, or total-variation mixing without further hypotheses.

## Exact finite replay

For arbitrary finite input and rational mixtures, use the [shared path certificate](../../probability-markov-spectral-mixing/references/reversible-path-congestion.md). The existing [three-state command](../scripts/check_diaconis_stroock_path_bound.py) still runs. Its
three-state reflecting birth--death chain has
\[
 \pi=(1/4,1/2,1/4),\quad
 P=\begin{pmatrix}1/2&1/2&0\\1/4&1/2&1/4\\0&1/2&1/2\end{pmatrix}.
\]
The unique line paths give \(\kappa=2\), hence the source lower bound
\(1/2\).  Exact eigenvectors give spectrum \(\{1,1/2,0\}\), so equality holds.
The separate directed three-cycle case is rejected because it is not
reversible.  These are finite certificates, not a family theorem.

**Primary source.** Persi Diaconis and Daniel Stroock, “Geometric Bounds for
Eigenvalues of Markov Chains,” *Annals of Applied Probability* 1(1) (1991),
36--61, [DOI:10.1214/aoap/1177005980](https://doi.org/10.1214/aoap/1177005980).
The locally rehashed published PDF is B2-W04-DiacStroock1991.pdf, SHA-256
87cd8a3c3b6f326a887eff52dd1bf4882f1521796fcfb5c772b509692b87355a,
27 physical PDF pages.  The adopted statement is Proposition 1 on physical
PDF pages 3--4 (printed pp.37--38), including definitions (1.4)--(1.5) and
its Cauchy--Schwarz proof.
