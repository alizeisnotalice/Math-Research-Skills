# Square-maximal comparison premise from a nonlocal kernel

Fix \(0<\alpha<2\) and \(D=\{(u,v):|u|+|v|\le1\}\).
For an even \(K\in L^1(\mathbb R^2)\), assume \(K\geq\mathbf1_D\) almost
everywhere and \(\int K A_\alpha\varphi\ge0\) for every nonnegative
\(\varphi\in C_c^\infty(\mathbb R^2\setminus\{0\})\), where
\(A_\alpha=-|\partial_u|^\alpha-|\partial_v|^\alpha\).
Then the centered planar square constant satisfies
\(c_2\leq\tfrac12\int K\).

The map \(T(u,v)=(u+v,u-v)\) sends \(D\) to the unit square in the
sup norm. Its determinant rescales the receiver area and the input mass
by the same factor. The factor \(1/2\) in the comparison comes from
\(|D|=2\) and the domination of each centered diamond average by
\(\tfrac12(K_s*|f|)\), where \(K_s=s^{-2}K(\cdot/s)\).

Lin's 2026-09-30 manuscript *c₂ < 4*, Theorem 1 and physical pp. 1 and 5–8,
supplies the comparison for the stated kernel. Use Tomar's Theorem 2.2,
Lemmas 2.3–2.5 and Appendix A for the transfer from the obstacle problem
through smooth inputs to all integrable inputs. The caller supplies the
full distributional sign certificate. [Lin's manuscript](https://coolrmal.github.io/assets/papers/c2-less-than-4.pdf) · [Tomar's transfer](https://hexagonmath.org/pdf/2611.00479v1)

The related [Lin formalization](https://github.com/CoolRmal/centered-maximal-constant/tree/72c022ba09032b522c878cca2f9b6c68217d77ea) is a separately pinned source.
Tomar's Appendix B specifies when that formal transfer requires \(AK\) to
be a finite measure away from its atom at zero. For the singular Tomar
kernel use the pinned Tomar proof and [certificate package](tomar-square-source-editions.md).
The separate *Two partial balayage principles for weak-type estimates*
manuscript is contextual reading here.
