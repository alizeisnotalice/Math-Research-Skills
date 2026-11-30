# Delta-relaxed POA finite tree trace

Source. Ahmed Rashwan, *Refined Outer-Approximation Algorithms for Monotonic
Optimisation*, arXiv:2608.13694v1, physical pp. 8--12.  The local original has
SHA-256 `2004c934d1c055c87b75e8c77f28178d8a7a2f59bdc960d33b3defa63d77e3f7`.
The preprint's Lemma 2 and Theorem 2 are the exact source of this finite
checker. [arXiv record](https://arxiv.org/abs/2608.13694)

For a recorded rooted vertex tree in the box `[a,b]`, each child must be the
one-coordinate refinement `rho_i(s,z)` of its parent.  The partial-refinement
gate is strict, `s_i > z_i + delta`.  Hence every edge loses more than `delta`
in coordinate sum.  Along a root-to-leaf path with `k` nodes, telescoping gives

\[
  \sum_i (b_i-s_{k,i})>(k-1)\delta.
\]

The trace checker therefore verifies the source bound

\[
 D=\left\lfloor\frac{\lVert b-a\rVert_1}{\delta}\right\rfloor+1,
 \qquad
 N=\begin{cases}D,&n=1,\\(n^D-1)/(n-1),&n>1.\end{cases}
\]

for the depth and the number of distinct vertices available for maximal-node
iterations.  It uses exact rational arithmetic.

```sh
python3 -B scripts/check_delta_relaxed_tree.py examples/delta-relaxed-tree-positive.json
python3 -B scripts/check_delta_relaxed_tree.py examples/delta-relaxed-tree-rejected.json
```

The second fixture reaches the threshold exactly and is rejected because the
source requires a strict refinement inequality.  This checker does not verify
normality of `G`, co-normality of `H`, exact projection onto `G_delta`, pruning,
candidate feasibility, objective ordering, or relaxed optimality.  Those are
the caller's source-specific obligations before the tree count applies.
