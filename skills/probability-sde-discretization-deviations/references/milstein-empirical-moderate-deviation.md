# Milstein empirical-measure deviation boundary

Peng Chen, Hui Jiang, and Jing Wang, *Central limit theorem and Cramér-type
moderate deviations for Milstein scheme*, arXiv:2510.03053v1, 3 October 2025.
The local 36-page PDF has SHA-256
`ef812ffba651b09a17ac5fcfff35516760394e058b567354a48a5542c118167a`.
The checked material is physical PDF pp. 2--8, equations (1.2)--(1.3),
(2.5)--(2.8), Theorems 2.1--2.3, and the beginning of the martingale
decomposition (3.1).

For an SDE \(dX_t=b(X_t)\,dt+\sigma(X_t)\,dB_t\), the paper uses
\(\eta\in(0,1)\), \(m=[\eta^{-2}]\), and

\[
 \theta_{k+1}=\theta_k+\eta b(\theta_k)+\sqrt{\eta}\sigma(\theta_k)\xi_{k+1}
 +\frac{\eta}{2}R(\theta_k,\xi_{k+1}),
\]

where \(R=(\nabla\sigma\,\xi)\sigma\,\xi-
\mathbb E[(\nabla\sigma\,\xi)\sigma\,\xi]\). In one dimension this is
\(\sigma'(x)\sigma(x)(\xi^2-1)\). Its leading empirical-statistic term is
\(-\eta\sum_{k<m}\langle\nabla f_h(\theta_k),\sigma(\theta_k)\xi_{k+1}\rangle\).
At the source horizon its predictable quadratic ledger is
\(\eta^2\sum_{k<m}\lVert\sigma(\theta_k)^T\nabla f_h(\theta_k)\rVert^2\).

The asymptotic claims require the paper's complete coefficient assumptions,
initial exponential-square moment, a bounded \(C^2\) observable, and its
Poisson/Stein regularity input. The stated moderate-deviation range also
depends on \(\lVert\nabla\sigma\rVert_\infty\) and \(\eta\). The finite
checker verifies neither these global hypotheses nor an invariant measure,
the variance limit, the Taylor remainder bounds, a Gaussian tail ratio, or
any Cramér-type conclusion.

arXiv is the only verified primary version for this component. The result
uses earlier Euler--Maruyama regularity and martingale-deviation results as
inputs, which are not invoked by the finite trajectory algebra.

The comparison sum uses the same \(b,\sigma,\xi\) evaluated on the supplied
Milstein path. For a separate Euler--Maruyama simulation, evaluate coefficients at
the Euler states. The input contract is documented in the examples. If
`assert_paths_equal` is true, all intermediate states must agree, including
when nonzero corrections cancel in the final sum.
