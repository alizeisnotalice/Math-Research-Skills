---
name: probability-poset-counting-sampling
description: Count linear extensions and related finite poset families, derive entropy bounds, or build exact samplers; also use for finite graph-labeling peak constraints that admit a verifiable counting recurrence.
---

# Poset counting and exact sampling

Use this skill for a specified finite poset, graph-labeling peak family, or exact finite target distribution. State strict or weak order, graph or sequence peaks, endpoint and boundary convention, labels, and conditioning event. [Method guidance](references/method.md) gives the recurrence and proof obligations. Use [source cards](references/sources.md) only after matching the source convention. [Positive](examples/positive.md) and [negative](examples/negative.md) examples record finite scope and predicate failures.

For a supplied finite prerequisite relation, use `scripts/count_finite_poset_linear_extensions.py INPUT.json`. Its `elements` are distinct labels and every `precedence_edges` entry `[lower, higher]` means the strict comparison `lower < higher`; the edges need not be transitively closed. The tool first rejects a directed cycle, then counts topological orders by the order-ideal recurrence. It is an exact bounded finite computation with at most `2^n` memoized ideal states and `O(n 2^n)` elementary availability checks, not a polynomial-time claim. See [the finite-poset interface](references/finite-poset-ideal-count.md) for the recurrence, semantics, and scope.

For a fixed poset, count linear extensions with the ideal or maximal-element recurrence and weight exact-sampling branches by completion counts. For graph peaks, use the descending-order recurrence only after proving its state retains every future constraint. The direct strict-local-maximum predicate differs from source conventions that exclude vertices of degree zero or one.

For a two-row partition poset and an incomparable pair in different rows, use `scripts/certify_two_row_pair_order.py` when the pair has either Theorem 4.2 orientation. It checks the source's one-parameter blocking expansion against an independent finite ideal recurrence and returns the exact numerator and denominator of the pair-order probability. Read [the two-row certificate](references/two-row-pair-order.md) for its input conditions and exclusions.

A conjunction of comparisons can form one poset event. Peak constraints often contain disjunctions over neighbors, so they need not be linear extensions of one poset. An encoding by a union needs a disjointness proof or correct overlap weights. Keep exact counting, approximate counting, approximate sampling, and exact sampling distinct.

The free-boundary-square calculation covers only sizes 2, 3, and 4, with independent permutation enumeration through size 3 and one finite sampler trace. It does not yield a growing-square, torus, cycle, Eden-growth, regular-tree, or fixed-metric-subdivision theorem.

For an approximation of a finite uniform draw from a fixed number of fair bits, use [the fixed-bit budget calculation](references/fixed-bit-uniform-draw.md) to account for total variation and repeated draws.
