# Exact finite trace and sign-chart checks

## Degree-weighted trace identity

Source `5fdf543649f1469a097badf9e3cb603031110f8dff1dbacb85f49fcbc99c125d` is present in the Wave 15 inventory at `02_Recent_Math_Papers/OpenAI/current/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf` (989,907 bytes).  This round recomputed its SHA-256 from that path and obtained an exact match.

Physical p.8, Proposition 3.2: for a finite surjection from a smooth complex `n`-fold to a normal connected neighborhood, the local generic degrees in every sufficiently small fibre sum to `deg(pi)`.  Thus the trace of a constant rational section is exactly `deg(pi)` times that section.  The checker verifies this identity for a supplied finite local-degree ledger using rational arithmetic.

It does not verify that a ledger comes from a finite map, the local constancy argument, the smooth/normal hypotheses, or the proper-base-change and rational-homology consequences.

## One-coordinate sign quotient chart

Source `d017fae040e20002b012b8636d9a757cb4471728d3e06d6b80cca60970602c32` is present in the Wave 15 inventory at `02_Recent_Math_Papers/OpenAI/current/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/main.pdf` (435,599 bytes).  This round recomputed its SHA-256 from that path and obtained an exact match.

Physical p.12 considers a blowup chart with a distinguished coordinate `t` and ratios `a_k`, in which the remaining stabilizer sends `t` to `-t` while fixing the ratios and tangent coordinates.  The invariant chart has coordinate ring `C[t^2,a_k,...]`, hence is smooth.  The checker accepts exactly this order-two, one-negated-coordinate ledger and rejects broader quotient actions.

It does not verify the preceding stabilizer classification, the blowup construction, a root-chart lift, or smoothness of an arbitrary finite quotient.

## Buffered spray gluing is deliberately not a finite checker

Source `c35e20c01dcefe7634db141846045e88676001de7097c3678832b322ecbd9734`, Wave 15 path `02_Recent_Math_Papers/OpenAI/current/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf` (608,210 bytes), was also rehashed exactly in this round.  Physical p.13 supplies an analytic estimate with unspecified fixed constants `C` and `p`, real buffered domains, supremum norms, a `dbar` solution, and a nonlinear inversion step.  It therefore remains documentation-only: no finite fixture is presented as a proof of spray gluing.

## Fixed sources

- Physical p.8, Proposition 3.2, SHA-256 `5fdf543649f1469a097badf9e3cb603031110f8dff1dbacb85f49fcbc99c125d`. [Projective-space bases of Lagrangian fibrations](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf)
- Physical p.12, quotient-chart construction, SHA-256 `d017fae040e20002b012b8636d9a757cb4471728d3e06d6b80cca60970602c32`. [A conditional abelianity theorem for special fourfold pairs with a half-weight divisor](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/main.pdf)
- Physical p.13, Lemma 3.2, SHA-256 `c35e20c01dcefe7634db141846045e88676001de7097c3678832b322ecbd9734`. [Every complex K3 surface is Oka](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf)
