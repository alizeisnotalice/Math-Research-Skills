# Cantor terminal-mismatch weights

Tang and Wu, *Almost everywhere convergence of mock Fourier series for the middle-fourth Cantor measure*, arXiv:2607.27796v2, define the canonical spectrum and the partial sums on pp. 2--3. Physical PDF pp. 4--8 introduce the digit cylinders, mismatch set, factorized kernel, and terminal operators \(Q_{n,r}\). The public v2 PDF and the local source have the same SHA-256:

```
c0bccdafb2038f83254f1b0c3c9e6bd8b473515b7fc59102f027f39a557ce1e2
```

For a fixed \(n\) and \(1\le r\le n\), formula (3.1) sums over the subsets

\[
S\subseteq\{n-r,\ldots,n-1\},\qquad \min S=n-r,
\]

with raw weight \(b^{\#S}\), where the source sets \(b=2\pi/3\). The finite binomial calculation is

\[
\sum_{\min S=n-r} b^{\#S}=b(1+b)^{r-1}.
\]

Thus the displayed coefficients of \(Q_{n,r}\) are a convex distribution. With \(p=(1+b)/4\), the scalar rewrite in the proof of Proposition 3.1 is

\[
4^{-r}b(1+b)^{r-1}=\frac{b}{1+b}p^r.
\]

`scripts/check_terminal_mismatch_weights.py` verifies these two identities by exact rational arithmetic for a supplied positive rational surrogate \(b\). It also lists the terminal digit flips. This is an algebraic replay of the finite coefficient calculation. The source-specific kernel estimate in Lemma 2.1 uses trigonometric bounds and the actual irrational \(2\pi/3\), so it is outside the script.

The terminal-shift maximal lemma, weak type \((1,1)\) theorem, and almost-everywhere convergence use additional martingale, stopping-cylinder, and aggregation arguments on pp. 8--14. They are not certified by this finite checker. The independently useful weighted weak-type aggregation from Lemma 5.1 remains in [weighted-weak-aggregation.md](weighted-weak-aggregation.md).

Source link. [arXiv v2](https://arxiv.org/abs/2607.27796v2)

The executable lists all `2^(r-1)` subsets. Use the normalization formula directly when only the aggregate weight is needed.
