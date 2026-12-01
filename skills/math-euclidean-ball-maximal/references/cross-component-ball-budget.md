# Exact cross-group ball volume budget

Fix a finite positive atomic measure in Euclidean dimension \(n\) and one
threshold \(\lambda>0\). Put \(\rho_i=(w_i/(\lambda\omega_n))^{1/n}\).
Join distinct vertices when
\[
 |a_i-a_j|^2<s^2(\rho_i^2+\rho_j^2),\qquad s>1 .
\]
Use groups that keep both ends of every edge together. They can be the
connected components. Supply an independently certified upper bound \(\chi\)
on the fractional chromatic number. An ordinary proper coloring supplies
its color count as an upper bound. All volume ratios below use the total
mass \(W\) at the original global threshold.

For \(1<\eta<q<b<s\), choose \(B>b\), a rational \(q_0>1\) with
\(q_0^2\le q^2(1-q^2/(4B^2))\), and an integer \(M\) with
\(\eta^M\ge B/b\). The small atoms in any radius-\(r\) ball have
\(\rho_i\le r/b\). Per independent set, their normalized mass relative to
\(r^n\) is at most
\[
 \epsilon_0=2(n+1)\frac{s^2}{s^2-q^2}
 \left(q_0^{-n}+M(\eta/q)^n\right).
\]
The first term bounds the very small radii by the bounded multiplicity of
caps on a lifted sphere. The second covers the intermediate radii by \(M\)
multiplicative bands. Fractional coloring gives
\(\epsilon=\chi\epsilon_0\) for the entire input. A lower certified \(q_0\)
and a larger certified \(M\) preserve the upper-bound direction.

If \(\epsilon<1/2\), choose \(1<t<s/b\), and set
\[
 K=\frac{s^2}{s^2-b^2},\qquad
 H=2(n+1)\frac{(s/b)^2}{(s/b)^2-t^2},\qquad
 F^n=\frac{K\chi}{1-\epsilon}.
\]
A global strict witness outside every group level set at
\((1-\epsilon)\lambda\) needs two large atoms from different groups.
Choose one with largest \(\rho_i\) and use the two enlarged balls with
radius \(F\rho_i\). The distance-tail integral bounds the sum of their
volumes. The resulting certified conditional calculation is
\[
 \frac{\lambda}{W}
 \left|\{MP>\lambda\}\setminus
 \bigcup_g\{MP_g>(1-\epsilon)\lambda\}\right|
 \le 2nH\chi (F^n)^2 t^{-n}.
\]
Compute \(F^n\) directly, avoiding any approximate \(n\)-th root.
The group comparison uses the lowered threshold even if \(\epsilon\) is
very small. A graph family with \(\chi\) increasing with dimension needs
both error terms to remain controlled. The single-source ball union and
the entire level set are separate volume quantities.

## Reproduce the arithmetic

Use the source directory of this skill. All non-integer quantities are
rational strings.

~~~sh
python3 -B scripts/check_cross_component_ball_budget.py --input examples/cross-component-ball-budget-positive.json
python3 -B scripts/check_cross_component_ball_budget.py --input examples/cross-component-ball-budget-rejected.json
~~~

The positive example has \(n=128,\chi=2\). It verifies
\(\epsilon<2^{-21}\) and spill below \(1/256\). The second uses the
same constants at \(n=16\), where the small-atom estimate cannot
justify this transfer. The program handles the conditional arithmetic.
Supply the actual separation graph, grouping and coloring proof before
using the bound on a measure.

Source R313 at 0b7f589 and R314 at 97e60f8, in the Euclidean-ball project.
The finite graph and source verifier outputs are distinct from the analytic
volume bound. The source R314 finite grid verifies that cross-group
exception points can occur.
