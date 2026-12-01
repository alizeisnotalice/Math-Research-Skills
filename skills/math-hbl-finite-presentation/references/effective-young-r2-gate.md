# Exact effective gate for the planar Young datum

This auxiliary gate concerns the continuous Euclidean Brascamp--Lieb datum

\[
H=\mathbb R^2,\qquad \ell_1(x,y)=x,\quad \ell_2(x,y)=y,\quad
\ell_3(x,y)=x-y,\qquad q_1=q_2=q_3=2/3.
\]

It is based on Theorem 1.1 of Timothée Bénard and Weikun He, *Effective
Brascamp--Lieb inequalities*, arXiv:2511.11091v2 (2026-04-09), physical
pp. 3--4; the passage from the localised theorem to that theorem is proved
on physical p. 19, §5.2.  The paper defines an \(\alpha\)-perceptive datum by
requiring, for **every** Euclidean subspace \(W\),
\[
\sum_jq_j\operatorname{rk}_{\alpha_j}(\ell_j|_W)\geq\dim W,
\]
where the essential rank counts singular values strictly greater than the
threshold.  This is a continuous Euclidean condition, not the finite graph
presentation condition checked by `hbl_presentation_check.py`.

For a common rational threshold \(\alpha>0\) with \(5\alpha^2<1\), the
script supplies an elementary proof of perceptivity.  For a unit vector
\((x,y)\), two of \(|x|,|y|,|x-y|\) cannot be at most \(\alpha\): if the
small pair contains \(|x-y|\), the third absolute coordinate is at most
\(2\alpha\), and otherwise the bound is even smaller.  Thus its squared norm
would be at most \(5\alpha^2<1\), a contradiction.  Every line therefore
has at least two restricted maps of essential rank one.  The full plane and
zero subspace are checked directly.

The scaling identity is \(3(2/3)=2\), and the entropy factor in Theorem 1.1
is \(E(D)=(2/3)^{-1}=3/2\).  The resulting certified sufficient bound is
\[
\operatorname{BL}(D)\leq 2^{2/2}(3/2)\alpha^{-2}=3\alpha^{-2}.
\]
For `--alpha 1/3` the output is the exact (non-sharp) upper bound \(27\).
The gate neither searches thresholds nor computes the optimal constant.
