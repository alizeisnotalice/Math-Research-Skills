# Pointwise comparison of ball, smoothed ball, and heat kernels

Let \(K_t\) be the uniform probability density on the Euclidean ball of
radius \(t\) in dimension \(n\). Write \(G_s\) for the Gaussian density
with coordinate standard deviation \(s\). For \(\eta>0\), use
\[
 S_\eta P=\sup_{t>0}K_t*G_{\eta t/n}*P,\qquad
 TP=\sup_{s>0}G_s*P.
\]
Let \(M\) be the centered ball maximal operator, and let \(L,B\) be the
best uniform pointwise constants in \(M\le L S_\eta\) and
\(S_\eta\le B T\) on finite positive measures.

## One scale determines each extremal comparison

The smoothed kernel is radially decreasing. Comparing its value at the
boundary of each query ball gives a pointwise upper bound. A unit
point mass observed at distance one attains the optimum, yielding
\[
 L_n(\eta)^{-1}=
 \sup_{u\in\mathbb R} e^u
 \Pr\left(\left|e^{u/n}e_1+(\eta/n)Z\right|<1\right),
 \qquad Z\sim N(0,I_n).
\]
For fixed \(\eta>0\), this tends to
\(\max_{w\in\mathbb R} e^{-\eta w-\eta^2/2}\Phi(w)\).
The maximizing \(w\) solves \(\phi(w)/\Phi(w)=\eta\).
When using this limit, first confine the scale parameter \(u\) to a
compact interval. The negative tail of the objective is at most
\(e^u\), and its positive tail is at most
\(e^{u-u^2/(2\eta^2)}\). This justifies exchanging optimization and the
limit at fixed \(\eta\). After the dimension limit, the optimal loss
minus one is asymptotic to \(\eta\sqrt{2\log(1/\eta)}\) at small width,
and the loss is asymptotic to \(\sqrt{2\pi}\eta\) at large width.

## Loss when the width varies with dimension

For every \(n\ge1\) and \(\eta>0\), set \(A=1+\min(\eta,\sqrt n)\).
The two best constants satisfy \(L\asymp A\) and
\(B\asymp\sqrt n/A\) with absolute constants. For a check based on
radial density, use \(X=U+\eta Z/n\), with \(U\) uniform on the unit
ball independently of \(Z\). Then \(L^{-1}=\|f_{\log|X|}\|_\infty/n\).
The conditional law of \(|X|^2/(2(\eta/n)^2)\) given \(U\) is a
mixture of unit-rate Gamma laws of shape \(n/2+J\), with
\(J\) Poisson of mean \(|U|^2/(2(\eta/n)^2)\). For the comparison with
the heat maximal operator, the component with shape \(k\) can be
compared to Gaussian variance \((\eta/n)^2 k/(n/2)\). The largest
radial density ratio is attained where the dimensionless squared radius
equals \(k\).

The best constant from \(M\) directly to \(T\) is
\[
 D_n=\big[\omega_n(n/(2\pi e))^{n/2}\big]^{-1}.
\]
It follows by comparing the ball boundary to a Gaussian of standard
deviation \(r/\sqrt n\), and evaluating the unit point mass at unit
distance. The same test forces \(LB\ge D_n\asymp\sqrt n\) for
any intermediate width. To exploit the region near this extremal ratio
at the level-set level, use the [near-peak observation budget](near-peak-all-scale-budget.md).

## Source checks

The R256 probability scan and R257 peak comparisons were run locally
with CPython 3.13.18. These checks include numerical probability
comparisons and exact moment identities. The proof of the dimension
dependence is in the pinned source.

| Round | Source commit | Report SHA-256 |
| --- | --- | --- |
| 256 | `8616e257f20981c308e9fcece532165394a19a51` | `8eaedf3ec96913dda45c98a7690fb0fbc5e2ca4444527c7d5c6f5fc1f35778e9` |
| 257 | `70190fdd8a57e035c93e15b40dc0e908dd893279` | `c6e9d1a799ccaa01ddbde3433273927f7c0070c3398652840beee56c1484cafb` |
