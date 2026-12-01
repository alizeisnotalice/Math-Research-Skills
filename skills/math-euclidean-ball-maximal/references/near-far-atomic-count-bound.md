# Finite near/far atomic-count bound

`scripts/enclose_near_far_atomic_count.py` is a rational-interval evaluator for two sufficient finite-atom estimates in the Euclidean-ball project. Its input is a positive dimension `n`, atom count `N` (JSON key `N`, with `atom_count` accepted as an explicit alias), a rational `0<a<1`, and a dyadic precision.

For arbitrary locations, positive atomic masses, thresholds, and all query radii, it records the following **upper bounds**, rather than a sharp value of the weak-type constant:

\[
C(n,N)\le 1+4(N-1)\kappa_n(1) \tag{R226}
\]

and, with \(\gamma^2=1+a\),

\[
C(n,N)\le 1+3a^{n/2}\sqrt N+(N-1)\frac4{1+a}\kappa_n(\gamma). \tag{R227}
\]

The singleton case is returned exactly as `1`. For `n=1`, the evaluator uses the exact interval-lens identity \(\kappa_1(s)=1-s/2\). For `n>=2` it uses

\[
\kappa_n(s)=2\Pr(U_1>s/2),\qquad U\sim\operatorname{Unif}(S^{n+1}),
\]

so `spherical_cap_mass_interval.cap_mass_interval` is deliberately called in ambient dimension `n+2`, not `n`. A lower dyadic root supplies the cap's upper endpoint and an upper dyadic root supplies its lower endpoint; this preserves the decreasing-threshold direction. Odd dimensions use an upward square-root enclosure for \(a^{n/2}\), while even dimensions keep that factor exact.

When \(n\ge3\), the evaluator also encloses the R214 ordinary weak-type bound \(N^{2/(n-2)}\). The reported "weak_type_ratio_upper" takes the smallest certified upper endpoint available. An R227 improvement requires its full ratio bound to fall strictly below a lower endpoint for the R214 expression. The self-test checks this distinction on dimensions 10 and 64 with two atoms.

For growing \(n\), the R227 proof gives \(C(n,N)	o1\) if \(N=o(n^{3/7}(4/3)^n)\) using a parameter \(a\) that varies with \(n\).

## Provenance and replay

- `rounds/226/report.md`, source commit `5943049cc53a1cefe8d6ba4b5c886f1e9efdfbb3`, SHA-256 `04cbfd0e0e8b58be4fb4f71c394d11da076a292b263f8b1a8c2bb20b9c4251e3`.
- `rounds/227/report.md`, source commit `170fb894336e14e666b2114f599c8f073d0e18cc`, SHA-256 `d77090ebb3b90a1f5e69ba036472f201d1fc1bd0488df1949babce84d6fdb61a`.
- Source verification programs: `rounds/226/verify.py` SHA-256 `2e6a06dbee40b6b7f177c80802af55cf66ade5865f477fd58736545693bff12b`; `rounds/227/verify.py` SHA-256 `463aadf5d50cb799ea4e28efeda3833978a377acea201406dc594d0176ec2fa7`.

Run from the skill's `scripts/` directory:

```bash
python3 -B enclose_near_far_atomic_count.py --self-test
python3 -B enclose_near_far_atomic_count.py --input ../examples/near-far-atomic-count-n10-n2.json
```

This does not prove that either sufficient bound is sharp, and it does not settle the unrestricted-dimensional Euclidean-ball maximal problem.
