# Translated Sondow grids and small-prime denominator parts

Use `scripts/check_sondow_translated_prime_parts.py` for a finite R75
certificate.  It starts the signed interpolation grids at `b` and `b+1`,
places the R74 telescope at `b+floor(L/2)`, and computes the exact rational
approximant `A` and strict rational bounds for `0 < gamma-A`.  It then factors
the complete reduced denominator for that finite input and extracts the full
prime powers through the selected cutoff.

For the quadratic translation
\[
 b=\lfloor L^2/20\rfloor,\qquad y=\lfloor L/40\rfloor,
\]
the source proves, for all sufficiently large `L`,
\[
 0<D_{\le y}(A_L)(\gamma-A_L)<e^{-L/2},
 \qquad
 D_{\le y}(A)=\prod_{p\le y}p^{v_p(\operatorname{den}A)}.
\]
Every selected prime uses its full exponent in the reduced denominator.  The
source also proves the finite denominator bound
\[
 \log D_{\le y}(A)\le
 L\sum_{p\le y}\frac{\log p}{p-1}+\pi(y)\log(b+L).
\]
It combines the translated factorial remainder with this inequality.  The
checker directly evaluates one finite instance and does not determine the
unstated eventual threshold in that asymptotic theorem.

Run the checked finite instance with

```sh
python3 -B scripts/check_sondow_translated_prime_parts.py \
  --input examples/sondow-translated-prime-parts-l480.json
```

At `L=480`, `b=11520`, and cutoff 12, it reports the strict base-two interval
`[-1732,-1725]` after clearing every reduced-denominator prime power through
12.  As primes are added, 149 is the first one whose included denominator
part has a certified lower scaled error at least one.  The rejected fixture
requests 149 even though the certified growing range is only through 12.
This is an input-range rejection, not a claim about the validity of the
source formula at 149.

The complete denominator is emitted for each finite instance.  A small-prime
certificate leaves all larger factors unresolved.  It cannot be treated as an
integer linear form or as a proof of irrationality of \(\gamma\).

## Source and verification scope

Local unpublished Euler-gamma project, fixed source revision
`a39967b9418225bef7c9bba58a08ec655a478ef9`.

- `rounds/075.md`, SHA-256 `5b8a759bb0753cf0adeebc1b666db983c37ff2d24c03d555e3d617ad03d874fa`
- `proofs/sondow-shifted-prime-range.md`, SHA-256 `23b1b8fe66a5ae2dd43dbc608c2339baab3140dd8314bda35bcc2890ba0b85e6`
- `computation/formal/sondow_shifted_prime_range.py`, SHA-256 `c54a7ac2e506d83c4dcd34b95f2b7cdf92749505fc965d419202001973cea27f`
- `computation/formal/sondow_shifted_prime_range.json`, SHA-256 `f6e4ea2f30e5792e6145f0d3b85ad88dc2e481942a84c8f809fc6e7f6be885a4`

The source replays 1,720 local block-divisibility checks and five quadratic
translation cases.  This public finite checker independently reconstructs the
translated weights, interpolation, rational bounds and denominator factors.
