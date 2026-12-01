# Tomar's planar square paper and certificate editions

Keep the paper identifier, PDF bytes, software tag and certificate input hash
together when reproducing a bound.

| Source | Locator and use |
| --- | --- |
| [Zenodo v4 paper](https://doi.org/10.5281/zenodo.23554628) | The local archival PDF has SHA-256 `aa32aab64b2d973d3bbcbdd12e309125c28247284c739758c24abfc2bb9e2ae6`. It records the same two displayed bounds. The historical code receipt pins `bca281a706bbf6375b04d601ad19ba4ad0bf28b6`. Its relation to the v5 input bytes is unverified. |
| [Hexagon v1 paper](https://hexagonmath.org/2611.00479v1) | The registry links the [Zenodo paper DOI](https://doi.org/10.5281/zenodo.23716077). Theorems 1.2 and 1.3 state the upper and lower bounds. Theorem 2.2 and Appendix A give the comparison, and Lemma 6.2 gives the periodic lower transfer. |
| [Git v5 certificate tree](https://github.com/tejasvi/square-maximal-weak-type/tree/3af09fc359ce262f4a7f63d34b0d97e6d4d95d1a) | Tag v5 resolves to `3af09fc359ce262f4a7f63d34b0d97e6d4d95d1a`. The tree names the [software DOI](https://doi.org/10.5281/zenodo.23716078) and Zenodo paper DOI 23716077 in `CITATION.cff`. Use the hashes in the [upper](tomar-square-kernel-upper.md) and [lower](tomar-square-periodic-lower.md) cards. |
| [Hexagon v2 paper](https://hexagonmath.org/2611.00479v2) | The registry links [Zenodo v6](https://doi.org/10.5281/zenodo.24644686). The public abstract retains both numerical bounds. Verify the new PDF and certificate hashes before replaying this edition. |

The identifier carries the Hexagon namespace. The [same numerical arXiv identifier](https://arxiv.org/abs/2611.00479v1) belongs to a different paper.

For the upper transfer, the signed operator uses the positive rescaling
\(A=d_\alpha A_\alpha\) with \(d_\alpha>0\). The proof needs
\(\int K A\varphi\ge0\) for every nonnegative smooth test function supported
away from zero. Use the almost-everywhere to distributional bridge in
Lemma 3.1 with the pinned kernel and its singularity and seam conditions.
The [Lin comparison card](lin-square-comparison-premise.md) identifies the
underlying source and the smooth-to-\(L^1\) extension.

For the lower transfer retain \(4\lambda\rho_i^2<\mu(S_i)\), where
\(\rho_i\) is the square half-side. Clip every witness rectangle to the
period cell and measure the union. The positive radius slack permits a
common smoothing radius across the finite witness list. Finite truncation
with a bounded safety margin in period cells then yields the claimed
\(L^1\) lower bound by letting the number of cells grow.

All these transfers concern Lebesgue measure and centered axis-parallel
squares in the plane. A higher-dimensional cube application needs a
separate comparison proof.
