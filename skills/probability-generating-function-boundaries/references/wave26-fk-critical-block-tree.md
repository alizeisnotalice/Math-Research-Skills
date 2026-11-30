# Critical FK block-tree transfer

Source: OpenAI, *Brownian continuum random tree limits of finite Fortuin--Kasteleyn maps above four*, SHA-256 0d730ea9a40f1505b3f3bb2fdd401859cae09c2a69b1bea5d4b6d9aa86d5c0af, physical pp. 14--17, Sections 4.1--4.3, equations (4.1)--(4.8), Lemma 4.1, Lemma 4.2, and Proposition 4.3.

## Fixed source model and transfer

Fix \(q>4\), put \(t=\sqrt q\), and let \(a(M)\) be the source's
decoration-summed rooted-map weight. Nontrivial blocks are the rooted one-loop
map and rooted nonempty connected loopless maps with at least two vertices and
no separating vertex. If \(b_m\) is their total \(a\)-weight at \(m\) edges,
then \(b_1=2(1+t)>0\). A block with \(m\) edges has exactly \(2m\)
individually ordered corners.

The unique corner decomposition and one-vertex multiplicativity give
\[
T(z)=\Phi(zT(z)^2),\qquad
\Phi(y)=1+\sum_{m\ge1}b_my^m.
\]
The paper additionally proves endpoint inputs from its word representation.
Namely, for its \(u>0\), \(T(u)<\infty\) and the source's lower bound on the
derivative holds. These facts are essential. They imply, with
\(\tau=T(u)\) and \(v=u\tau^2\),
\[
\Phi(v)=\tau,\qquad 2v\Phi'(v)=\Phi(v),\qquad \Phi''(v)<\infty.
\]
This conclusion uses nonnegative coefficients and does not require analytic
continuation through \(v\).

Define
\[
p_{2m}=\frac{b_mv^m}{\Phi(v)}\quad(m\ge0),\qquad p_{2m+1}=0,
\]
where \(b_0=1\). The endpoint identities show exactly that these masses sum
to one and that their offspring variable satisfies
\[
\mathbb E\xi=1,\qquad
0<\operatorname{Var}(\xi)=1+
\frac{4v^2\Phi''(v)}{\Phi(v)}<\infty.
\]
For a node with \(2m>0\) children, choose a rooted size-\(m\) block \(B\) with
probability \(a(B)/b_m\), retain its ordered child corners, and treat a leaf
as a trivial insert. Conditional on a tree size \(N=2n+1\), each resulting
map has a common tilt factor times \(a(M)\). Thus its map marginal is the
finite FK map marginal of the source. The odd-size condition is structural,
since each node has an even number of children.

## Gates and exclusions

- Do not infer criticality from the substitution identity alone. The finite
  endpoint and square-root derivative hypotheses are used by Lemma 4.2.
- Do not drop empty corner inserts. They are leaves and are needed both for
  \(N=2n+1\) and for the exact conditional law.
- Do not replace the shape-dependent FK block weights by size-only weights.
  The conditional block mark is part of the construction.
- This card supplies the finite marked-tree law only. The CRT conclusion also
  uses the source's conditioned-tree and metric-mark arguments on physical
  pp. 17--23. No generic CRT or exponential-moment claim is transferred.

## Independent finite calculation

The checker scripts/check_fk_block_tree_transfer.py works over Fraction. The
included diagnostic uses \(\Phi(y)=1+8y\) and \(v=1/8\), so it is an exact
finite one-block algebra check with \(p_0=p_2=1/2\). It intentionally is not
the FK coefficient sequence, whose higher block coefficients are not supplied
to the checker. It verifies the displayed normalization, criticality,
variance, and equal conditional shape weights at a chosen odd tree size.
