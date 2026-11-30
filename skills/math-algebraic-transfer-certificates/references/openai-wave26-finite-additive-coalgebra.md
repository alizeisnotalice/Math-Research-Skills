# Finite additive evaluation coalgebra

Source: *Fiber functors for finite symmetric tensor categories in positive characteristic*, SHA-256 `49778ddd4cc611b5380fdc7227c695f1cb2de65983cf07783cae9be22bcb7071`, physical p. 6, Proposition 3.2. The manuscript takes the image `H` of an embedding `E_r -> U(k)`, puts `q=p^r`, and identifies the degree-`<q` polynomial coalgebra `C_q` with `O(E_r)` by evaluation on the `q` distinct points of `H`.

`scripts/finite_additive_coalgebra.py` checks only a completely explicit prime-field instance: an enumerated additive subgroup of `F_p`, the full-rank Vandermonde evaluation map on polynomials of degree below its cardinality, and the finite binomial identities for the additive coalgebra. It also returns the exact vanishing polynomial of the submitted support.

The hypotheses are literal: the coefficient field represented by the input is the prime field, the support is supplied explicitly, its elements must be distinct and additively closed, and its size must be a power of the characteristic. A successful result certifies that finite evaluation calculation only. It does not construct the rational `U`-module, the equivariant bundle, the comparison of fibres, a tilting module, a strong monoidal functor, or a fiber functor into a higher Verlinde category. In particular it is not an implementation of Proposition 3.2 for arbitrary subgroups in an algebraically closed field.

The hypersurface-germ manuscript `7b9c31dcfb1ba9b7c68b7ec31829963eebffcd6171a8139c26c20ee6c60e3b16` was separately reviewed at physical pp. 24--30. Its displayed mod-four lattice gluing and local splitting require source-specific Milnor lattices, Seifert forms, and strong approximation; no generic finite input contract is adopted from it here.
