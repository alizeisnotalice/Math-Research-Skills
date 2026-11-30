# Finite weighted point–tag projection hypotheses

Theorem 3.2, physical pp. 15–17 of *Bochner–Riesz multipliers in three dimensions*.
The rehashed local PDF is `ea18d159eefcdc7fff031ab14035ecba7205de156a7fcd747a6a9c6bd0d6762a`.
[Fixed OpenAI PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf)

Supply finite rational point and tag populations with nonnegative weights summing
to one on each side. A tag carries a slope and its own adjacency indices, so
different tags can share a slope. Supply distinct edges, or set
`complete_bipartite` to true. The checker sums each edge's product weight
and counts occupied length-\(\rho\) half-open bins for each tag's projected neighbors
under \(x_2-a(b)x_1\). The largest count is an explicit common covering size \(M\).

The default mode checks an aligned grid with doubled side lengths starting at
\(\rho\), plus the unit grid. To certify the finite measures on all closed disks
with radius \(r\in[\rho,1]\) and all closed slope intervals of length in that range,
use `--all-balls`. Each nonempty subset of the atoms has a minimum enclosing
disk determined by a single point, a diameter pair, or a noncollinear boundary
triple. Enumerate these centers and radii, expanding radii below \(\rho\) to
\(\rho\). If a disk of radius \(r\) contains a subset, one enumerated disk of
radius at most \(r\) contains that subset and has at least its mass. For slope
intervals scan pairs of support endpoints, including coincident endpoints, and
use the greater of their separation or \(\rho\). This proves both finite
nonconcentration inequalities for the specified radii and lengths. The full disk
check takes up to quartic work in the number of distinct point locations.

The powers are compared in exact rational arithmetic. For example, compare
\(m\) with \(\rho^{-\eta}(r^2)^{d/2}\) by raising to a common denominator of the
exponents. The three-point example passes the aligned grid but fails on its
circumdisk with radius squared \(7921/25600\).

```sh
python3 -B scripts/check_weighted_projection_hypotheses.py examples/bochner-all-windows-positive.json --all-balls
python3 -B scripts/check_weighted_projection_hypotheses.py examples/bochner-circle-boundary-rejected.json --all-balls
```

The source conclusion is \(M\geq\rho^{-\min\{1,d,(d+s)/2\}+\alpha}\).
Its choice of \(\eta\) and upper threshold for \(\rho\) depend on
\(d,s,\alpha\) and the fixed bounded domains. Use `--assume-rho-in-regime`
only with `--all-balls` and the source smallness hypotheses supplied.
Theorem 3.1 (Ren–Wang) and the source sampling, pruning, homogenization and
tube comparison provide the analytical implication. They remain theorem
inputs beyond this finite-population check.
