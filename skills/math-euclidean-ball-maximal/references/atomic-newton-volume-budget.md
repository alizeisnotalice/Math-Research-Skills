# Strict finite block Newtonian volume budget

This finite atomic certificate uses physical rational margins.  Let
`tau = alpha*omega_d`, where `d >= 3`, and let the input atoms be partitioned
into positive measures `P_i` supported in the closed balls
`Bbar(c_i,A_i)`.  For a physical margin `h_i>0`, remove the open balls
`B(c_i,A_i+h_i)` and put `W=sum_i P_i(R^d)` and

\[
 M=\sum_i \frac{P_i(\mathbb R^d)}{h_i^2}.
\]

For an exterior point having a strict centered-ball witness of radius `r`, a
block met by that open witness has `r>h_i`.  With
\(\nu=\sum_i h_i^{-2}P_i\), positivity of the Newton kernel gives

\[
 U_\nu(x)>r^{2-d}r^{-2}P(B(x,r))>\tau.
\]

Use the classical Newtonian level-set estimate obtained from capacity and
isocapacity,
\[
 |\{U_\nu>\tau\}|\le \omega_d(M/\tau)^{d/(d-2)}.
\]
The open-block cover has alpha-volume at most
\(\tau\sum_i(A_i+h_i)^d\).  Consequently the conditional certificate is

\[
 \frac{\alpha|\{M_B^c\mu>\alpha\}|}{W}
 \le \frac{\tau}{W}\left[
 \sum_i(A_i+h_i)^d+\left(\frac{M}{\tau}\right)^{d/(d-2)}\right].
\]

The script avoids evaluating the fractional power.  For a rational proposed
cap `K`, let `R=K*W-tau*sum_i(A_i+h_i)^d`.  It accepts exactly when
`R >= 0` and

\[
 R^{d-2}\tau^2\ge M^d.
\]

Thus all geometry, partition checks, and cap arithmetic are finite and exact
over the rationals.  It does **not** prove the classical level-set inequality,
compute a maximal level set, or extend a finite certificate to arbitrary
measures.

Run:

~~~sh
python3 scripts/certify_atomic_newton_volume_budget.py --self-test
python3 scripts/certify_atomic_newton_volume_budget.py \
  --input examples/atomic-newton-budget-accepted.json
~~~

## Source boundary

De Philippis, Marini, and Mukoseeva, *The sharp quantitative
isocapacitary inequality*, arXiv:1901.11309, is the primary modern reference
for the quantitative isocapacitary context.  The arXiv record inspected for
this distillation identifies its current record as v1, submitted 2019-01-31.
No matching original PDF or local source card was found in the supplied local
literature archive during this wave, so this is a bibliographic/contextual
reference, not an archived-source adoption or a verification of a local PDF.
