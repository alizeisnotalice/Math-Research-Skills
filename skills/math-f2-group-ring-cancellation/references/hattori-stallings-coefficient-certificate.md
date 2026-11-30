# Finite Hattori--Stallings coefficient certificate

Run `scripts/check_hattori_stallings_coefficient.py certificate.json` when a finite group table, a rational-complex group-ring idempotent matrix, and one claimed conjugacy-class coefficient are all supplied. The verifier checks the complete group law, exact idempotence, constructs the conjugacy class of `class_representative`, and checks exactly that

`sum_i sum_(s in [g]) coefficient_s(e_ii) = expected_class_coefficient`.

This is the finite, exact coefficient denoted `lambda` in Lemma 7.2 of the fixed source. It complements the existing cyclic-tuple verifier: the latter checks its finite rotation/insertion identities, whereas this checker exposes the class coefficient which those identities preserve. It is a certificate for the supplied finite table only. In particular, it does not turn a finite group into a torsion-free group, does not prove support vanishing for an arbitrary discrete group, and does not establish the Bass or Kaplansky conjectures.

## Fixed source

- Physical pp. 23--25, Lemma 7.2 and Proposition 7.3; physical p. 30, equation (10.1). SHA-256 `1c4d90b5ed4de2ef66b4b07b3d5c3e2bfe8822a538177c64ee1d3c3e091120bf`. [The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026.pdf)
