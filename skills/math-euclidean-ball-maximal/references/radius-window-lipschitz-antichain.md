# Lipschitz radius windows and exact finite antichains

Use this card when finitely many candidate observation sites have already
been assigned separated rational radius windows and one seeks the largest
weight realizable by a single radius field. It records Round 309 of the
local Euclidean-ball project at commit
`605ff414e983b6a98eef5e769497cbe8e3c02c12`. The source report and checker
have SHA-256 values
`b28c5136f83e3dcd8e42911ab78fb6949b6e09c0403e1e07bb7f82b6a892988a`
and `30e5ec9688544d25a39dcfaf590603f6a4c4f6350a5d8787c30e6cfa9421ee7e`.

## Exact finite selection

Let a finite site set have scalar coordinates \(x_i\), nonnegative weights,
and pairwise separated closed windows \([a_v,b_v]\subset(0,\infty)\) at
each site. A field has Lipschitz slope \(h\) when

\[
 |r(x)-r(y)|\le h|x-y|.
\]

For two window vertices define

\[
 v\prec w\quad\Longleftrightarrow\quad b_v+h|x_{i(v)}-x_{i(w)}|<a_w.
\tag{1}
\]

This is a strict partial order. A collection can be met simultaneously by
one field exactly when it is an antichain. For a selected antichain use

\[
 r(x)=\min_{v}\{b_v+h|x-x_{i(v)}|\}.
\tag{2}
\]

At each selected site it belongs to the selected closed window. Thus the
largest one-field site weight is the maximum weight antichain. The supplied
checker obtains that optimum by an exact rational minimum cut. It creates one
left and one right copy of each window, gives both incident source or sink
edges the site weight, and gives every comparability edge capacity strictly
larger than the total weight. The source-reachable left copies together with
the nonreachable right copies recover an antichain. Its weight equals total
weight minus the exact cut capacity.

For strict open windows, replace the strict comparison in (1) by \(\le\).
For a finite open antichain every relevant gap is positive. Shrink all
windows inward by one common positive rational margin below the widths and
gaps, then apply (2). The checker prints that margin. An equality case is
therefore compatible for closed windows and incompatible for open ones.

## R309 planar example

The source example has slope \(h=1/100\), site coordinates
\(1/5,104/5,208/5\), and site weights
\(1/500,1/250,3/500\). Its radius windows are

\[
[1/4,1],\ [7/5,2],\ [9/10,1],\ [9/5,2].
\]

The maximum single-field weight is \(1/125\), selected by the large first
window and the third window. Two constant fields attain the total area
\(3/250\). In the underlying atom model these windows are checked by strict
mass inequalities. The interval selector itself takes the windows as input.

## Reproduction and boundary

```sh
python3 -B scripts/check_radius_window_antichain.py \\
  --input examples/radius-window-antichain-r309-positive.json
python3 -B scripts/check_radius_window_antichain.py --self-test
```

The finite certificate accepts scalar rational locations and a supplied
Lipschitz slope. It does not derive windows from a measure, prove the grid
convergence theorem, choose a useful seminorm, or bound a full maximal
superlevel set.
