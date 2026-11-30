# Penrose normalized endpoint gates (Wave 22)

This card distils three related but logically distinct current OpenAI results.
Their original geometric hypotheses are **caller obligations**.  The companion
script accepts only exact rational normalizations and checks the displayed
finite inequalities; it does not turn finite input into a Penrose theorem.

## Sources rehashed and read locally

| SHA-256 | fixed source / local physical pages read | retained statement |
| --- | --- | --- |
| `624b287b6675a96256bf93ce5eefca9e08e04d6655f6808fd8529e6001b75012` | [fixed PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/paper.pdf), pp. 3--6, 12 | Theorem 2.1 and (2.11), local Schwarzschild--AdS endpoint |
| `4205f51d8f1b130b487c27fa7243ad9f64747dfbfc1c7081ecb22f4030281379` | [fixed PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf), pp. 7--8 | Definitions 2.1--2.2 and Theorem 2.3, boundary-graph area retention |
| `ff3098c8faf29685970c83683b711fa03522f2ae7ac50f80f06d884da6cd71b3` | [fixed PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/paper.pdf), pp. 1--2, 6, 8, 10, 12, 15 | Definition 2.1, Theorem 2.2 and the axial normalizations used there |

The locally verified files are pinned in the pre-existing
`openai-penrose-interfaces-wave4-spectral2.md` source card.  The three
interfaces below deliberately retain different premises and must not be
combined into a generic deformation argument.

## Exact normalizations

### Local Schwarzschild--AdS endpoint

For the actual sufficiently small conformal solution branch of the first
paper, put `x=A/(4*pi) > 0`.  Its theorem states

```
m_AH >= (sqrt(x)/2) * (1+x).
```

Given nonnegative rational `m` and positive rational `x`, this is equivalent
to the exact polynomial gate

```
4*m^2 >= x*(1+x)^2.
```

The equivalence uses the supplied sign of `m`; the gate cannot establish the
background, TT condition, actual branch, smallness interval, or the source's
radial/nonradial equality distinction.

### Axisymmetric Kerr--Newman endpoint

For the second paper's one-ended axisymmetric electrovacuum exterior, use
`x=A/(4*pi)>0`, `q^2=Q_e^2+Q_b^2`, and signed `j=J`.  The source's physical
area branch is

```
x^2 >= q^4 + 4*j^2,
```

and Theorem 2.2 becomes exactly

```
4*x*m^2 >= (x+q^2)^2 + 4*j^2.
```

The script reports the branch separately from the mass inequality.  Passing
does not prove the full-cut definition, outer-area minimization, electrovacuum
constraints, zero ADM momentum, or the strict-branch rigidity assertion.

### Boundary-graph area retention

The third paper's Theorem 2.3 produces, under its prepared-data assumptions,
`|T|_g_hat >= exp(-4*epsilon) A_*` for every full enclosing cut.  A finite
certificate may give a rational lower scale `lambda` already justified as the
claimed `exp(-4*epsilon)` (or a weaker valid lower bound) and rational areas.
The checker then verifies only

```
output_area >= lambda * source_enclosing_area.
```

It neither evaluates the transcendental exponential nor constructs the graph
metric, cutoff, DEC margin, scalar-curvature conclusion, or cut class.

## Reproduction

```sh
python3 -B scripts/check_wave22_penrose_normalized_gates.py --self-test
python3 -B scripts/check_wave22_penrose_normalized_gates.py examples/wave22-ads-penrose-valid.json --require-satisfied
python3 -B scripts/check_wave22_penrose_normalized_gates.py examples/wave22-kerr-newman-valid.json --require-satisfied
python3 -B scripts/check_wave22_penrose_normalized_gates.py examples/wave22-boundary-graph-area-valid.json --require-satisfied
```

Each correspondingly named `*-rejected.json` is expected to exit nonzero with
`--require-satisfied`; it is a sentinel that the inequalities are not being
accepted merely because their source geometry was named.
