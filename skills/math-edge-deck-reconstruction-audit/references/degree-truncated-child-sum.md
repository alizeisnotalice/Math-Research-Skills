# Degree-truncated rooted-tree child sum

This finite adapter uses Lemma 2.2(3) of Google Cogentic,
*Unconditional Edge Reconstruction of Simple Graphs of Linear Density*,
physical PDF pp. 8--10. The pinned local original is
`10_Google_Cogentic_2026-11-25/PDF/06_edge_reconstruction.pdf`, 47 physical
pages, SHA-256
`170b2fc1f241cc8325e0b5573d444e061b1b7bb8fb3083a3ac88cabd0ce4f196`.
The original was published in Google Research commit
[4a7bc8ab0bc7](https://github.com/google-research/google-research/commit/4a7bc8ab0bc770e71a259b7966c500496b99010a).

Let \(T_0\) be a rooted spanning tree in a finite simple graph \(G\), and
write \(c(u)\) for its child counts. For \(U'\subseteq\{u:c(u)\le D_1\}\),
\(D_1\ge1\), \(D_2\ge e\), and any vertex permutation \(\tau\), the source
gives

\[
\sum_{u\in U'}c(u)\log_2 d_G(\tau(u))
\le \left(\sum_{u\in U'}c(u)\right)\log_2D_2+
 D_1\frac{2m\log_2D_2}{D_2}.
\]

The checker accepts the exact integral subcase in which the integer
\(D_2\ge3\) divides \(2mD_1\). It verifies \(c(u)\le d_G(\tau(u))\) on the
selected set, then exponentiates the displayed inequality to the exact
integer comparison

\[
\prod_{u\in U'}d_G(\tau(u))^{c(u)}
\le D_2^{\sum_{u\in U'}c(u)+2mD_1/D_2}.
\]

Run from the skill directory.

```sh
python3 -B scripts/check_degree_truncated_child_sum.py \
  examples/degree-truncated-child-sum-positive.json
python3 -B scripts/check_degree_truncated_child_sum.py --self-test
```

The component checks only the finite child-sum estimate. It does not establish
deck equality, the non-reconstructibility hypothesis, the later multiscale
entropy obstruction, or the linear-density reconstruction theorem.
