# Diagonal parameter-ideal finite length ledger

This is a finite exact specialization shared by two locally checked OpenAI
manuscripts:

- *Positivity of Serre's Intersection Multiplicity*, SHA-256
  `7985cfbc11547cf659efdd6abc076a0c0371e9a38e8026aa09b23cbb042af917`.
  Theorem 2.5, physical pp.7--8, supplies a normalized length satisfying
  \(\lambda_D(C_D/(z_1^v,\ldots,z_h^v)C_D)=v^h e((z),D)\), after the
  manuscript's complete finite-generically-separable-base construction.
- *Lech's multiplicity conjecture*, SHA-256
  `1fbf2cdd8ba384fa9d711c68746b0114240b37cafc56a27e32bac52f179d3e31`.
  Its standing hypothesis (2.1) on physical p.5 assumes
  \(\lambda(C/(z_1^a,\ldots,z_h^a)C)=a^h\mu\); pp.6--13 use it in
  Theorem 2.1 and Lemmas 2.2--2.6.

For the caller-attested model
\(R=k[[x_1,\ldots,x_h]]\) and
\(Q=(x_1^{a_1},\ldots,x_h^{a_h})\), the script checks only the following
ordinary finite identities:

\[
\ell_R(R/Q)=e(Q,R)=\prod_i a_i,
\qquad
\ell_R\!\left(R/(x_1^{va_1},\ldots,x_h^{va_h})\right)=v^h\prod_i a_i,
\]
\[
\ell_R(R/Q^n)=\left(\prod_i a_i\right)\binom{n+h-1}{h},
\qquad
\ell_R(Q^{n-1}/Q^n)=\left(\prod_i a_i\right)\binom{n+h-2}{h-1}.
\]

The first formula counts coordinate remainders modulo each \(a_i\).  The
second ordinary-power formula additionally counts the nonnegative vectors
\((q_1,\ldots,q_h)\) with \(\sum q_i<n\), and the implementation separately
checks the stars-and-bars sum with exact integers.

## Boundary

This is not an implementation of either paper's theorem.  It neither checks
the claimed formal-power-series presentation nor identifies a presented ideal
as diagonal.  It does not compute multiplicity for a general ideal, prove
flatness of a local map, construct a normalized length, establish positive
Koszul-homology vanishing, or decide Lech's inequality or Serre intersection
positivity.  The two input attestations deliberately remain caller supplied.

## Fixed sources

- Physical pp.7--8 of [Positivity of Serre's Intersection Multiplicity](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf), SHA-256 `7985cfbc11547cf659efdd6abc076a0c0371e9a38e8026aa09b23cbb042af917`.
- Physical pp.5--13 of [Lech's multiplicity conjecture](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Lechs-multiplicity-conjecture-September-23-2026/paper.pdf), SHA-256 `1fbf2cdd8ba384fa9d711c68746b0114240b37cafc56a27e32bac52f179d3e31`.
