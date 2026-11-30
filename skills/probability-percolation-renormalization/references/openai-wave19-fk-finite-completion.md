# Exact finite FK cap completion and finite-energy certificate

`scripts/fk_finite_completion_certificate.py` takes a finite random-cluster
graph with rational positive edge odds, `q >= 1`, a boundary partition, a
revealed edge state, and a requested finite open/closed completion.  It
enumerates every remaining exterior configuration exactly and reports the
minimum conditional probability of that completion.  It also checks the
finite-energy lower bound

`product(open e: v_e/(q+v_e)) product(closed e: 1/(1+v_e))`.

Run the positive replay:

```bash
python3 scripts/fk_finite_completion_certificate.py examples/fk_finite_completion.json
```

The bundled critical `q=1`, odds-one square fragment reports an exact minimum
of `1/4`, matching its finite-energy product bound.  The intentionally false
`1/2` lower-bound claim in `examples/fk_finite_completion_false_claim.json`
exits nonzero.  This is a rejection of a numerical finite completion claim,
not a counterexample to the source result.

## Source fit and limits

In *Square-lattice FK interfaces and nested loops for 1 <= q < 4*, physical
pp. 9--10, Lemma 2.1 identifies the positive-cap tile loop law with the
critical FK law and says that a common subdomain has the induced-partition FK
conditional law.  Physical p. 10 then uses conditional finite energy only to
pay the bounded number of fresh edges joining a wall electrode.  This script
certifies exactly that finite conditional-completion substep on a supplied
finite graph.

Physical pp. 10--12 obtain wall crossings and bounded collar density by the
separate critical crossing theorem, FKG, geometry, and screening searches.
They do **not** follow from finite energy.  Accordingly, a passing certificate
does not establish a collar screen, RSW, a scale-uniform comparison, loop
finiteness, or an interface/scaling limit.  Source applications must still
match its positive-cap convention, critical square-lattice law, collar
geometry, and induced boundary partition.

## Fixed local original

- [Square-lattice FK interfaces and nested loops for 1 <= q < 4](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf), SHA-256 `d2ffa94ece599e88cd64e2dddab2ec80ca09f8ecba01a5933ccc6c3796875766`; physical pp. 9--12.
