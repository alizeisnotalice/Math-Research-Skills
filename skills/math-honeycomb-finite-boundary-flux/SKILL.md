---
name: math-honeycomb-finite-boundary-flux
description: 在有限、单连通蜂窝三角形域中认证零环权重的带相位边界通量恒等式及凸域正性界；不用于条带渐近、桥质量或一般自避游走。
---

# 蜂窝有限边界通量

Use this only for the exact finite honeycomb setting in [proof and scope](references/finite-boundary-flux.md): a finite simply connected union of equilateral triangles with a simple polygonal boundary, one inward boundary port, the zero-loop convention, and the source’s signed-turning phase.

1. Freeze the triangular domain, port orientation, path convention, number of visited triangles, and signed-turning convention before summing. A hexagonal graph with a different mid-edge/vertex convention is not automatically the same model.
2. At λ=π/8, set ρ=(2 cos λ)^(-1) and t=3/8. Expand the finite branch tree. Interior branching conserves signed mass by 2ρ cos λ=1; pair every stopped collision with its reversed newly formed cycle. Record why the pairing is an involution and why its two phases cancel.
3. After cancellation, the exiting self-avoiding paths satisfy the complex boundary-flux identity in the reference. If the boundary is convex, take real parts only after deriving the stated turning interval; then the unsigned partition sum is at most 1/cos(3π/8).
4. Stop at this finite identity. It supplies neither a transfer-matrix spectral gap, a critical strip-crossing exponent, bridge renewal, a continuum limit, nor an SLE claim. Nonconvex domains lose the displayed unsigned bound unless a new phase lower bound is proved.

For an explicitly supplied triangular complex, use [the exact checker](scripts/check_honeycomb_boundary_flux.py). It enumerates its finite branch tree in \(\mathbb Q[z]/(z^8+1)\), checks the disk and port conditions, and reports separate exit and collision fluxes. [The six-triangle example](examples/hexagon-six-triangles.json) has exit flux \((1,0,\ldots,0)\) and zero collision flux. This computation certifies that finite input only.

The source is a preprint. This skill rederives the finite cancellation only; it does not certify its paper’s strip-mass theorem or the mutually dependent Family 237 transfer chain.

For the separate, fully occupied disk-matching skeleton behind a two-mark cylinder contraction, use [the marked-pair connectivity checker](scripts/check_honeycomb_marked_pair_connectivity.py).  It enumerates two noncrossing matchings on a supplied even cyclic cut and applies the source's spin selector: the two marked slots must lie in the same component, and every additional (unmarked) component has zero loop value at \(k=e^{3\pi i/4}\).  It does **not** evaluate vacuum weights, vacancies, Yang--Baxter boxes, contour integrals, or a cylinder/plane polygon mass; read [the finite marked-pair scope](references/openai-marked-pair-connectivity.md) before using its output.

For a separately supplied, complete finite law of strict irreducible bridges,
use [the exact renewal checker](scripts/check_honeycomb_irreducible_renewal.py).
It certifies the coefficient identities \(B=\delta+B*p\) and
\(B_f=B*p_f*B\) in rational arithmetic, including one nonnegative additive
piece reward.  It does not certify that supplied records are honeycomb
irreducibles, nor any infinite-law normalization or exponent.  Read [the
renewal scope](references/openai-irreducible-renewal.md) first, then run
`python3 scripts/check_honeycomb_irreducible_renewal.py --input
examples/renewal-irreducible-positive.json`.

## OpenAI 原稿中的方法

- [Held honeycomb transfer references](references/wave4-probability-b-held-bridges.md)

- [Scoped honeycomb chord interfaces](references/openai-held-chord-interfaces.md)

[Family 237 finite tile and port bookkeeping](references/openai-family237-finite-tile-flux.md) records the finite boundary and phase identities and their exact fixtures.

[Six-tile slit flux](references/openai-slit-flux-six-tile.md) adds one separately scoped finite marked-edge identity.  Run `python3 scripts/check_honeycomb_slit_hexagon.py examples/hexagon-marked-internal-cut.json`; it applies only to that six-tile cycle audit, not to an arbitrary polygon-nest domain.

[Finite marked-pair connectivity](references/openai-marked-pair-connectivity.md) is a different finite operation: it checks the two marked boundary groupings of a pair of disk matchings and must not be promoted to a bridge renewal or a one-arc bound.

[Strict-bridge renewal and additive rewards](references/openai-irreducible-renewal.md) adds only the finite coefficient operation described above; it is not a shortcut to the held bridge/cylinder results.
