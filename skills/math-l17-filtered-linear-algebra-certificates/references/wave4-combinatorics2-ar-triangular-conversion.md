# Stable-action triangular conversion

Source: *An explicit counterexample to the Auslander--Reiten conjecture*,
SHA-256 `22f6a9d5151fca3a323b9a1b91f6eb3ccf4c84cde00e9dfdeccb760a380ed6c3`,
Proposition 3.1 (physical pp.6--9) and the finite algebra setup (p.10).

Let \(A\) be finite-dimensional symmetric of characteristic two, let \(F\) be
a finite \(A\)-bimodule projective on both sides, and let \(v:X\to F\otimes_AX\)
be a stable map.  The source forms the triangular algebra
\(\Lambda=\begin{pmatrix}A&0\\F&A\end{pmatrix}\) and the comparison maps
\[
 \delta^a:H^a\oplus H^a\to K^a,\qquad
 (g,j)\mapsto F(g)v+v[a]j,
\]
where \(H^a=\underline{\rm Hom}_A(X,X[a])\) and
\(K^a=\underline{\rm Hom}_A(X,(FX)[a])\).

The conversion only applies with the paper's required surjectivity/injectivity
profile of these maps and a genuinely projective-on-both-sides finite bimodule.
It is not a finite presentation test for Auslander--Reiten vanishing.

For a supplied finite prefix of this profile over the source field `F_2`,
`scripts/check_ar_triangular_profile_f2.py` computes the exact binary ranks of the
matrices of `delta^a`.  It requires degree zero to be surjective with nonzero kernel and
every supplied positive degree to be an isomorphism.  Its output is explicitly prefix-scoped:
Proposition 3.1 needs the stated maps to be isomorphisms in **every** positive degree, as
well as the symmetric-algebra, side-projectivity, and stable-map hypotheses.  Hence this
checker cannot itself issue an Ext-vanishing or counterexample claim.

## 固定来源

- 物理页 6--10。Proposition 3.1 (including its proof and the finite algebra setup) SHA-256 `22f6a9d5151fca3a323b9a1b91f6eb3ccf4c84cde00e9dfdeccb760a380ed6c3`。[An explicit counterexample to the Auslander-Reiten conjecture](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/paper.pdf)
