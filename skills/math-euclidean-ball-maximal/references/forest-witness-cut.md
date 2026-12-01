# Forest level cuts and clique-witness survival

This card checks the finite cut construction used in round 315 of the
Euclidean-ball project. It starts with a supplied weighted forest. A separate
geometric certificate must establish that the forest is the relevant
near-neighbour graph and that supplied cliques are the large-atom portions of
strict maximal-function witnesses.

## Exact finite construction

Choose one root in every component and orient each edge from its parent to its
child. For an integer `levels=L>=2`, delete the edges whose child depth is
congruent to `shift` modulo `L`. The checker enumerates all shifts.

Every vertex and its supplied positive mass remains in exactly one component
at every shift. A singleton witness survives all `L` shifts. A two-vertex
clique in a forest is an edge, which is deleted for exactly one shift and
survives with probability `(L-1)/L`. Forest cliques have no larger size.
The checker rejects non-clique witnesses.

Each retained component has at most `L` successive depth layers. If the
maximum degree is `Delta`, the elementary rooted-tree bound is
\[
 |C|\le(\Delta+1)^L.
\]
The checker also reports the sharper actual largest component of the supplied
instance. It keeps all masses, rather than deleting endpoint masses when an
edge is cut.

## Reproduction

Run from this skill directory.

~~~sh
python3 -B scripts/check_forest_witness_cut.py --input examples/forest-witness-cut-positive.json
python3 -B scripts/check_forest_witness_cut.py --input examples/forest-witness-cut-rejected-cycle.json
python3 -B scripts/check_forest_witness_cut.py --self-test
~~~

The positive path has seven vertices, depth modulus three, maximum degree two
and maximum retained component size three. Each edge witness survives two of
three shifts, while the singleton survives all three. The edge-cut averages
preserve the total weight exactly.

Its self-test also reconstructs the source's 121-vertex path with its
alternating test weights for `L=2,5,13`.  It checks every one of the 120 path
edge witnesses at every offset, the corresponding component-size maximum,
and conservation of the full mass in each cut.

Round 315 uses this finite mechanism after geometric large-atom and bad-set
estimates, then chooses a dimension-dependent `L`. The present tool neither
proves those analytic hypotheses nor claims the resulting weak-type bound.
The audited source verifier is at commit
`db427092a24dba486fd7897b7296e709fa9d5096` and checks a 121-vertex path
for levels 2, 5 and 13.
