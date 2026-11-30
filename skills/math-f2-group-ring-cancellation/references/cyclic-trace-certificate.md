# Finite cyclic trace certificate

This checker instantiates the algebraic part of Lemma 3.1 of OpenAI's *The ℓ¹-Bass Conjecture for Discrete Groups*, physical p. 5.  The source uses an ℓ¹ idempotent and proves convergence for its quotient tuple space.  Here the supplied group is finite, so every sum is finite and exact.

`elements`, `identity`, and `products` describe a complete group table.  The verifier checks closure, a two-sided identity, inverse existence, and associativity.  An entry of `matrix` is a sparse map from a group element to a rational complex coefficient `[real, imaginary]`, where each component is an integer or a fraction string.  The matrix must be square and idempotent under group-ring convolution.

For each listed `twist` and each dimension from zero through `max_dimension`, the checker chooses one representative of every orbit in

`C_G(twist) \ G^(k+1)`.

It forms the source weight

`tr( product_i p(h_i^{-1} h_(i+1)) )`, with `h_(k+1) = twist h_0`.

It then verifies the total class-weight equality, the source's twisted rotation, and every single-position insertion identity.  The report is a finite certificate only.  It does not establish the exponential-moment reduction, the connection/Pfaffian estimates, finite support over an infinite group, or the ℓ¹-Bass conclusion.

## Fixed source

- Physical pp. 3--5. Lemma 2.1, Proposition 2.2, Lemma 3.1. SHA-256 `9894680d2ffb10ff5ea369fcc9d41c7cfe63e20f09f8182dcf86c60746139797`. [The ℓ¹-Bass Conjecture for Discrete Groups](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-l1-Bass-Conjecture-for-Discrete-Groups-October-5-2026/l1-bass-conjecture.pdf)
