# Spanning-tree degree-product certificate

This finite certificate uses Google Cogentic, *Unconditional Edge
Reconstruction of Simple Graphs of Linear Density*, physical PDF pp. 8--10,
Lemma 2.2(2). The local original is
10_Google_Cogentic_2026-11-25/PDF/06_edge_reconstruction.pdf, 47 physical
pages, SHA-256
170b2fc1f241cc8325e0b5573d444e061b1b7bb8fb3083a3ac88cabd0ce4f196.
Google Research first published it in fixed commit
[4a7bc8ab0bc7](https://github.com/google-research/google-research/commit/4a7bc8ab0bc770e71a259b7966c500496b99010a).
The Google Research master README was checked on 2026-11-30 and still lists
the paper. This record pins the local original and does not treat the
unversioned master link as byte-identical source evidence.

For a connected finite simple graph \(G\), choose a rooted spanning tree
\(T_0\), and let \(c(u)\) be its child counts. The source bounds the
permutations \(\sigma\) that map every tree edge into \(G\) by

\[
 \left|\Sigma_G(E(T_0))\right|
 \le |V(G)|\max_{\tau:\ c(u)\le d_G(\tau(u))}
      \prod_{u\in V(G)}d_G(\tau(u))^{c(u)}.
\]

The script enumerates both sides for supplied graphs on at most eight
vertices. It separately obtains the left side by recursive injective
tree-image construction, so the output checks the finite counting map as
well as the degree-product inequality.

~~~sh
python3 -B scripts/check_spanning_tree_embedding_bound.py \
  examples/spanning-tree-bound-cycle4.json
python3 -B scripts/check_spanning_tree_embedding_bound.py --self-test
~~~

The result has no edge-deck collision premise. It does not derive the
Möbius lower bound for a hypothetical collision, the density obstruction, or
the paper's linear-density reconstruction theorem.
