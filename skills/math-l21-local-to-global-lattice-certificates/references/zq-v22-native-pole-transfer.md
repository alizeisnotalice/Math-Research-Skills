# Native pole witnesses from two rational points

Version 22, Lemma V22.2.1 (physical p. 13), uses the positive input \(d\)
with \(0<d<1\), square reduced denominator, \(d/7\) a square in \(\mathbb Q_2\), and
\(v_2(d)\geq4\). Its output is a rational solution of
\[
e^2+dp^2=1,\qquad UV=e(1-d),\qquad U^2-V^2=dq^2.
\]

If \(1-d=\eta^2\), use \((e,p,U,V,q)=(1,0,\eta,\eta,0)\).
Otherwise supply positive integers \(n,k\), \(1-d=k\eta^2\), and points
with nonzero ordinate on \(E_n\) and \(E_{nk}\), where
\(E_D:y^2=x^3-D^2x\). The script verifies the curve equations and the
square classes. The local condition on \(d\) requires even \(v_2(d)\)
and odd unit congruent to 7 modulo 8. The two abscissas are tested
separately against the full rational square class of \(d\).
Scale the second point by
\((x,y)\mapsto(\eta^2 x,\eta^3 y)\). Write the first and the rescaled
second abscissas as \(d a_1^2,d a_2^2\). With the respective ordinates
\(y_1,y_2\), the conversion is
\[
e=\frac{n}{da_1^2},\quad p=\frac{y_1}{d^2a_1^3},\quad
U=\frac{a_2}{a_1},\quad V=\frac{e(1-d)}{U},\quad
q=\frac{y_2}{d^2a_1^3U^2}.
\]
The code recomputes all three residuals over \(\mathbb Q\).

Run from this skill's directory.

```sh
python3 -B scripts/check_zq_v22_native_pole_witness.py examples/zq-v22-pole-curve-pair.json
python3 -B scripts/check_zq_v22_native_pole_witness.py examples/zq-v22-pole-square-complement.json
```

The first example uses \(d=112/225\) and the points for \(n=21,k=113\)
from Bhargava–Burungale p. 5. The second uses \(d=112/841\) and the direct
square-complement branch. The case \(d=240/3721=15(4/61)^2\)
also uses that branch, with \(1-d=(59/61)^2\). Its global class is 15
and its dyadic class is 7. To check an existing six-tuple use the
[local valuation obstruction](zq-v22-local-valuation-obstruction.md).

The conditional construction consumes supplied points. To invoke the
existence result, additionally check the squarefree twist and mutual
quadratic residue conditions of Theorem 2.3. See the
[dependent theorem and finite data](bhargava-burungale-2026-monsky-source-ledger.md).
The full arithmetic and Lean scopes are given in the
[release evidence](zq-v22-release-evidence.md).

[Frozen Version 22](https://github.com/elliotglazer/diophantine-z-q/releases/tag/quartic-175-version-22) · [Bhargava–Burungale arXiv v2](https://arxiv.org/abs/2611.16130v2)
