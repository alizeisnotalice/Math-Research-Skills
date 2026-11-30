---
name: math-tree-outer-connected-domination
description: Compute and certify the total outer-connected domination number of a finite tree, including a minimum witness and the source lower bound.
---

# Tree total outer-connected domination

Use this skill for a finite simple tree when every vertex must have a neighbour in a dominating set and the induced complement must be connected. The source convention admits an empty complement, so the whole vertex set is a feasible total outer-connected dominating set for every tree with at least two vertices.

Run the exact dynamic program on a JSON object containing `n` and an edge list.

```sh
python3 scripts/tree_outer_connected_domination.py examples/path-seven.json
```

It verifies the tree, returns a minimum set `D`, validates total domination and the connected complement, and checks Cyman's bound `ceil(2*n/3)`. The dynamic program uses that, relative to a rooted tree, a connected complement has at most one component below a dominating vertex. It retains only a constant number of states per child and reconstructs a witness with back-pointers, so it runs in linear time and avoids recursion depth on long paths.

For a separate implementation check, enumerate every labelled tree through order six and compare each dynamic-program value against all vertex subsets.

```sh
python3 scripts/tree_outer_connected_domination.py --self-test --maximum-n 6
```

The script checks finite trees and the stated numerical lower bound. It does not construct the paper's extremal family, characterize equality, or transfer the result to non-trees. Read [the source statement and convention](references/cyman-2010-tree-domination.md) when citing the bound or its equality cases.
