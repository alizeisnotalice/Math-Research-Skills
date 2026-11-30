---
name: probability-percolation-renormalization
description: Analyze iid percolation, finite-range block arguments, bootstrap closure, and random-host propagation only after matching the model, observable, and hypotheses to an exact source interface.
---

# Percolation and renormalization methods

Use this skill for percolation events and related growth models after fixing the site or bond law, dependence, graph and boundary convention, update rule and clock, observable, and parameter regime. Select a source interface from the [source index](references/sources.md), then verify its listed hypotheses. [Method routing](references/method.md), [positive cases](examples/positive.md), and [negative cases](examples/negative.md) distinguish a transferable theorem from a finite consistency check.

## Model gates

- Independent bond/site percolation, oriented percolation, dependent edge laws, and random initial sets have different inputs. Marginals do not give product-measure positive association.
- Vertex bootstrap, graph-bootstrap edge infection, weak saturation, and probabilistic zero forcing have different rules and clocks. A legal sequential edge order does not give a synchronous-round trajectory.
- Specify whether the assertion concerns a critical point, finite-set sharpness, one-arm decay, chemical distance, occupation, cluster size, extinction, or stabilization time.
- A block proof needs its block event, separation range, bad-contour estimate, and a map back to the original model. Large block marginals alone do not give iid domination.
- An enhancement proof needs the signed Russo derivative and a uniform pivotal-surgery comparison. Monotonicity in an enhancement parameter does not imply monotonicity in the base site parameter.

## Source-matched routes

For independent sharpness, retain the source's finite-set criterion and weighted Russo/BK inequalities. Finite-range couplings are additionally needed for the recorded spatial-decay conclusion. For block geometry, retain the exact iid block law, conditional domination, repair step, and cluster-mass estimate. For bootstrap or random-host arguments, retain the host, threshold, seed model, boundary layer, scale, and whether the conclusion is sequential or synchronous. The [source index](references/sources.md) gives the available scoped routes and their excluded branches.

For a finite dual-contour Ising interface or a finite tree factor with private centered bits, read [the contour and bit-realization contract](references/finite-ising-contour-realization.md) and preserve its boundary, positivity, tree, and pin-incidence assumptions.

For porosity of a nested M-adic limit set, match the retention model, survival event, and upper or lower porosity in the [Chen–Ojala–Rossi–Suomala citation](references/fractal-percolation-porosity-citation.md).

## OpenAI components

- [Annular screening and single-bit planar transfer](references/openai-wave4-pa3.md)
- [Finite percolation interfaces](references/openai-wave3.md)
- [Finite planar spin and percolation identities](references/openai-200-226.md)
- [Exact finite Ising--FK buffer certificate](references/openai-wave17-ising-fk-collar.md)
- [Exact finite FK cap completion and finite-energy certificate](references/openai-wave19-fk-finite-completion.md)
- [Exact FK two-pairing cap change](references/openai-wave19-fk-cap-change.md)
- [Finite two-through-band occupation gate](references/openai-wave25-fk-occupation-two-through.md)
- [Exact Voronoi merging-forest ledger](references/openai-voronoi-merging-forest-ledger.md)
- [Exact four-wall cap identity certificate](references/openai-voronoi-four-wall-cap.md)
- [O(n) annular multiscale frequency ledger](references/openai-on-multiscale-frequency-ledger.md)

## 文献复核采用的构件

- [Exact conditional bridge: additive gluing implies near-one gluing](references/additive-gluing-near-one.md)
