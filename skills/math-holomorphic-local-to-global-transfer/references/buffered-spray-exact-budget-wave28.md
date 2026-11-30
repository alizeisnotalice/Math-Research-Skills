# Buffered spray exact budget ledger

The local PDF for *Every complex K3 surface is Oka* has SHA-256
`c35e20c01dcefe7634db141846045e88676001de7097c3678832b322ecbd9734`
and 56 physical pages. The adopted source component is physical p. 13,
Lemma 3.2. It bounds an additive Cousin split by (C h^{-p}e) and the
corrected transition by (C h^{-p}e^2), after the overlap has already
provided the buffer loss (h), the sprays, and the required smallness
conditions.

`scripts/check_buffered_spray_budget.py` accepts exact rational values for
the supplied constant (C), loss (h), exponent (p), transition norm bound
(e), available budgets, and claimed results. It checks the two displayed
bounds and verifies that they fit the supplied base and fibre buffers. Its
positive example produces (1/128) and (1/4096).

The program does not establish the analytic Cousin estimate, construct
holomorphic sprays, prove invertibility, or glue a map. Its output is solely
an exact arithmetic admission record after those geometric and analytic
hypotheses have been independently supplied. [Pinned source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf)
