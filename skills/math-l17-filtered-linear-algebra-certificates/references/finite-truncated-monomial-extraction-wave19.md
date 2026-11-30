# Finite truncated monomial-extraction profile

This is the exact finite-dimensional part of a leading-exponent construction.
For homogeneous generators over `Q`, form all monomial multiples through a
specified degree cutoff.  In each degree, order monomials lexicographically on
`(alpha_n,...,alpha_1)`, row-reduce their coefficient vectors exactly, and
record the pivot exponents.  The resulting pivot count is the dimension of the
truncated ideal component; its complement is the quotient Hilbert value in that
degree.  Multiplying a pivot-leading generator by a coordinate makes the
recorded exponent set upward closed within the supplied cutoff.

`scripts/check_truncated_initial_ideal.py` implements precisely this finite
calculation over `Fraction`, checks the within-cutoff upward closure, and can
require selected initial exponents.  It does not prove that a presented ideal
has a regular sequence, a division-algebra basis, or the same Hilbert function
outside the explicit degree range.  It also does not turn a finite cutoff into
an Artinian EGH or geometric conclusion.

The source's full argument assumes a finite free basis over a division algebra
before making its all-degree monomial-extraction conclusion.  The checker
deliberately takes the finite homogeneous span as input instead.  Separately,
the finite-filtration/base-change passage in the Hikita source needs free
successive equivariant-homology quotients and evenness; neither condition is a
consequence of a rational matrix calculation.

## Fixed sources and checked passages

- OpenAI, *Commuting Division-Coefficient Forms and the Artinian
  Eisenbud--Green--Harris Conjecture*, SHA-256
  `20fba09b5fed0f63cb54b9f4bc750627ac834a2ef73fcd8d41a2ea83cac56069`,
  physical pp. 8--9.  Lemma 2.1 supplies the full `t^alpha` basis; Proposition
  2.2 extracts least exponents degreewise, proves their coordinate-upward
  closure, and identifies their cardinality with the relevant component
  dimension. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Commuting-Division-Coefficient-Forms-and-the-Artinian-Eisenbud-Green-Harris-Conjecture-September-23-2026/paper.pdf)
- OpenAI, *The equivariant cohomological Hikita conjecture for arbitrary
  quivers*, SHA-256
  `9f66ad939e0e51ecbe116ea72084ecef9f1121c6fea1cc733c7dde6d70b3e47b`,
  physical pp. 7--8, Lemma 2.3.  Its base-change proof uses finite orbit
  filtrations with free, even successive quotients, so no Tor term enters the
  exact sequences. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf)
