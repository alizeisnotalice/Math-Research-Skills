# Product input and continuous radius bounds

Let \(W_{[a,B]}(P)\) be the supremum over \(\lambda>0\) of
\(\lambda\) times the Lebesgue measure of observers with a centered open ball
of radius \(s\sqrt n\), \(s\in[a,B]\), whose average is strictly above
\(\lambda\). Apply the following results at a common threshold across the
whole interval.

| Input and radius range | Bound |
| --- | --- |
| \(P=\pi^{\otimes n}\) with a fixed compactly supported non-point-mass law and fixed \(0<a<B<\infty\) | \(W_{[a,B]}(P)=\Theta_{\pi,a,B}(n^{-1/2})\) for sufficiently large \(n\). One radius already gives the lower order. |
| Independent marginals supported on intervals of length at most 2 after translation, either discrete or continuous | \(1\le W_{[a,\infty)}(P)\le C_a\) for fixed \(a>0\). The lower bound uses arbitrarily large radii. |
| The same independent marginals and \(n^{-1}\sum_i\operatorname{Var}(X_i)\ge v>0\) | \(W_{[a,B]}(P)\le C_{a,v}\min(1,(1+B)/\sqrt n)\), for \(B\ge a\). This tends to zero when the largest query radius is \(o(n)\). |

For support intervals of length at most \(2M\) with \(M>0\), translate
coordinatewise and compare \(r/(M\sqrt n)\) and \(v/M^2\) in the
second and third rows. The finite dimension constants in these rows depend
on the stated parameters.

## Proof interface

1. With \(V_s=\omega_n(s\sqrt n)^n\), put \(f_s(y)=P(B(y,s\sqrt n))/V_s\)
   and let \(Q_s\) be the product density for independent Gaussian noise
   of coordinate variance \(s^2\). Conditional on \(y\) in the Gaussian
   model, the coordinates of \(X\) are still independent. For
   \(D=\sum_i(y_i-X_i)^2\),
   \[
   \frac{f_s(y)}{Q_s(y)}
   =K_n\,\mathbb E\big[e^{(D-ns^2)/(2s^2)}
                   \mathbf1_{D<ns^2}\mid y\big],
   \qquad K_n=\Gamma(1+n/2)(2e/n)^{n/2}.
   \]
   The open ball yields a strict upper cutoff. The trivial comparison
   uses \(K_n=O(\sqrt n)\). To improve it, prove a posterior interval
   probability \(O(1/\sqrt n)\) for \(D/s\) on the good observers.
   For the variance-dispersed case, average variance supplies a positive
   fraction of individually nondegenerate marginals. Their Gaussian
   posterior probabilities of lying in the good observation window are
   uniformly bounded below. Unit intervals below the cutoff then sum
   with weights \(e^{-j/(2s)}\), yielding the factor \(O(1+B)\).
2. Use a fine upward radius grid of log-step \(1/n\) to pay for bad
   observers when the comparison uses a good set. The volume ratio is
   at most \(e\). For good observers, bound the curvature of
   \(\log Q_s(y)\) in \(\log s\) by \(O_a(n)\) near the chosen
   witness and interpolate at log-step \(1/\sqrt n\). The interpolation
   covers the continuum at the same threshold up to a fixed factor.
3. For \(q_{i,s}=\pi_i*\varphi_s\), let \(h_i(s)=h(q_{i,s})\).
   Heat differentiation and Cauchy–Schwarz give
   \(\partial_{\log s}h_i(s)=s^2 J(q_{i,s})\ge
   s^2/(s^2+\operatorname{Var}X_i)\).
   The means of \(\log Q_s(Y)\) on the coarse grid are therefore
   separated by order \(\sqrt n\). A unit interval probability for each
   half-sum and a deviation bound for the other half make the grid
   contributions summable. Convert \(Q_s\)-probabilities back to
   Lebesgue volume by weighting each log density bin at the fixed
   threshold. This gives \(O_a(K/\sqrt n)\) if the comparison is
   \(f_s\le KQ_s\) on the witnesses counted.
4. For the lower bound, at one fixed radius couple the Gaussian and
   uniform-ball noises by sharing the direction. A log-density window of
   width \(O(\sqrt n)\) carries a fixed positive mass under \(f_s\).
   One unit log-density bin then gives \(\Omega(n^{-1/2})\) after
   selecting a strictly smaller density threshold.

## Exponential capture cutoff for the sign cube

For \(P_n\) uniform on \(\{-1,1\}^n\), all \(0<r\le L\sqrt n\),
and required mass at least \(e^{-cn}\), use the mutual information
\(I(L)=I(X;X+LG)\) in nats with independent uniform sign \(X\) and
standard Gaussian \(G\). The restricted weak-type ratio decays
exponentially if \(c<I(L)\). If \(c\ge I(L)\), its \(n\)-th root tends
to one. At equality the fixed-radius lower bound is \(\Omega_L(n^{-1/2})\);
the full cutoff region includes all smaller radii, so the root limit is
the conclusion for that whole region. For a fixed radius at a threshold
shifted by \(t\sqrt n\) in log captured mass, use the projection of the
single-coordinate log-density fluctuation off \(G^2-1\), as in Round 244.
This correction accounts for the common normalization of the Gaussian
radius in the uniform-ball coupling.
[Gaussian channel reference](https://ieeexplore.ieee.org/document/1412024/) · [Berry's normal approximation](https://doi.org/10.1090/S0002-9947-1941-0003498-3)

These conclusions require the specified product or equal-sign hypotheses.
For arbitrary sources localized to small radii, use the available atomic
or cluster-label geometry instead.

## Source and replay

The source is the author's local center-ball project. The four original
`verify.py` files were run with CPython 3.13.18. Round 243 has exact
rational product-ball checks and floating-point mutual information values.
Rounds 244–246 include sample or floating-point comparisons of the indicated
identities. The asymptotic claims use the analytic proof in each report.

| Round | Source commit | Report SHA-256 | Verifier SHA-256 |
| --- | --- | --- | --- |
| 243 | `a36bbc6f0a8b7a194a2061e556e176bebfe5c19d` | `1398dcc03d247bb7c4d07ef9ccb1017a4a9859de671a5da3d84b5724a89d14c1` | `a882bfd2e50efe7bb1a3b11d9aa72c01e16d20ddb8d785c351bf2b430aed1c5d` |
| 244 | `ecdff00796f316c89ff007188edd3084b1dcf1cf` | `91f688d3bcb3866fe7bbdf9e8c56cee1edd5cea676410f5825b43889dddd7207` | `5279a2d0d33bf5ce88231d004062df1ef25a6a83f5ae96cf2df9f73795f87545` |
| 245 | `98d948aacbe6436056f2e54e8bcf6dcd4ddb2017` | `415be83bdafd86d5fe2e9093fe120a44524ecb61c4125a4aa5ea333794f294bb` | `72500ef0fdc6d67aab6149e74470faf50354bba16f2e4909c5a470f93d37c93e` |
| 246 | `ddddaa1803372b3ffc252a386cb15782d19ad3b8` | `619630a7671c86a567f6822de9a1c3d69b639d49543bc3ee62c6338508bec457` | `ef7bba67c351ee4d0a5bcbb3f89bdbbfe3bc8bea4e9b4da36a982a02946e8037` |
