# Mukeru finite Hermitian block budget

## Adopted component

Safari Mukeru's dyadic blocking argument is adopted only in the following
finite, repaired form.  Let (X_1,ldots,X_Nin L^2) be real or complex
random variables and put

[
  G_{ij}=left|mathbb E!left[X_ioverline{X_j}ight]ight|,
  qquad c_i=|a_i|.
]

For (I_k=[2^k,2^{k+1}-1]cap{1,ldots,N}), define
[
  Q_k=sum_{i,jin I_k}c_i c_jG_{ij}.
]
If (B_k) is the maximum absolute partial sum inside (I_k), measured from
its left endpoint, zero padding and the finite dyadic proof give

[
  mathbb E B_k^2le (k+1)^2Q_k.
]

The published lemma yields the weaker ((k+2)^2Q_k) multiplier after its
general-(N) padding convention.  The local ((k+1)^2) form is independently
derived from the binary interval decomposition and is the one exposed by the
certificate script.  Summing these bounds is a finite intrablock statement.

Run:

```bash
python3 scripts/check_mukeru_hermitian_blocks.py examples/mukeru-hermitian-block-positive.json
```

The script uses rational arithmetic to calculate every (Q_k), the published
sum (sum_k(k+2)^2Q_k), and the sharpened sum
(sum_k(k+1)^2Q_k).  It rejects a non-Hermitian convention, a nonsymmetric
absolute matrix, or a false claimed exact total.

## Source check

The authoritative edition is S. Mukeru, “Some applications of the
Menshov–Rademacher theorem,” *Comptes Rendus Mathématique* **359** (2021),
861–870, DOI [10.5802/crmath.225](https://doi.org/10.5802/crmath.225),
published 17 September 2021.  The publisher PDF has its cover plus ten
article pages.  The assigned local source is arXiv:2103.09594v1 (17 March
2021), SHA-256
`5ed5e46e2f4a6cd3150d3ca8d6915c2f6fd2363b6eae40b01fe2240878cdcde4`,
with ten physical pages.

The utilized proof steps were checked in both versions: local pp. 3–4 and
official pp. 863–865 give the finite dyadic maximum argument; local pp. 5–6
and official pp. 865–866 use those block maxima in the infinite proof.  The
official version keeps the same displayed use of (mathbb E(X_iX_j)) for
complex variables.  The adopted component therefore replaces it by the
Hermitian second moment above and does not rely on the printed complex
formulation.

## Boundary

This component does not certify that a numerical matrix is realizable as a
Hermitian moment matrix.  It does not certify the paper's printed (8L)
constant, its covariance corollaries, Fourier consequences, or almost-sure
convergence.  For those, retain the separate assumptions and proof work
described in the source card.
