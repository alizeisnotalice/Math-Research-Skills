# Krasner--Ranulac geometric-progression factorization

## Source and audit binding

Marc Krasner and Britt Ranulac, *Sur une propriété des polynômes de la division du cercle*, *Comptes rendus hebdomadaires des séances de l'Académie des sciences* **204** (1937), 397--399.

The public primary serial is the [Gallica record for *Comptes rendus*](https://gallica.bnf.fr/ark:/12148/cb343481087/date). The audited local reading unit is the complete three-page article extract, printed pp. 397--399, SHA-256 `84048b8e5dd145db985dfe0ae3d8819724eaa0daaefa2159ee981c90d1c3ec3d`. It was extracted from the 2,104-page volume scan, SHA-256 `319dbf327a684c2f717d8e2b9ab1a8a129f631af7ee65310df031bab4235afdf`. The reading covers the article, not the containing volume. The historical audit recorded identity, all three article pages, and the proof slice as accepted.

## Exact interface

Let `k, λ` be positive integers and set

\[
G_{k,\lambda}(x)=\frac{x^{k\lambda}-1}{x^\lambda-1}
=1+x^\lambda+\cdots+x^{(k-1)\lambda}.
\]

For the nontrivial composite case, the note treats a factorization
\(G_{k,\lambda}=Q R\) with real nonnegative coefficients and normalized constant terms \(Q(0)=R(0)=1\). Its divisor-block argument yields an \(h>1\) dividing \(k\) for which one factor contains

\[
1+x^\lambda+\cdots+x^{(h-1)\lambda}.
\]

After cancellation the same form recurs on a coarser lattice. Iteration gives the divisor-chain construction. Its only intended probability interface is an exactly uniform sum on the arithmetic progression \(\{0,\lambda,\ldots,(k-1)\lambda\}\), after independently normalizing both PGFs to constant term one.

The printed upper endpoint in the source's equation `(9_u)` appears to be `k`, whereas the target support ends at `(k-1)λ`. The audited proof uses only `0\le u\le k-1`, including the first-missing-exponent step. Constant factors are handled before that step.

## Use the exact checker

Run `scripts/check_geometric_divisor_chain.py INPUT.json` only for a supplied constructive chain and grouping. The input must provide positive integers `k` and `lambda`, a strictly decreasing chain from `k` to `1` in which every next member divides the preceding member, a partition of the chain-factor indices into `left_factor_indices` and `right_factor_indices`, and `target_exponents`.

The checker uses integer polynomial convolution. It verifies that the supplied factors and two group products multiply to the stated geometric progression. It cannot infer a divisor chain from arbitrary candidate factors, decide an arbitrary factorization, establish the source theorem anew, or certify a non-progression 0--1 mask.

## Boundaries

Raikov's 1937 Russian prime-length note remains a distinct source. It proves the prime geometric special case and records Krasner--Ranulac as a separate, more general note. Neither note resolves the unrestricted nonnegative 0--1 factor problem or the general A175 problem.
