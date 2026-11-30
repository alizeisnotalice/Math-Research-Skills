# Finite averaged-grid entropy checker

Source: OpenAI, *The entropy-rate dimension formula for self-similar measures
on the line*, physical pp. 5–6, Lemma 2.1, SHA-256
`a09f48f43c41539211024d8e079580fe0712dc3dfd8035a16f7057d9b8b5d198`.
Pinned source snapshot:
https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6

For a bounded real law and base-2 entropy, the source defines
\(H_s(X)=\int_0^1 H(\lfloor X/s+u\rfloor)\,du\), and for an integer
\(N=t/s\) defines \(G_{s,t}=H_s-H_t\).  Lemma 2.1 states
\(0\leq G_{s,Ns}\leq\log_2 N\) and, for an independent bounded \(Y\),
\(G_{s,Ns}(X+Y)\geq G_{s,Ns}(X)\).  The integer-ratio condition is explicit.

`tools/averaged_grid_entropy.py` implements only the finite atomic rational
subcase.  It partitions the shift interval exactly at the finitely many grid
crossings, aggregates every cell law with `Fraction`, then evaluates the
finite Shannon entropies numerically.  Thus its inequality flags are finite
machine checks with an explicit floating-log tolerance, not a proof for an
arbitrary compact law.  It does not establish exact dimensionality, uniform
nonsaturation, a limiting entropy rate, or a dimension formula.

Pass `--interval-terms T` to additionally import the declared runtime
dependency `math-l03-rational-and-interval-certificates` and enclose every
finite entropy in closed rational bounds.  The helper uses a positive-term
atanh series for `log2`; the resulting interval flags certify the two stated
finite inequalities when their conservative interval comparisons succeed.
This strict mode is independent of the floating-point display values.

Run the included instance:

```bash
python3 tools/averaged_grid_entropy.py --interval-terms 16 examples/averaged-grid-entropy.json
```

The tool rejects negative or non-normalized probability weights, nonpositive
scales, and nonintegral scale ratios.  Boundary values of the grid shift have
Lebesgue measure zero and do not affect the averaged integral.
