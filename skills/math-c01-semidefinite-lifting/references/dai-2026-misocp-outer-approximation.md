# Dai (2026): finite SOC supporting-cut comparison

## Source and version

- Yongzheng Dai, *Polyhedral Outer-Approximations for MISOCP: Geometry and Cutting Planes*, arXiv:2608.10055v1, 10 August 2026, 36 physical PDF pages.
- Primary record: <https://arxiv.org/abs/2608.10055> (checked 2026-11-30; only the v1 record was used here).
- Local archive member: `01_Existing_Skill_Sources/Papers/8c/Dai_2026_Polyhedral Outer-Approximations for MISOCP_ Geometry and Cut__8c3ba961d10739df.pdf`.
- Local SHA-256: `8c3ba961d10739df057624c0b1f80e52d2adf0bbda9fee10d6d6bb5a72b76436`, matching the Wave 15 archive inventory. This source is a preprint; the finite checker below uses only a direct Cauchy--Schwarz derivation and exact planar enumeration, not unverified cited dependencies.

## Extracted, bounded interface

On PDF pp. 3--8, the paper writes the SOC as
\(L_N=\{(x,s):\|x\|_2\le s\}\).  Proposition 2.1 gives the supporting
inequality \((y/\|y\|_2)^T x\le s\); Section 2.2 forms a finite polyhedral
outer approximation from such cuts; Theorem 2.3 measures the marginal effect
of a new direction; and the two-dimensional slice in p. 6 shows why a newly
inserted direction removes a finite polygonal region.

The reusable interface here intentionally narrows this to \(L_3\) and a finite
set of rational unit normals.  The checker verifies each normal exactly,
finds an exact zero combination to force \(s\ge0\), verifies that zero is
strictly inside the convex hull of all normals to certify a bounded unit slice,
and independently enumerates feasible pairs
of supporting lines.  It reports the exact maximum \(\|x\|_2^2\) and area on
\(s=1\).  With a candidate normal, it reports the exact area removed and
whether an old vertex is cut.

For the required outer direction, no preprint-only theorem is imported:
if \(\|x\|_2\le s\) and \(\|u\|_2=1\), then \(u^Tx\le s\) by
Cauchy--Schwarz.  The checker does **not** certify convergence of OA,
optimality of a MISOCP, a numerical tolerance policy, or an analogue in
higher dimension.

## Reproduction

```sh
python3 scripts/verify_soc_outer_approximation.py examples/soc-cut-comparison.json
python3 scripts/verify_soc_outer_approximation.py examples/rejected_soc_wrong_area.json
python3 scripts/verify_soc_outer_approximation.py examples/rejected_soc_unbounded_slice.json
```

The first invocation accepts the square's four cuts and the rational unit
normal \((3/5,4/5)\).  It independently obtains area reduction \(1/6\), sees
old-vertex violation \(2/5\), and retains square-radius bound \(2\).  The
second intentionally claims area reduction \(1/5\) and must reject.
The third has an opposite pair (so it can force \(s\ge0\)) but its third
normal leaves the unit slice unbounded; it must reject rather than mistake the
pair for a boundedness proof.
