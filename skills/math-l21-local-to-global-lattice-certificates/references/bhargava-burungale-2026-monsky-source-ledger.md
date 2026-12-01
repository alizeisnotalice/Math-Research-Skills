# Bhargava--Burungale Monsky data ledger

- Source read: *A Diophantine definition of Z in Q*, Manjul Bhargava and Ashay Burungale, arXiv:2611.16130v2.
- Local source artifact read: `inputs/bhargava-burungale-v2.pdf`, SHA-256 `11ab4dc80292a06dffedf5b3afadf5c11b5d56a0d916afb1910d1a04d62cf38f`.
- Actual pages read for this distillation: physical PDF pp. 5--8.

## Extracted, implemented material

- Physical p. 5, Theorem 2.3 gives the source examples `j=7`, `k=113`, `n=21`, with points `(28,98)` on `E_21` and `(23548,3595130)` on `E_2373`; their x-coordinates are `7*2^2` and `7*58^2`.
- Physical p. 5, immediately before Lemma 2.4, fixes the row orientation `A_{pq}=[q/p]` for `p != q`, then sets the diagonal by `A 1=0` (each F2 row sums to zero), and defines `y_p=[-1/p]`, `z_p=[2/p]`.
- Physical p. 5, Lemma 2.4 and (2.2), give the finite system `A a = D_y b`, `A b = D_y b + D_z a` over `F_2`, and associate a nonzero class with an x-coordinate in `d(a) Q^{x2}`.
- Physical p. 6 supplies the support/normalization argument behind this displayed system.  The checker uses the displayed necessary system only, not the argument as a converse.
- Physical p. 7 gives the reduced two-star solution and identifies its `a` vector with the characteristic vector of `J`; it also states the separate Redei determinant formula (2.5).
- Physical p. 8 completes the source's genus-sum argument. Use the separate [two-star Rédei and genus parity certificate](two-star-redei-genus.md) for a supplied prime configuration. The prime-supply and arithmetic point implications retain their own proof obligations.

## Deliberate scope boundary

The script checks exact supplied primes, Legendre-symbol rows, the finite `F_2` system, and optionally an independently supplied rational point.  A vector in the finite kernel is **not** certified to arise from a rational point.  Nothing here establishes positive rank, analytic rank, algebraic rank, Selmer rank, Tate--Shafarevich information, or the source theorem's infinitude statement.
