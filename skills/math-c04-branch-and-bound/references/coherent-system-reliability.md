# Exact finite coherent-system reliability brackets

## Source and version check

Ji-Eun Byun, Hyeuk Ryu, and Daniel Straub, “Branch-and-bound algorithm for efficient reliability analysis of general coherent systems,” *Structural Safety* **118** (2026), Article 102653, [doi:10.1016/j.strusafe.2025.102653](https://doi.org/10.1016/j.strusafe.2025.102653).

The held artifact has SHA-256 `1ff127abaef3ffee85e346e64247a74c429fb195d660bd399de754a96335c2c1`.  Its first page is a 39-page manuscript dated October 31, 2024 and labelled `arXiv:2410.22363v1`; it has the same title and authors.  The DOI resolves to Elsevier PII `S0167473025000815`; the published metadata lists *Structural Safety* 118 (January 2026), Article 102653.  Thus the held file establishes manuscript identity, while the DOI identifies the version of record.

The paper treats more general coherent systems, including discrete multi-state components.  This helper is an independently derived, deliberately smaller binary interface; it does **not** implement or benchmark the paper’s BRC algorithm.

## Accepted mathematical object

Provide a finite ordered component list and nonempty `minimal_pathsets`.  A component state is (x\in\{0,1\}^n), where (x_i=1) means “up”.  The success classification is fixed by

\[
  \phi(x)=1\quad\Longleftrightarrow\quad
  \text{there exists }P\text{ in `minimal_pathsets' with }x_i=1\text{ for every }i\in P.
\]

Each pathset must be nonempty, contain only listed components, and the list must be an antichain: no pathset may properly contain another.  This is a structural certificate that the supplied sets really are minimal and that \(\phi\) is positive monotone.  The tool accepts neither an arbitrary Boolean callback nor a non-monotone truth table.

The sole probability model is an independent Bernoulli product measure, with every up probability supplied as an exact rational string (for example `"7/10"`).  Correlated components, uncertain probabilities, continuous states, and the paper’s general multi-state interface are outside scope.

## Exact branch-and-bound invariant

A lattice cell records disjoint index sets \(U,D\): components fixed up and fixed down.  It represents all full assignments satisfying those fixes and has exact mass

\[
  m(U,D)=\prod_{i\in U}p_i\prod_{i\in D}(1-p_i).
\]

The cell is forced-success when a pathset lies in \(U\), and forced-failure when every pathset meets \(D\).  Otherwise it is unresolved.  Splitting an unresolved cell on an unfixed component replaces it with its up and down children.  The children are disjoint, cover their parent, and their exact masses sum to the parent mass.

Consequently the maintained leaves are a disjoint partition of the full state cube.  At any split budget,

\[
 L=\sum_{\text{forced-success leaves}}m(U,D)
 \ \leq\ \Pr[\phi(X)=1]\ \leq\
 \sum_{\text{forced-success or unresolved leaves}}m(U,D)=U.
\]

All operations use `fractions.Fraction`, so this bracket contains no floating-point probability approximation.  `--brute-force-check` separately enumerates the finite binary cube and checks that its exact result lies in the certified bracket; it is a small-instance cross-check, not a scalability claim.

## Commands

Run the exact synthetic three-component case and cross-check it by enumeration:

```bash
python3 scripts/enclose_coherent_system_reliability.py \
  --input examples/coherent-system-reliability-exact.json --brute-force-check
```

It returns `["1/2", "1/2"]`.  With the smaller split budget in `coherent-system-reliability-bracket.json`, it returns the valid unresolved interval `["1/4", "1"]`, not an estimate.  The rejected example demonstrates that a nonminimal family is refused.
