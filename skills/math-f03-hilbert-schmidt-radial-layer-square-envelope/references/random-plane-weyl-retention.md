# Exact random-plane Weyl-retention certificate

This is a deliberately local, exact interface extracted from the random-plane
part of the source, not a reimplementation of its coordinate sweep.

## Source and checked passage

*Random-subspace tests and trace smoothing for coordinate sweeps*, OpenAI,
physical p. 9 (Lemma 4.2 and its proof), with context on physical p. 2 and
the subsequent compression estimate on physical p. 11.  The locally checked
PDF has SHA-256
`9e1c693d0e6175b9f2ff38ffc881725f9214571f35a583883a0cd44b43e71c2f`.
The source is available at [the authors' archived PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-subspace-tests-and-trace-smoothing-for-coordinate-sweeps-September-26-2026/paper.pdf).

On p. 9 the proof takes a `U(H)` highest weight `ν`, compares a reference
`r`-plane with its `U(H-r)` complement, and uses Weyl's dimension formula to
lower-bound the relative trace.  In the source's tensor setting, `N` is the
ambient slot count and `|ν|≤N`; the displayed lower bound used there is
`(N+H)^(-rH)`.

## Exact finite certificate

For a weakly decreasing nonnegative integer vector `ν`, padded by zeros to
length `H`, the tool calculates, with integer/rational arithmetic,

\[
 q_{H,r}(ν)=
 \frac{\dim U(H-r)[ν_{r+1},\ldots,ν_H]}
      {\dim U(H)[ν]}.
\]

It outputs `q_{H,r}(ν)`, the requested floor `(N+H)^(-rH)`, and their exact
comparison.  The Weyl dimensions are evaluated by
\(
\prod_{i<j}(ν_i-ν_j+j-i)/(j-i)
\), so there is no floating-point decision.

Run, for example:

```sh
python3 tools/random_plane_weyl_retention.py \
  --ambient-dimension 5 --plane-dimension 2 \
  --highest-weight 4,2,1 --slot-budget 9
```

This accepts only `1≤r<H`, partitions of length at most `H`, and `N≥|ν|`.

## Boundary

The source's Lemma 4.2 additionally requires its good/even/odd tensor
species, exceptional-slot count, independently chosen unitary-invariant
planes, and the specified spectral test `T_A`.  The tool certifies only the
Weyl relative-dimension component of that proof for its supplied finite data.
It neither proves the source's operator inequality nor provides a general
regular-trace or mixing bound.
