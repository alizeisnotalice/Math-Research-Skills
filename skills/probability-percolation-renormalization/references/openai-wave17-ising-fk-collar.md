# Exact finite Ising--FK buffer certificate

This is a deliberately finite interface shared by the critical-Ising comparison paper and the FK-interface occupation route.  It is not an implementation of their RSW, conditional-collar, or scaling-limit arguments.

`scripts/ising_fk_buffer_certificate.py` accepts a finite ferromagnetic Ising graph with rational `same_weight = exp(2K_e) >= 1`, rational `plus_weight = exp(2h_v)`, disjoint target/source sets, and common pinned spins.  It enumerates every spin configuration exactly.  It also deletes the common pins, contracts target and source sets separately, enumerates the zero-field `q=2` FK comparator exactly, and verifies

`max_a,b,b' mu(a | b, pins) / mu(a | b', pins) <= ((1 + q0)/(1 - q0))^2`,

where `q0` is that exact FK terminal-connection probability.  The right-hand side is `exp(4 arctanh(q0))`, so this is an exact finite-instance check of the comparison factor in the cited finite-graph result.  It includes arbitrary rational external fields in the Ising side; the comparator is zero-field, as required there.

Run:

```bash
python3 scripts/ising_fk_buffer_certificate.py examples/ising_fk_buffer.json
```

The bundled six-vertex graph has one common plus pin and nonzero fields; it checks all two source and two target assignments.  Its output is a rational certificate, not a floating-point estimate.

## Source interface and boundaries

- In *Buffered comparison and stopping-band resolution in critical Ising*, physical p. 1 states Theorem 1.1, and physical p. 5 gives Lemma 2.2: arbitrary common pins are deleted in the zero-field FK comparator, and the conditional density-ratio factor is `exp(4 arctanh q0)`.  Physical pp. 6--7 obtain a geometric buffer only after the source's critical FK crossing input; the script does **not** supply it.
- The same paper's physical pp. 1--2, Theorem 1.2, requires a fixed positive-width band, separated level windows, a finite descriptor, regular signed barriers, and a sufficiently fine mesh.  None follows from a finite graph check.
- In *Natural Occupation Measures for Critical Square-Lattice FK Interfaces*, physical pp. 40--47 use a full bulk collar and source-specific conditional redraw/coupling when comparing starts.  In *Square-lattice FK interfaces and nested loops for 1 <= q < 4*, physical pp. 10--15 formulate its collar/local-tilt machinery.  The certificate may be used only after those collar, boundary-wiring, and conditional-law assumptions have independently been matched.

Thus use the script to reject malformed finite comparison inputs or to certify a toy finite conditional ratio.  Do not infer RSW, a uniform collar constant, total-variation stopping-band resolution, interface occupation convergence, or an SLE/CLE limit from a passing run.

## Fixed local originals

- [Buffered comparison and stopping-band resolution in critical Ising](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf), SHA-256 `d5167e3fe5fb85f402954437c9474fb3ccfa518f8a5e8be92d8d572475410947`; physical pp. 1, 5--7.
- [Natural Occupation Measures for Critical Square-Lattice FK Interfaces](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Natural-Occupation-Measures-for-Critical-Square-Lattice-FK-Interfaces-October-5-2026/natural-occupation-measures-critical-square-lattice-fk-interfaces.pdf), SHA-256 `d0fd0c30ada6a1f0d1548054d84aa89cda9cfab54672020e2675302ba548c376`; physical pp. 40--47.
- [Square-lattice FK interfaces and nested loops for 1 <= q < 4](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf), SHA-256 `d2ffa94ece599e88cd64e2dddab2ec80ca09f8ecba01a5933ccc6c3796875766`; physical pp. 10--15.
