# Hadamard rank/moment certificate

Latała and Nayar prove a finite matrix form before returning to random vectors.  For a real `k × l` matrix `A=(a_ij)` of rank at most `n`, Proposition 6(b) (local arXiv-v1 physical pp. 3--4) gives, for `p=2m`,

`sum_j max_i |a_ij|^(2m) <= binom(n+m-1,m) max_i sum_j |a_ij|^(2m)`.

The proof takes the `m`th Hadamard power, observes that its rank is at most `binom(n+m-1,m)`, and applies the `p=2` rank estimate.  The local preprint is arXiv:1907.09812v1 (23 July 2019), 9 physical pages, SHA-256 `bfb344c8b93adeb3a9522fdf4bf6fa43e9a1ec5a9d75ee9b10a29c3f93285e3c`.  The published identity is R. Latała and P. Nayar, *Advances in Mathematics* 375 (2020), 107414, DOI [10.1016/j.aim.2020.107414](https://doi.org/10.1016/j.aim.2020.107414).  The local preprint is the actual proof dependency; no page-equivalence to the 10-page publisher layout is asserted.

`scripts/check_hadamard_rank_moment.py` accepts a rational finite matrix, an even `moment_order=2m`, and an asserted positive `rank_cap=n`.  It performs fraction-only row reduction, rejects an exceeded cap, and outputs both sides of the displayed inequality.  It is a verifier for this finite matrix certificate, not a rank-optimization solver, a bound for arbitrary non-integer moments, or a probabilistic tail theorem by itself.

For a finite random vector and finite set of linear functionals, Lemma 5 (physical p. 3) supplies the finite uniform-support/matrix bridge.  Non-uniform laws, infinite functional sets, general norms, and the conversion of a moment comparison into a tail inequality require their own approximation or Markov step.  Do not claim a sharp tail law from a successful finite certificate.
