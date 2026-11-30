# Affine-action multiplicity certificate

Source: OpenAI, *The additive indecomposability of the primes*, SHA-256
`2c4ec07457be59763b37d2197852341a7e6615e419982f9f3705c5f3a94c2c3f`,
physical pp. 48--49, equations (6.15)--(6.16).

For an odd prime `q` and a supplied rational-valued `G:F_q→Q` with `G(0)=0`
and probability-normalized squared norm at most one, the script
`scripts/check_affine_action_multiplicity.py` expands

`T F(t) = q^{-1} sum_{r in F_q^×} G(r) F(r-r²t)`.

For each ordered pair `(r,s)` it records the affine action in `T* T`,

`t |-> (s/r)² t + s-s²/r`.

Every nonidentity affine action has at most two such representations. The
checker verifies this multiplicity, the exact operator expansion, the
coefficient square estimate from (6.16), and its finite-dimensional
mean-zero Hilbert--Schmidt consequence. It uses rational `G` values to keep
the complete finite computation exact.

Run the positive fixture with

```sh
python3 scripts/check_affine_action_multiplicity.py examples/affine-action-multiplicity-positive.json
```

The rejected fixture deliberately asserts the false upper bound one on the
nonidentity representation multiplicity.

This is the finite affine-action calculation inside the proof of (6.14). It
does not establish the Fourier--Mellin bias `epsilon_q`, the local quartet
majorants, the tree comparison, or additive indecomposability of the primes.

## Fixed source

- Physical pp. 48, 49. Equations (6.15), (6.16). SHA-256 `2c4ec07457be59763b37d2197852341a7e6615e419982f9f3705c5f3a94c2c3f`. [The additive indecomposability of the primes](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/the-additive-indecomposability-of-the-primes-September-24-2026/paper.pdf)
