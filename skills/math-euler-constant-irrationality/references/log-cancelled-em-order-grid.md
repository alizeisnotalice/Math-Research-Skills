# Compare a finite grid of harmonic truncation orders

Fix integer coefficients \(c_i\) and positive integer scales \(n_i\).
The program checks prime valuations in \(\sum_i c_i\log n_i=0\) and
requires \(\sum_i c_i\ne0\). Supply a finite list of allowed orders at
each scale. Intersect the strict intervals for \(\gamma+\log n_i\)
at that scale, then combine those intervals with the normalized signed
weights. This gives one strict interval for \(\gamma\) valid for the
entire grid. An optional positive `brent_mcmillan_b1_index` enters the
independent directed B1 enclosure before comparing integer forms. It can
resolve candidates whose error intervals overlap at Euler–Maclaurin precision.

For each tuple of orders, form the exact rational truncated combination
\(p/q\) in lowest terms. Map the common interval through
\(\gamma\mapsto |q\gamma-p|\). The reported lower bound for the grid
minimum is the smallest lower bound over the distinct reduced forms.
The smallest upper bound provides the displayed candidate. Whenever
that upper bound is strictly less than every other lower bound, the
candidate is the unique minimizing reduced form. Several order tuples
may represent that form.

~~~sh
python3 scripts/search_log_cancelled_em_orders.py \
  --input examples/em-order-grid-three-scales.json
~~~

The example cancels \(\log5+\log7-\log35\) and compares 64 order tuples.
The comparison uses the actual reduced denominator of each form.
Calculation grows with the size of the Cartesian product. Every result
is restricted to the supplied finite lists of orders and scales.
