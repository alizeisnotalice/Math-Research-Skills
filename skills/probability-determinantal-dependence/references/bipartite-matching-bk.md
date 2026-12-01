# Finite bipartite matching BK certificate

## Verified source

András Mészáros, *A BK inequality for random matchings*,
*Combinatorics, Probability and Computing* **32** (2023), 151–157,
[doi:10.1017/S0963548322000189](https://doi.org/10.1017/S0963548322000189).
The published open-access PDF is the checked version (first online 22 July
2022; issue 32(1), January 2023).

- Physical p. 151, Theorem 1.1: for a **uniform** matching of a finite
  bipartite graph `G=(S,T,E)`, `B(M)=V(M) symmetric-difference S` has BK for
  increasing events.
- Physical p. 152, Theorem 1.3: the same statement holds when every edge has
  a positive weight and a matching has probability proportional to the product
  of its edge weights.
- Physical p. 152, Theorem 1.4: after conditioning on
  `V_plus subset B(M)` and `V_minus intersection B(M)=empty`, BK applies to
  the restriction of `B(M)` to the remaining vertex coordinates.
- Physical p. 152 and p. 157, Theorem 1.6: the uniform random
  **maximum-size** matching law has BK, obtained as a common-weight limit.
  This does not state a theorem for nonuniform weighted maximum matchings.

## Executable scope

`scripts/certify_bipartite_matching_bk.py` exhaustively enumerates a finite
simple bipartite graph by branching over each left vertex's unmatched choice or
one unused right neighbour; it visits valid matchings rather than all edge
subsets.  A JSON event is given by its antichain of minimal positive vertex
witnesses.  For an increasing event this is exact: `A square C` occurs exactly
when two such witnesses contained in the observed set are disjoint.  All
arithmetic is `fractions.Fraction` arithmetic.

The program computes the matching product weights, the exact normalizing mass,
`P(A)`, `P(C)`, `P(A square C)`, their product, and their slack.  It is an
instance certificate, not a new proof of the theorem.

The `all-matchings` mode implements the positive-rational weighted law and the
paper's **vertex-coordinate** conditioning.  It does not reinterpret a list
of forced/forbidden edges as Theorem 1.4.  The `maximum-cardinality` mode
requires common edge weights and no conditioning, exactly preserving the
published Theorem 1.6 scope.

It must not be used as a BK claim for an arbitrary determinantal point
process, weighted UST, general dependent set law, or any random set other than
this exact `B(M)` map.

## Fixtures

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/certify_bipartite_matching_bk.py \
  examples/bipartite-matching-bk-positive-k22.json
```

For `K_{2,2}`, the seven uniform matchings give the exact passing values
`P(A square C)=4/7 <= 30/49=P(A)P(C)`.  The second `K_{2,2}` fixture is a
negative **scope** fixture: it asks for nonuniform weighted maximum matchings
and must be rejected, rather than presenting an unsupported extension as BK.
The additional weighted, conditioned, and uniform-maximum `K_{2,2}` inputs
exercise, respectively, the positive-weight Theorem 1.3 law, Theorem 1.4's
vertex-coordinate conditioning, and the exact Theorem 1.6
maximum-cardinality scope.
