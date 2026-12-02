# Exact finite same-scale core certificate (R317)

`scripts/check_near_neighbour_core.py` is a rational-arithmetic certificate for
the graph bookkeeping in round 317 of the read-only local record
`Math-Research-euclidean-20261011`, commit
`36235b1` (inspected 2026-12-01).  It deliberately has two distinct scopes.

For a supplied finite original graph `G`, every atom supplies its mass `w` and
`radius_n_power = rho^n`; the checker verifies exactly that
`rho^n = w/(lambda omega_n)`.  Given `b > 1`, it makes the projected graph
`H` by retaining precisely the supplied `G` edges satisfying

    max(rho_i^n, rho_j^n) <= b^n min(rho_i^n, rho_j^n).

This is the exact n-power form of `max(rho_i,rho_j) <= b min(rho_i,rho_j)`;
no floating-point roots are used.  The output preserves the supplied G and its
original fractional-chromatic upper bound separately from H.  It reports both
weighted average degrees, a deterministic minimum-current-degree deletion
order for H, the induced earlier-to-later orientation and its maximum
outdegree, and checks the finite identity/bound

    D_H = sum_(i->j) (w_i+w_j)/W <= (1+b^n) degeneracy(H).

It also parallel-peels vertices of current degree below `core_threshold` in
the **original** G and reports the exact remaining K-core mass ratio.  This
matches the graph distinction in R317: the K-core statement concerns G, while
the same-scale accounting concerns H.

```sh
python3 -B scripts/check_near_neighbour_core.py --self-test
python3 -B scripts/check_near_neighbour_core.py --input examples/near-neighbour-core-filtered-triangle.json
```

The filtered-triangle fixture has radius n-powers `1,2,4` in dimension two and
`b=3/2`, so its original G is a triangle but H is only the path `a-b-c`:
`b^n=9/4` retains the ratios 2 and rejects 4.  It gives exactly
`D_H=9/7`, degeneracy 1, and a full 2-core in G.  The equal-scale path fixture
has an empty 2-core.  The final fixture rejects `b=1`.

The checker does **not** certify that supplied G came from Euclidean balls,
does not calculate the fractional chromatic number, and does not establish
the asymptotic R317 weak-type theorem or its constants.  Those claims require
the geometric and high-dimensional hypotheses in the source round.

For that analytic exponential-decay step, the finite condition `b > 1` is not
enough: substituting the orientation bound into the R316 lens term requires
`b*sqrt(5/8) < 1`, equivalently `5b^2 < 8` (as well as the source condition
`b^3 < s`).  Such a b can be chosen close to one, but this checker neither
chooses it nor turns the finite output into that asymptotic conclusion.
