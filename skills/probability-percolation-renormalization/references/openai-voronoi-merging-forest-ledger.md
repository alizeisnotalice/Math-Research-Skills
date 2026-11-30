# Exact finite merging-forest ledger

`scripts/check_merging_forest_ledger.py` applies the finite part of the
merging-forest construction to rational planar sites and roots.  It identifies
the roots with one virtual sink, runs Kruskal through the supplied scale
window, and records the accepted ordinary edges.  The output gives the exact
telescoping ledger

`product A(u,v) = A(b,L)^k product A(ell,L)^(-1)`.

```bash
python3 scripts/check_merging_forest_ledger.py examples/merging_forest_ledger.json
python3 scripts/check_merging_forest_ledger.py examples/merging_forest_ledger_false_claim.json
```

The first fixture has four recorded edges.  The second asserts three and
therefore exits with status 1.

## Source fit and limits

*From critical crossings to quenched near-critical universality in Voronoi
percolation*, physical pp. 42--44, Proposition 5.1 and its proof, uses exactly
this virtual-sink Kruskal construction.  Its life intervals yield the displayed
telescoping product before arm estimates and leaf integration are applied.
This program checks only the supplied finite metric forest and formal ledger.
It supplies no four-arm bound, buffer independence, singular-integral bound,
quasi-multiplicativity, quenched statement, or scaling limit.

## Fixed local original

- [From critical crossings to quenched near-critical universality in Voronoi percolation](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/critical-crossings-quenched-near-critical-universality-voronoi-percolation.pdf), SHA-256 `164f1043f61eb5e74b7aabbc0a21d9c58783af253dc37b6a76288b7844d1a922`; physical pp. 42--44.
