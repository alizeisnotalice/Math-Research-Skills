# Finite circle-domain coordinate-energy ledger

This is a deliberately finite common interface for the two Family 071 manuscripts.  It accepts exact rational data only and emits rational intervals.  The checker does not use floating-point arithmetic.

Run:

```bash
python3 scripts/check_circle_domain_ledger.py examples/circle-domain-finite-ledger.json
```

## Certified entries

1. For each explicit round annulus \(r<|z|<R\), the checker encloses the energy of the normalized radial bridge
   \[
   u(z)=\frac{\log(|z|/r)}{\log(R/r)},\qquad
   \int |\nabla u|^2=\frac{2\pi}{\log(R/r)}.
   \]
   It encloses \(\log(R/r)\) by the positive `atanh` series and \(\pi\) by Machin's identity plus alternating arctangent series.
2. On each supplied constant-coordinate piece, it forms
   \(A=\sum_i du_i\otimes du_i\), verifies the exact Cauchy--Binet identity \(\det A=\sum_{i<j}(du_i\wedge du_j)^2\), records \(\sum_{i<j}|du_i\wedge du_j|\), and encloses the regularized density
   \[
   \operatorname{tr}((A+\tau I)^{-1}A)\sqrt{\det(A+\tau I)}
   =\frac{2\det A+\tau\operatorname{tr}A}
          {\sqrt{\det A+\tau\operatorname{tr}A+\tau^2}}.
   \]
   Square-root bounds use integer square roots, so the reported endpoints are certificates.
3. An alleged real affine coordinate change is accepted as a protection condition only when its matrix \(B\) satisfies \(B^\mathsf TB=s^2I\) and \(\det B=s^2\) for the supplied \(s>0\).  This is precisely an orientation-preserving Euclidean similarity; translations do not affect this check.  Under such a change, the usual two-dimensional Dirichlet-energy pullback identity has its finite normalization condition recorded.

The second ledger is an exact finite analogue of the wedge-to-metric calculation, not a discretization of a smooth proof.  Its scalar-coordinate Jacobians are supplied as two-row matrices with a required zero second row; their first rows are the gradients.

## Source mapping and limits

- *Koebe's Circle-Domain Conjecture*, local SHA-256 `f0080bd36e38b2cd844e872509f286af431d8c061de1954bc2a27b18c22b1b4d`, physical pp. 12--17, gives the finite transfer setting.  In particular, p. 16 gives the rank-one filling and Cauchy--Binet / regularized-metric calculation (3.11)--(3.13); p. 17 records preservation of Dirichlet norms after the specified normalized conformal uniformization; pp. 60--61 state the retained finite-tail and oscillation bookkeeping.
- *Removable Boundaries and Rigidity of Circle Domains*, local SHA-256 `2793106e2bc200b83a2aac02de379412ffc6355ba8c80647c5c01dfffe537a52`, physical pp. 13--17 and 22--23, gives the barrier-energy setting and the disk-radius tail ledger \(\sum r_j^2,\sum s_j^2,\sum r_js_j<\infty\), including the finite-tail charge at most \(16r_js_j\).

The local source files were SHA-checked on 2026-11-30 at the two paths recorded in `wave5-openai-residual03-circle-domain.md`.

Do **not** infer any of the following from a successful ledger run: existence of a circle-domain uniformization; convergence of finite completions; compatibility of a countable family; null trace images; Sobolev extension; conformal removability; rigidity; or the full Koebe circle-domain conclusion.  Those require the hypotheses and non-finite arguments in the papers.
