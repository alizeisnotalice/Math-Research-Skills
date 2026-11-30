# Pseudoindex-five VMRT genus--degree filter

**Source.** *The Campana--Peternell Conjecture in Dimension Six*, equations
(6.1)--(6.3) and Proposition 6.2, physical pp. 18--20; SHA-256
`c6c7151f9581ddd5b4d4bea3e6c1e96bf1fa776b97f6e0f2e2de1b952d5a28a1`.

This filter applies only after the source's geometric ledger has been
certified: a pseudoindex-five fibre \(F\), its tangent-map polarization
\(L\), a finite tangent map, and a linearly nondegenerate threefold image in
\(\mathbb P^5\).  The ledger gives
\[
32-20u+3u^2=0,\qquad
u=\frac{c_1(T_F)L^2}{L^3},\qquad
g(B)=1+(1-u/2)L^3.
\]
The roots are \(4\) and \(8/3\).  The lower bound \(L^3\geq3\), integrality
of sectional genus, and \(g(B)\geq0\) reject \(u=4\) and force
\(u=8/3\), \(L^3=3\).  Combining the finite-map degree formula with image
degree at least three gives tangent-map degree one and image degree three.

`scripts/check_vmrt_genus_degree_wave20.py` verifies exactly that finite
numerical ledger; it is not a checker for the intersection identities,
smoothness, tangent-map finiteness, nondegeneracy, normality, or the later
VMRT-recognition theorem.  In particular, a degree-one image fails the
source's nondegeneracy premise rather than supplying a counterexample.

```
python3 scripts/check_vmrt_genus_degree_wave20.py \
  examples/vmrt-genus-degree-positive-wave20.json
```

The pinned source is available at
<https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf>.
