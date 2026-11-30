# Wave 4 PA3: double-dimer transfer crossing interface

## The curve scaling limit of half-plane double dimers

Source SHA-256 `2e1bcd39145db94c77ef81c50c59e09edaae5859270ab0fad1767407f95deb5e`, physical pp. 5--16, Proposition 2.1 and Lemmas 2.4, 3.2--3.4.  In a corner-rooted finite Temperleyan rectangle, `N(u,v)` is the total number of alternating loop traversals between two cuts.  The source compares marked cap assignments with particle transfer sectors and obtains a Gaussian-in-`k` penalty, then recursively proves
\[
\lim_{K\to\infty}\limsup_{\delta\downarrow0}\Pr\{N(u_\delta,v_\delta)>K\}=0.
\]
For a short middle interval `I`, the two-particle insertion satisfies
\[
\|s^{-2(t_-+t_+)}T_+O_IT_-\|\le C(|S(I)|/n)^2,
\]
via a two-by-two Cauchy--Binet identity and delocalized singular modes.  Cap weights `w(A)=(2M)^{-b(A)}` make the signed marked-loop contraction nonnegative and detect incompatible short crossings.

**Scope.** Scoped reference. It requires the specified finite Temperleyan geometry, two independent uniform dimer covers, particle-sector transfer normalization, positive macroscopic propagation widths, and capped eligible arches.  It is not a generic DPP or arbitrary curve-tightness result.

## 固定来源

- 物理页 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16。Proposition 2.1; Lemmas 2.4, 3.2--3.4 SHA-256 `2e1bcd39145db94c77ef81c50c59e09edaae5859270ab0fad1767407f95deb5e`。[The curve scaling limit of half-plane double dimers](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-curve-scaling-limit-of-half-plane-double-dimers-September-23-2026/paper.pdf)

## Executable finite seam-potential component

`scripts/double_dimer_seam_potential.py` is a deliberately narrower finite
audit of the geometric input to Lemma 3.3 (physical pp. 11--15).  It enumerates
ordered pairs of uniform perfect matchings on a finite rectangular square-grid
graph, extracts the alternating cycles, and checks source equations (16) and
(25): respectively, an oriented simple loop has interval intersection number
in `{-1,0,1}`, and the alternating rank sum at a seam equals the difference of
endpoint-inside indicators with the nesting-parity sign.  The exact 4-by-4
fixture is in `examples/double_dimer_seam_potential.json`.

This component does **not** implement the two-replica transfer, Cauchy--Binet
bound (20), cap weights (27), Lemma 3.4, Proposition 3.1, or a limit theorem.
It rejects a seam through lattice vertices and interval endpoints on the
transverse boundary, because those are outside its finite simple-loop model.
