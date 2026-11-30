# Exact finite integer-spectrum filter replay (Wave 19)

**Pinned primary sources.**

* *Product-projection localization and the QAC0 parity lower bound*, physical
  pp. 6--7, SHA-256
  `12393c9f997aa808d71792f8afbd0cd2e65cf2892725f621ef845cc87b61efcf`,
  [official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf).
* *Regular trajectories, pruning and quantum parity*, physical pp. 8--10,
  SHA-256 `de3f7a04ba13787664d79ef15d5fc8d0a97f068d36af9c06ecd9a6004c3f34d8`,
  [official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf).

## Finite exact component

Both sources combine the exact root polynomial

\[
 F_r(x)=\prod_{j=1}^{r}(1-x/j)
\]

with a normalized Chebyshev factor.  On a supplied finite diagonal count
operator \(H=\operatorname{diag}(n_1,\ldots,n_d)\), where every \(n_i\) is an
integer in the declared range, the companion script uses `Fraction` arithmetic
to construct the stated polynomial `p` and checks

\[
 p(0)=1,\qquad p(j)=0\quad(1\le j\le r),\qquad
 p(H)=\operatorname{diag}(p(n_1),\ldots,p(n_d)).
\]

For the product-projection template it also reports the exact finite weighted
coefficient norm \(\sum_k |c_k|N^k\).  The regular-trajectory template uses
the same affine Chebyshev normalization from its integer-zero-filter proof.

```sh
python3 scripts/check_integer_spectral_filter_certificate.py \
  examples/product-integer-spectral-filter.json
python3 scripts/check_integer_spectral_filter_certificate.py \
  examples/regular-integer-spectral-filter.json
```

The product fixture `product-integer-spectral-filter-reject.json` is rejected:
its count range is too short for the stated source-side `m >= 2r` construction
precondition. The noninteger-spectrum fixture also rejects fractional counts before evaluation.

## Boundary

This is a finite algebra and diagonal spectral-calculus certificate only.  It
does not prove either source's eventual exponential estimates, coefficient
budgets for arbitrary parameter sequences, product-reflection localization,
regular-trajectory propagation, or any QAC0 lower bound.  A non-diagonal
operator requires a separately supplied exact spectral decomposition before it
can be reduced to this checker.
