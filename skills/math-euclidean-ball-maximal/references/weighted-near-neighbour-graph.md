# Exact finite weighted near-neighbour graph

`scripts/check_weighted_near_neighbour.py` certifies a finite rational instance of the strict graph used in rounds 313--315 of the local read-only `Math-Research-euclidean-20261011` record (source commits `0b7f589d3252a884b34d01f24c7739382f70c585` and `db427092a24dba486fd7897b7296e709fa9d5096`, inspected 2026-12-01).

Each atom gives rational bounds `[L,U]` for its squared critical radius. The script verifies `L^n <= (w/(lambda omega_n))^2 <= U^n`. It calls a pair an edge only when `d2 < s^2(L_i+L_j)`, a nonedge only when `d2 >= s^2(U_i+U_j)`, and otherwise reports `unresolved`. Thus equality remains a nonedge and an ambiguous pair is never silently a nonedge.

With no unresolved pairs it reports components, maximum degree, and a forest decision. `require_forest: true` rejects a cycle and requires fully resolved pairs. This is a finite precondition check only, not an `n -> infinity` weak-type proof.

```sh
python3 -B scripts/check_weighted_near_neighbour.py --self-test
python3 -B scripts/check_weighted_near_neighbour.py --input examples/weighted-near-neighbour-path.json
```

The provided equality fixture certifies a nonedge, the interval fixture returns `partial-bounds`, and the cycle fixture exits nonzero.
