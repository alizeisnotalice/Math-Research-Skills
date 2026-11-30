# Full-frontier Penrose power gate (Family 260)

This is a narrow, exact-arithmetic interface shared by two current OpenAI
Family-260 manuscripts.  The source papers are treated as current statements;
the local PDFs below were hash-checked before this card was written.

## Common numerical endpoint

Let `n >= 3`, `k = n-1`, `d = n-2`, and let
`omega = H^k_delta(S^k)`.  Under the source-specific hypotheses for a complete
asymptotically flat Riemannian exterior with a **full** compact frontier,
nonnegative integrable scalar curvature, and an outer- and locally
perimeter-minimizing frontier, the common numerical endpoint is

```
m >= (1/2) (A / omega)^(d/k).
```

For a caller-supplied exact rational value of the normalized ratio `A / omega`,
this is checked without roots or floating point:

```
(2m)^k >= (A / omega)^d.
```

`scripts/check_full_frontier_penrose_power_gate.py` checks precisely that
cleared inequality.  In `transfer_necessary` mode it substitutes
`m = source_energy + additive_energy_loss` and
`A / omega = area_retention * source_area_over_unit_sphere_area`.  Passing only says that
the supplied numerical transfer bounds are compatible with this endpoint.  It
does not establish the transfer, the Riemannian hypotheses, a dominant-energy
condition, trapping, asymptotics, or any spacetime Penrose conclusion.

## Sources checked locally

1. *Conformal flow and the Riemannian Penrose inequality with minimizing
   frontiers* (OpenAI, 27 Sep 2026), [fixed PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/paper.pdf), SHA-256
   `d49778ad5b338b573424e49f07cc0f73af92d5bff4c9ffa16ae34d3ccf20853c`.
   Physical p. 4, Theorem 1.1, states the displayed endpoint with its smooth
   extension, scalar-curvature, one-end decay, outer-minimizing, local
   perimeter-minimizing, and singular-frontier hypotheses.  Physical pp. 6--8
   define the full enclosure/perimeter, retain all contact area, and explain
   detachment from a strict inner barrier.

2. *The spacetime Penrose inequality and enclosing area* (OpenAI, 27 Sep
   2026), [fixed PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf), SHA-256
   `9bb0c350914915db56195840fc40dc31c8ee792628d488148a66f86940d1e35d`.
   Physical pp. 8--9, Theorems 2.2--2.3, use that Riemannian endpoint after a
   source-specific deformation whose mass and full-frontier area have explicit
   one-sided bounds.  Physical p. 10 gives the Schwarzschild--Tangherlini
   sharpness normalization `A_min = omega (2M)^(k/d)`.

The first paper gives a Riemannian theorem.  The second is a spacetime-to-
Riemannian reduction and carries additional prepared-exterior, DEC, boundary,
and deformation assumptions.  Those two roles must not be interchanged.

## Examples

```sh
python3 scripts/check_full_frontier_penrose_power_gate.py \
  examples/full-frontier-penrose-power-endpoint-valid.json
python3 scripts/check_full_frontier_penrose_power_gate.py \
  examples/full-frontier-penrose-power-transfer-rejected.json
```

The first has equality in dimension three after its normalized area ratio is
supplied exactly.  The second exits nonzero: even if its proposed
transfer bounds were otherwise valid, their finite numerical values are
incompatible with the stated endpoint.
