# Selected-radius pair tails and double-window checks

Use this card only after selecting one measurable witness radius `r(x)>0` for every observation point `x` in a measurable set `E`. It constrains a proposed common-radius proof. It does not select witnesses, bound a complete maximal level set, or give a summable estimate for arbitrary measures.

## Selected-radius pair kernel

Fix distinct sources \(y,z\in\mathbb R^n\), let \(d=|y-z|\), and write \(V(r)=\omega_n r^n\). The normalized selected-radius kernel is

\[
k_{r(x)}(x)=\frac{\mathbf 1_{\{y,z\in B(x,r(x))\}}}{V(r(x))^2}.
\]

For \(n\ge2\) and \(0<h\le1/2\), the source proves that absolute constants \(c,C>0\) satisfy

\[
\int_E k_{r(x)}(x)\mathbf 1_{\{\lvert\log(\sqrt2r(x)/d)\rvert>h\}}\,dx
\le Ce^{-cnh^2}\frac{2}{\omega_n d^n}. \tag{1}
\]

The factor \(2/(\omega_n d^n)\) is the full-space two-source envelope. Formula (1) permits arbitrary unions of scale windows because every point of `E` has one selected radius. It cannot be used after selecting a different radius separately for each source pair.

For a selected strict witness \(P(B(x,r(x)))>\alpha V(r(x))\), Tonelli yields an analogous term for a fixed measurable set of ordered source pairs. Its coefficient contains pair energy \(d^{-n}\), which can diverge near the diagonal for general densities. Thus (1) alone does not give an all-input weak-type estimate.

There is a genuine central-band obstruction. Under the normalized inversion distribution, \(\sqrt n\log(\sqrt2m/d)\) converges in law to \(-Z/2\). A positive proportion of pair-kernel cost can remain in a log-radius band of width comparable to \(n^{-1/2}\). A separate estimate is required for that band.

## Double windows and actual new volume

For `m=2,3,4` unit-radius vertices \(v_i\) of a centred regular simplex, give the core total mass one. Add an orthogonal atom of mass \(\varepsilon=1/16\) at radius \((r_1+r_2)/2\), with

\[
r_1=1+\frac1{10n},\qquad r_2=1+\frac1{5n},\qquad \alpha=\frac3{4\omega_n}.
\]

At either fixed radius, strict exceedance is equivalent to capturing the whole core. With \(t=r^2-1\), \(k=m-1\), core span `L`, and \(h(z)=\max_i(-2z\cdot v_i)\), its intersection volume is

\[
F_n(t)=\omega_{n-k}\int_L\bigl(t-|z|^2-h(z)\bigr)_+^{(n-k)/2}\,dz. \tag{2}
\]

For fixed `m` as \(n\to\infty\),

\[
F_n(t)\sim\omega_{n-k}t^{(n-k)/2}(t/n)^k\int_L e^{-h(u)/2}\,du. \tag{3}
\]

Hence \(F_n(t_1)/F_n(t_2)\to0\). The larger window has nearly all of the exclusive two-window volume, yet its normalized contribution is at most \(3t_2^{n/2}/4\), which is superexponentially small.

Let `G` and `G+` be the complete strict maximal level sets before and after adding the atom. For \(u=(17/12)^{1/n}\), the source proves

\[
\left|\alpha|G^+\setminus G|-\varepsilon\right|
\le\frac{3m}{4}\left[\left(u^2-\frac{1+|b|^2}{4}\right)_+\right]^{n/2}.
\]

Thus the extra atom adds its own mass to first order in the complete level set, while changing no designated double-window payment. This checks arguments that infer a weak-type gain from duplicated window costs. The conclusion is confined to this threshold, simplex-core family, and one extra atom.

## Replay and scope

The round-272 verifier checked rational two-window strict margins, then used seeded Monte Carlo only to calibrate the limiting scale law. Its counts outside half a scaled unit were `3954`, `3560`, `3296`, `3249`, and `3199` out of `10000` for dimensions `2,8,32,128,512`. The samples do not prove (1), whose continuous statement is supplied by the source report.

The round-273 verifier checked rational thresholds and compared a two-core numerical slice integral with (3). Its numerical-overlap/asymptotic ratios were `1.007153144`, `1.000661381`, `1.000046735`, `1.000003014`, and `1.000000751` for dimensions `4,16,64,256,512`. The quadrature is a cross-check. The asymptotic claim comes from the source's dominated-convergence argument.

Neither replay establishes a dimension-uniform weak \((1,1)\) inequality, a lower-bound construction, or a general shared-source allocation rule.

## Frozen source record

| Round | Commit | Report SHA-256 | Verifier SHA-256 |
| --- | --- | --- | --- |
| 272 | `41650391a3b0b9ca3a422050abe61e6c5e11edb5` | `04272a70548153218c5f8420bb65e0c6a9377e310f811a60c5151574afebac07` | `37adab464c1d15f5be02af25facd55ff03b608af505a0c56e0590f09861d8285` |
| 273 | `4cccb8e0a6602ba1abf0e0abcedee07042bfa794` | `84e27f3a5c25312a843ab470b9bad71cfb1107d87cd003be0f3bd04fa0b995d5` | `a14a593004fea094abba3b3972d93a7ac34d96b564249010f6765119e31ec925` |

Both verifiers were replayed with CPython 3.13.18 and `-B`.
