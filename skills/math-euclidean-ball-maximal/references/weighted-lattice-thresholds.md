# Weighted lattice threshold ledger

This card records the **asymptotic** weighted-lattice results from Euclidean-ball project rounds R274--R277.  It is a regime selector, not a finite-dimensional weak-type certificate.  Use [`check_ball_weighted_lattice_gate.py`](../scripts/check_ball_weighted_lattice_gate.py) only to validate its normalized input and give directed bounds for the displayed spacing exponent.

Let
\[
 P=\sum_i w_i\delta_{a_i},\qquad W=\sum_iw_i,\qquad
 s_i=\left(\frac{w_i}{\alpha\omega_n}\right)^{1/n},\qquad
 Q=\frac{\alpha|\{M P>\alpha\}|}{W}.
\]
All masses are strictly positive.  The strict level set is essential.  Normalize length by \(s_{\max}=\max_i s_i\), so that \(s_{\max}=1\) and the normalized masses are \(w_i/(\alpha\omega_n)\in(0,1]\), with maximum one.

## Safe conclusions

| Regime | Source conclusion | What it does **not** establish |
| --- | --- | --- |
| Fixed separation: a finite subset of a cubic lattice of normalized spacing \(d\ge\delta>0\) | R274: uniformly over the number of sites and all positive weights, \(Q=1+O_\delta(e^{-c_\delta n})\). | No displayed numerical constants or finite-\(n\) error bar.  The condition is at the given threshold: it is not a spacing condition independent of \(\alpha\) and the weights. |
| Shrinking spacing: \(n d^2\ge A\log n\), fixed \(A>8\) | R276: uniformly over finite lattice subsets and all positive weights, \(\lvert Q-1\rvert\le n^{1-A/8+o(1)}\), hence \(Q\to1\). | A one-off finite input with \(nd^2/\log n>8\) does not supply the hidden \(o(1)\), an onset dimension, or a numerical weak-type ratio. |
| Subcritical equal-mesh box: \(0<A<8\), \(d^2=A\log n/n\), side \(M=n^2\) | R277: for weights in \([0,1]\), a successful witness that captures at most \(K\) mass occupies at most \(m_{\!\rm bar}^{-1}\exp(\log K-(c_A+o(1))L_n)\) in normalized level-set volume, where \(L_n=n^{1-A/8}/\sqrt{\log n}\) and \(c_A=\sqrt{8/(\pi A)}\). | It does not determine the complete weak-type ratio: witnesses with sufficiently large captured mass remain uncontrolled.  If the average mass tends to zero, the displayed prefactor also loses force. |

The threshold value \(8\) has two distinct roles.  R275 proves it sharp for the *single-atom critical-ball union* in an equal-mass box.  R276 proves the full-level-set asymptotic only for the supercritical side \(A>8\).  No conclusion here asserts the full-level-set behaviour at \(A\le8\).

## Checker input and interpretation

The checker accepts a finite subset of \(d\mathbb Z^n\) encoded by integer lattice indices, one exact rational normalized spacing, and one normalized mass per point.  It verifies only:

1. distinct lattice sites, strictly positive masses, and \(\max_i w_i/(\alpha\omega_n)=1\);
2. exact lattice separation at least \(d\);
3. directed rational bounds for \(A_n=nd^2/\log n\).

It labels a single input `asymptotic-supercritical-compatible` exactly when its certified lower bound for \(A_n\) exceeds 8.  That label means the configuration has the formal R276 hypotheses at this dimension; it is deliberately **not** a finite-\(n\) proof that \(Q\) is near one.  The checker does not integrate balls, enumerate witness radii, or verify a general weak `(1,1)` bound.

## Source record

Replayed from local Euclidean-ball project revision `fb6a245` (the R277 commit); the project had advanced to `78ae852` while replaying, but these four source files were unchanged.  CPython `3.13.18` ran each original verifier with `-B`.

| Source | SHA-256 | Replayed result |
| --- | --- | --- |
| `rounds/274/report.md` | `0b0469d6bc6ed076639ad7e4d0f103c07269aa8da3961e66a72feb9248978a94` | arbitrary-weight source-budget derivation; finite checks `2:26/3`, `3:118/7`, `4:534/109` |
| `rounds/274/verify.py` | `627610d3c9efba2f20191a234db7419ca994012dc7f504ed59dac40dde6804a8` | exited 0 |
| `rounds/275/report.md` | `1a4d893937ba51c689e15eb539d5bfa0209790cfa44620c2f448ffa2ac5a5cf4` | single-atom-union threshold analysis and sampling |
| `rounds/275/verify.py` | `202da2367810a2aa23a533e0b9c3922a3c9ed106e3a587ab8feebaf0b14b9ef0` | exited 0 |
| `rounds/276/report.md` | `60314dec4f5b6979b44adc1a301341d0809169ac813bd12aa9cfdc8140322c31` | weighted full-level-set ray bound, supercritical threshold |
| `rounds/276/verify.py` | `6c82bbb5002e4c8ae9537dc42b57cfdc709d83317e49a9b0bd193c110e940082` | exited 0; `1270` captured-source checks |
| `rounds/277/report.md` | `44c1bf50b920e2580c977925d22956e9e11adbc74176afd9f5973aff83ab79e5` | subcritical small-witness outer bound |
| `rounds/277/verify.py` | `c450400be3de017c3dd5c40516640934e1adc2c187b90f3499a8dc0a4296cd1c` | exited 0; `13343` witness checks |
