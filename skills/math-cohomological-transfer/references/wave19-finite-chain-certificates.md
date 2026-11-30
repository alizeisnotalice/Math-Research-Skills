# Exact finite chain-transfer certificates

Use `scripts/check_finite_chain_transfer.py` when the supplied data have
already been reduced to finite based chain or cochain complexes.  It has three
modes, all using exact arithmetic.

- `mayer-vietoris-q` verifies a rational chain complex, basis-indexed
  subcomplexes `A` and `B`, levelwise coverage, and the Euler
  inclusion-exclusion identity.  It reports the homology dimensions of `A`,
  `B`, their basis intersection, and the union.
- `coboundary-f2` verifies \(\delta^2=0\) over \(\mathbb F_2\), computes
  finite cohomology dimensions, and can require specified degrees to vanish.
- `boundary-preserving-chain-map-q` verifies \(dF=Fd\) over \(\mathbb Q\)
  and that explicitly paired marked boundary basis vectors are fixed exactly.

For example:

```sh
python3 scripts/check_finite_chain_transfer.py examples/mayer-vietoris-circle-positive.json
python3 scripts/check_finite_chain_transfer.py examples/coboundary-filled-triangle-positive.json
python3 scripts/check_finite_chain_transfer.py examples/boundary-chain-map-positive.json
```

## Scope boundary

These are certificates for finite matrices and declared bases only.  They do
not construct an order complex, prove that a poset cover has the stated
homotopy type, establish coboundary expansion constants, recognize a CW pair
or an MU-null map, or turn a finite certificate into a stable or infinite
statement.  In particular, exact fixation of named basis vectors is only a
finite algebraic analogue of boundary retention.

## Locally checked source copies

- *Rational homology and Quillen's conjecture*, physical pp. 5 and 61.  The
  former fixes augmented order-complex chains over \(\mathbb Q\); the latter
  applies a reduced Mayer--Vietoris injection.  Local SHA-256:
  `62d7903055f1b292b960d3e893a770f3847d3b1b1e171f9124ac770652e06f2b`;
  Wave 15 inventory path:
  `02_Recent_Math_Papers/OpenAI/current/Rational-homology-and-Quillens-conjecture-September-24-2026/paper.pdf`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rational-homology-and-Quillens-conjecture-September-24-2026/paper.pdf).
- *Bounded-degree coboundary expanders in every dimension*, physical pp. 2,
  4, and 8.  These distinguish cocycles from coboundaries, define the finite
  coset complexes, and identify their orbit-chain complexes.  Local SHA-256:
  `a1d158719d5e92a2f98b118d03e11cfd699acc3600108c9dcdf838a2871e4530`;
  Wave 15 inventory path:
  `02_Recent_Math_Papers/OpenAI/current/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf).
- *Filtered products and boundary-preserving compression in complex
  cobordism*, physical pp. 1 and 3.  The source's compression conclusion
  retains every original boundary slot exactly.  Local SHA-256:
  `c47745026b3a083ca4b0af6972dc8cb230415c0061915621435300c85290daf5`;
  Wave 15 inventory path:
  `02_Recent_Math_Papers/OpenAI/current/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf`.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf).
