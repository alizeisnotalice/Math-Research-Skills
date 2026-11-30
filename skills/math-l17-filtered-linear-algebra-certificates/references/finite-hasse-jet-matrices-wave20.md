# Exact finite Hasse-jet rank certificates

For a listed monomial `x^e`, a point `P`, and a multi-index `alpha`, the
coefficient of `delta^alpha` in `x^e(P + delta)` is

```text
binom(e, alpha) P^(e-alpha),
```

with value zero when an entry of `alpha` exceeds the corresponding entry of
`e`.  Thus, for the supplied finite monomial list, points, and order `m`, the
rows indexed by `(P, alpha)` with `|alpha| <= m` give the exact truncated-jet
matrix.  The formula is valid over `Q` and, after reduction, over a prime
field `F_p`; it uses Taylor coefficients/Hasse derivatives rather than
ordinary derivatives divided by factorials.

`scripts/check_jet_rank.py` retains its prior direct rational-matrix mode and
also accepts this Hasse mode.  It performs exact rational elimination in `Q`
and exact modular elimination in `F_p`, reports rank and pivot columns, and
rejects a mismatched claimed rank.  The examples exercise both a rational
full-rank matrix and a characteristic-two degree-two Hasse condition.  The
intentional failing example reports actual rank 4 against the false claim 5.

This is only a finite rank certificate.  It does not establish rank openness,
Zariski closedness of a failure locus, a degeneration or specialization
argument, generic-point statements, principal-parts local freeness, or a
Seshadri/Nagata conclusion.  In particular, a full-rank matrix at one supplied
tuple is not a certificate for a family of tuples.

## Checked source passages

- OpenAI, *Maximal Seshadri constants on arbitrary polarized surfaces*,
  SHA-256 `85976b9c9ccf5e561ae597a409f149949e2380c0e8db7e1afaa0c73ffcaf923e`,
  physical pp. 4--6.  Page 4 defines the finite order-`m` jet matrix and
  identifies injectivity with full column rank; pp. 5--6 use distinct initial
  terms and an analytic dilation beyond the finite rank step.  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/main.pdf)
- OpenAI, *Maximal multipoint Seshadri constants in positive characteristic*,
  SHA-256 `ea4f7179e981b2729204526afa77a0262ba3130eb2d92dcbfccfca234ddc0ae4`,
  physical pp. 4--5.  Page 4 treats principal-parts jet separation as a rank
  condition; p. 5 realizes the formal transfer in a truncated ring using the
  coefficient basis `delta^alpha`, explicitly avoiding derivative factorials.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/seshadri-positive-characteristic.pdf)
- OpenAI, *Nagata's conjecture for plane curves*, SHA-256
  `42a8897d121e2fc0bff7fe5582ea60b4b2304d706658293fb380166f46c56879`,
  physical pp. 3--4.  Page 4 expresses finitely many Taylor conditions as a
  polynomial-entry matrix and identifies a nonzero form with failure of full
  column rank.  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf)

The three sources are OpenAI drafts and are used here only for this scoped
finite interface.  The formula and exact row reductions are reproduced from
the displayed truncated-polynomial expansion; no geometric main theorem or
external dependency is adopted.
