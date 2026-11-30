# Finite collision-history partition and Boolean inversion

Use `scripts/check_finite_collision_history.py` only after a finite contact
record has already been supplied.  It verifies two exact, finite algebraic
cores shared by the cited sources:

1. With a finite labelled contact graph, each block is declared autonomous
   precisely when its induced contact graph is connected; cross-block
   compatibility means that no contact edge crosses the two blocks.  The
   checker exhausts all set partitions and verifies that exactly the contact
   component partition has product `kappa * chi = 1`.  This is the graph-level
   specialization of the autonomous-partition identity.
2. Given a value on every subset of a finite collection of initial blocks, it
   computes the signed Boolean transform and verifies its inverse by exact
   integer arithmetic.  This is the coefficient algebra in the displayed
   finite Boolean inversion, not a replacement for its trajectory kernels.

Run the supplied positive record, a deliberately malformed component record,
and the exhaustive small check as follows:

```bash
python3 scripts/check_finite_collision_history.py examples/finite-collision-history-positive.json
python3 scripts/check_finite_collision_history.py examples/finite-collision-history-negative.json  # rejects
python3 scripts/check_finite_collision_history.py --self-test
```

The first source defines autonomous history indicators and cross-contact
indicators, then proves its partition identity in Lemma 4.1 (physical p. 16).
Its Lemma 4.2 is a separate rooted-forest stopping expansion (physical pp.
16--17), and Lemma 4.3 applies both finite identities to a one-slab factorial
hierarchy (physical pp. 17--18).  The checker does **not** construct a
stopping remainder, a factorial measure, or a time evolution.

The second source defines finite one-cell contact components (physical pp.
15--16), proves the finite generation identity and Boolean inversion in
Proposition 3.3 (physical pp. 17--18), and later uses a distinct tagged-root
involution (physical pp. 27--30).  The checker does **not** evaluate isolated
Hamiltonian flows, contact predicates, diagram weights, or that involution.

Thus a passing result is a certificate for the supplied finite graph and
subset table only.  It proves neither a Boltzmann--Grad limit, a fluctuation
limit, a convergence estimate, nor any assertion about an input process.

## Fixed source receipt

- OpenAI, *Hard-sphere fluctuations on the regular Boltzmann lifespan*,
  physical pp. 16--18, Lemmas 4.1--4.3; SHA-256
  `e294d8e5097f8d0eb801331ebadbf09a4b03ad57dfa0e6bd60f96e3c5e370c02`.
- OpenAI, *The Boltzmann--Grad limit for stable radial potentials on regular
  kinetic intervals*, physical pp. 15--18 and 27--30, Definition 3.1,
  Proposition 3.3, and Proposition 4.5; SHA-256
  `dce9fe5976f17b8953a134a43868b1d12c988093963472be3ac5f31e9cac2066`.
