# Finite trivial-extension symmetry

OpenAI, *A counterexample to Tachikawa's second conjecture*, fixed
`openai/math@3344da59991ed94f9ba711217b29c1d760badfa6`,
SHA-256 `332c2535f60d4ad620a86b3c4d547c51510b183f881445d9a0807986b0544f67`,
physical p. 12, Lemma 3.1. The local pinned copy has 39 physical pages.

For a finite-dimensional unital algebra \(R\) over a field \(k\), the source
uses the trivial extension
\[
 A=R\ltimes DR,\qquad
 (a,\lambda)(b,\mu)=(ab,a\mu+\lambda b),
\]
where \((a\mu)(c)=\mu(ca)\) and \((\lambda b)(c)=\lambda(bc)\).
The trace \(t(a,\lambda)=\lambda(1)\) has symmetric, nondegenerate,
associative product pairing. Consequently \(A\) is symmetric.

`scripts/check_trivial_extension_symmetry.py` accepts exact rational structure
constants for a supplied finite unital algebra. It checks its unit and
associativity, constructs the displayed extension from the dual actions, then
checks the extension's unit, associativity, and trace-pairing symmetry,
nondegeneracy, and associativity. The positive dual-number input has
\(\dim R=2\), \(\dim A=4\), and pairing rank four.

This component does not construct the totally acyclic complex in Proposition
3.2, establish its Hom-vanishing ranges, prove nonprojectivity of its cokernel,
or produce a Tachikawa counterexample. Those remain under the earlier
[transfer reference](wave4-combinatorics2-tachikawa-trivial-extension.md).

## Fixed source

- Physical p. 12, Lemma 3.1. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)
