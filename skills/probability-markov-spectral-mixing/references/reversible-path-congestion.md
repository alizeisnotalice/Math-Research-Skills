# Exact path congestion for a finite reversible chain

Supply a rational row kernel \(P\) on at least two states and a positive probability
law \(\pi\) satisfying detailed balance. The tool checks these with the same input logic
as the finite Chernoff and stationary-increment tools. Write \(Q(x,y)=\pi(x)P(x,y)\).
Every ordered pair of distinct states needs a path of positive conductance. Either
supply a rational mixture of paths per pair or let the tool select one via breadth-first
search. A valid full set of routes certifies irreducibility.

For a directed edge \(e\), choose either the resistance \(r_e=1/Q(e)\) or the unit
metric \(r_e=1\). Set \(r(\gamma)=\sum_{e\in\gamma}r_e\). With \(w_{xy,\gamma}\) the
relative weight of path \(\gamma\) for pair \((x,y)\), the certificate is
\[
 C_*=\max_e\frac{\sum_{x\ne y}\pi(x)\pi(y)\!
           \sum_{\gamma\ni e} w_{xy,\gamma}r(\gamma)}
                    {r_e Q(e)},\qquad 1-\lambda_2(P)\ge 1/C_* .
\]
Indeed, Cauchy–Schwarz gives
\((f(x)-f(y))^2\le r(\gamma)\sum_{e\in\gamma}(df(e))^2/r_e\).
Average over routes per ordered pair and use
\(\operatorname{Var}_{\pi}(f)=\tfrac12\sum_{x,y}\pi(x)\pi(y)(f(x)-f(y))^2\).
The resulting bound is \(C_*\langle f,(I-P)f\rangle_\pi\).
Resistance and one path per pair recover Diaconis–Stroock, Proposition 1.
[Published source](https://doi.org/10.1214/aoap/1177005980)

The tool emits an absolute-gap lower bound if every holding probability is at
least \(1/2\). In that case \(2P-I\) is also reversible stochastic, so \(P\) has
nonnegative spectrum. For the deterministic two-state flip it returns right gap
lower bound \(2\) and leaves the absolute-gap field null.

## Call the checker

```sh
python3 -B scripts/certify_reversible_path_gap.py --input examples/path-gap-cycle-flow.json
```

The JSON fields are `transition`, `stationary`, and optionally
`edge_metric` (default `resistance`).
Supply `routes` as records with zero-based `source`, `target`, and
`paths` values. Each path has distinct `vertices` in order and
positive rational `weight`. The weights within each pair must sum to one.
Leave out `routes` to select an automatic route.
The default `routing` is `breadth_first`. Choose `uniform_shortest` to
split each ordered pair uniformly over all its shortest paths. This computes
path counts and aggregate metric lengths along shortest-path layers. For an
edge \(u\to v\) on a shortest \(x\)-to-\(y\) path, each shortest prefix to \(u\)
combines with each shortest suffix from \(v\). The sum of the concatenated
lengths uses the two path counts, their aggregate lengths, and \(r_{uv}\).
These sums represent the entire path family in compressed form.
An optional `target_gap_lower` triggers a lower-bound comparison. Exit 0
means a valid certificate meets the target, or no target was supplied. Exit 1
means its bound falls below the target. Exit 2 rejects invalid input.

On the half-lazy four-cycle the supplied split routes reduce directed congestion
from \(5\) for the breadth-first choice to \(3\). This raises the certified
gap from \(1/5\) to \(1/3\); the chain's gap is \(1/2\).
The split routes are optimal for this path bound on the four-cycle under either
metric. Every positive off-diagonal conductance is \(1/16\). Summing the eight
directed normalized loads then counts the expected squared path length for each
ordered pair. There are eight ordered neighboring pairs and four ordered
opposite pairs, so the total is at least \(8+4\cdot 2^2=24\).
The maximum normalized load is at least \(24/8=3\), and the split routes attain it.

The [earlier three-state and nonreversible demonstrations](../../probability-spectral-perturbation-certificates/references/diaconis-stroock-path-bound.md)
remain reachable through their old command.
