# MINBERR normwise backward-error witness

## Source and identity check

- M. Dereziński, Y. Nakatsukasa, and E. Rebrova, *Towards Universal Convergence of Backward Error in Linear System Solvers*, arXiv:2604.16075v2, 22 May 2026, 29 pp.; local PDF SHA-256 `9b72dfbb79eaa866d61cc7665cfb30b114a568b61c7a31ea5861a272a0944d4c`.
- The primary arXiv record checked on 2026-12-01 lists v2 as the latest version and identifies the added MINBERR-NE analysis. The local first page is labelled v2, 22 May 2026; it is therefore the current preprint, not a published substitute.

## Adopted finite construct

Definition 3.1 (pp. 5--6) permits perturbing the matrix but not the right-hand side and, for square `A` and nonzero `x`, gives

`berr_A,b(x) = ||Ax-b||_2 / (||A||_2 ||x||_2)`.

For rational `A`, `b`, and nonzero rational `x`, set `r = Ax-b` and

`Delta A = - r x^T / (x^T x)`.

Then `(A + Delta A)x = b`, and `Delta A` has rank at most one with

`||Delta A||_2^2 = ||r||_2^2 / ||x||_2^2`.

`scripts/certify_normwise_backward_rank_one.py` checks this identity exactly over rational arithmetic and emits the residual and perturbation. It can additionally certify the *exact* source normalization when the input supplies rational `d`, `U`, and nonzero `v` satisfying

`d I - A^T A = U^T U` and `||Av||_2^2 = d ||v||_2^2`.

These two identities prove `||A||_2^2=d`, so the emitted `exact_berr_squared` is exact. Without all three spectral fields, the script intentionally reports only the exact perturbation witness, not a claimed numerical backward error.

## Boundary

This is a finite certificate for the paper's matrix-only spectral-norm definition. It does not implement Lanczos, MINBERR/MINBERR-NE, a convergence rate, a finite-precision stability claim, perturbations of `b`, rectangular systems, or componentwise backward error. The paper's Theorems 3.3, 4.1, and 5.1 have not been promoted by this resource.

## Reproduction

`python3 scripts/certify_normwise_backward_rank_one.py examples/normwise_backward_rank_one_exact_positive_wave39.json`

The positive example has `||A||_2^2=25`, residual norm squared `9`, and `||x||_2^2=2`, hence exact squared backward error `9/50`.
