# Finite deterministic coarse-graining

For a finite state set \(X\), strictly positive rational law \(p\),
similarity matrix \(K\), and map \(f:X\to Y\), set \(q=f_\#p\).  On the
nonempty image of \(f\), the checker constructs
\[
 K_Y(y,y')=\max\{K(x,x'):f(x)=y,\ f(x')=y'\}\quad(y\ne y'),
 \qquad K_Y(y,y)=1.
\]
Every input state has positive mass, so the posterior essential supremum in
the finite specialization is this maximum.  Its pullback dominates \(K\).
Consequently, if
\[
 \tau_X(x)=\sum_{x'}K(x,x')p(x'),\qquad
 \tau_Y(y)=\sum_{y'}K_Y(y,y')q(y'),
\]
then \(\tau_Y(f(x))\geq\tau_X(x)>0\) for every \(x\).  Monotonicity of
\(-\log\) gives
\[
 H_K(p)\geq H_{K_Y}(q).
\]

The program uses `fractions.Fraction`.  If \(D\) is a common denominator of
the masses and \(e_x=Dp_x\), it returns the rational number
\[
 R=\prod_x\left(\frac{\tau_Y(f(x))}{\tau_X(x)}\right)^{e_x}\geq1,
 \qquad D\bigl(H_K(p)-H_{K_Y}(q)\bigr)=\log R.
\]
This avoids treating a floating logarithm as proof of the entropy comparison.

## Example

```sh
python3 -B scripts/certify_finite_similarity_coarse_graining.py \
  examples/three-state-coarse-graining.json
```

The input has three equally likely states, merges `a,b` to `u`, and has
off-diagonal similarities \(1/2,1/4,3/4\).  The input typicalities are
\((7/12,3/4,2/3)\), while the pulled-back output typicalities are
\((11/12,11/12,5/6)\).  The exact certificate is
\(3(H_K-H_{K_Y})=\log(605/252)\).

## Source scope

Joseph Samuel Miller, *Similarity-Sensitive Entropy under Representation
Change and Inference*, arXiv:2601.03064v2, 2026.  The local manuscript is
26 physical pages.  Definition 3.1 and Theorem 4.1 on physical pp. 5--8 give
the posterior-induced kernel and coarse-graining comparison.  Section 4.3,
physical p. 9, gives the finite max-over-fibres specialization.  This skill
independently checks the stated finite rational identities and remains limited
to a deterministic map and positive finite masses.  [Primary source](https://arxiv.org/abs/2601.03064)
