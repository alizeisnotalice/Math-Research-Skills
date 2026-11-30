# One-scale ball-to-heat domination

For the normalized ball kernel and the heat kernel
\[
 K_r(x)=\frac{\mathbf 1_{B(0,r)}(x)}{\omega_d r^d},\qquad
 h_t(x)=(4\pi t)^{-d/2}e^{-|x|^2/(4t)},
\]
the boundary-limit ratio is
\[
 C_d(r,t)=\Gamma(d/2+1) s^{-d/2}e^s,\qquad s=\frac{r^2}{4t}.
\]
Radial monotonicity therefore gives \(K_r\leq C_d(r,t)h_t\) on the open ball.  Differentiating \(\log C_d=-\frac d2\log s+s+\text{constant}\) shows that the unique minimizing scale is
\[
 s=d/2,\qquad t=r^2/(2d),\qquad
 C_d^{\rm min}=\Gamma(d/2+1)(2e/d)^{d/2}.
\]

`scripts/certify_ball_heat_domination.py` checks a proposed rational cap without floating point arithmetic.  Its six-field JSON input is `dimension`, `radius`, `time`, `cap`, `exp_terms`, and `pi_terms`; the latter two control rational Taylor/Machin enclosures of \(e^{2s}\) and (for odd dimension) \(\pi\).  It accepts only when the rigorous *upper* enclosure of \(C_d(r,t)^2\) is at most `cap^2`; it rejects when the rigorous lower enclosure is larger, and otherwise reports `undecided`.

```sh
python3 scripts/certify_ball_heat_domination.py --input \
  skills/math-euclidean-ball-maximal/examples/ball-heat-positive.json
python3 scripts/certify_ball_heat_domination.py --self-test
```

This is the scale comparison used in the opening transfer of Spector--Stockdale: their current arXiv v2, proof of Theorem 1.1 (physical p. 25 / HTML lines 1013--1032), takes \(t=1/(2d)\) after dilation and then invokes a separate heat-maximal endpoint theorem.  The checker only audits the former kernel inequality.  It does **not** prove that the heat maximal operator has any weak-type constant, and it does **not** turn the \(\sqrt d\) transfer loss into a dimension-free ball estimate.

## Source and version disposition

The local archive item was independently identified from its XMP metadata as arXiv:2609.05377v1 (4 September 2026), 27 pages, and has SHA-256 `986768affaa80a4437609a4ba65b7de076c45e4f36fbd1b1131cdf4f068b466e`.  The current authoritative record checked on 30 November 2026 is arXiv:2609.05377v2 (17 November 2026), also 27 pages; its HTML proof was read for the actually used one-scale comparison and the separate heat-endpoint dependency.  This is an arXiv preprint, not a verified journal publication here.

Historical-adopted record (eight fields):

```json
{
  "sha": "986768affaa80a4437609a4ba65b7de076c45e4f36fbd1b1131cdf4f068b466e",
  "skill": "math-euclidean-ball-maximal",
  "ref": "references/ball-heat-domination.md",
  "version": "archive=v1; checked-current=v2",
  "pages": "27",
  "component": "one-scale normalized ball-kernel versus heat-kernel domination and analytic optimal heat time",
  "note": "v1 identity recovered from archived XMP; v2 proof read. The executable certificate is an independent exact-rational enclosure, not a replay of the heat weak-type theorem.",
  "primary_url": "https://arxiv.org/abs/2609.05377v2"
}
```
