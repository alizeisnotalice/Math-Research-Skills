# Finite valuation-slice checks (Wave 19)

This reference separates two exact finite calculations from their geometric and
asymptotic inputs.  The helper is
`scripts/finite_valuation_slices.py`; run it with one JSON file containing one
or both declared tasks.

## Cyclic slice character count

OpenAI, *The normalized-volume gap in dimension four*, SHA-256
`6d58101115e4bf4f963ea2bc4e301f041eaff601e3b325ec475200e43e3031a4`,
[PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/paper.pdf),
physical p. 8, Lemma 3.3.

On a supplied smooth cyclic slice cover, the source counts nonnegative triples
in a simplex of order `< ell` in each prescribed character.  The three slice
character weights must generate `Z/mZ`; its asymptotic statement is

\[
 \#\{(a,b,c)\ge0:a+b+c<\ell,\;q_1a+q_2b+q_3c\equiv j\pmod m\}
 =\ell^3/(6m)+O((\ell+1)^2).
\]

`cyclic_slice_character_counts` enumerates this finite set exactly and checks
that the supplied weights generate the character group.  It proves neither the
displayed asymptotic's error term nor the slice-cover, étaleness, valuation,
Hilbert, or normalized-volume hypotheses of Lemma 3.3.

## Gauss-extension finite length convolution

OpenAI, *The ordinary-double-point gap in every dimension*, SHA-256
`5e2cdac4857afef7065967c49c6f4f9a1aec01b0b776ce324220707545e8e114`,
[PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/paper.pdf),
physical p. 8, Lemma 2.1.

For a supplied valuation and its Gauss extension with positive step `a`, the
source uses the exact finite identity

\[
 \ell(R[[t]]/\mathfrak a_k(v\oplus a))
 =\sum_{0\le i<k/a}\ell(R/\mathfrak a_{k-ia}(v)).
\]

`gauss_cutoff_sum` checks the right-hand finite convolution against a declared
extension length.  It requires caller attestations that the supplied table is
complete and consists of the indicated valuation-ideal colengths.  It does not
create a valuation, prove finite colength, justify the power-series
decomposition, or turn a finite table into the volume asymptotic used later in
the lemma.

## Examples

```sh
python3 scripts/finite_valuation_slices.py \
  examples/finite-valuation-slice-positive.json
python3 scripts/finite_valuation_slices.py \
  examples/finite-valuation-slice-rejected.json
```
