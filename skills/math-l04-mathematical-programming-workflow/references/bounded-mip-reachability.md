# Finite bounded-MIP reachability certificate

Source. Zhao-Wei Wang, Wei-Kun Chen, and Yu-Hong Dai, `Enhancing Presolve in
Mixed Integer Programming by Combining Probing and Dual Fixing`,
arXiv:2607.10767v1, physical pp. 8--9, Theorem 1 and Example 3.1. The local
PDF has SHA-256 `3bf4856c846a0a634e0a356a50ffb92aa94e0e71f80b3ae99f34b1071a2a7b09`.

For a bounded integer set with input `lower <= x <= upper` and `A x <= b`,
fix coordinate `j`. To test lower-bound reachability, every row with
`a[r][j] < 0` needs the row maximum excluding coordinate `j` plus
`a[r][j] lower[j] <= b[r]`. For upper-bound reachability, exchange
`< 0, lower` for `> 0, upper`. The theorem states that these row conditions
are equivalent to replacing the selected coordinate by the indicated bound at
every feasible point. In a minimization model, a lower fixing additionally
requires `objective[j] >= 0` and an upper fixing requires
`objective[j] <= 0` to preserve an optimum.

`check_bound_reachability.py` enumerates a bounded integer box with at most
200,000 points and checks both the auxiliary maxima and direct replacement
equivalence. It also compares the original and fixed optimum when the
objective sign allows the fixing.

~~~sh
python3 -B scripts/check_bound_reachability.py examples/bound-reachability-positive.json
python3 -B scripts/check_bound_reachability.py examples/bound-reachability-rejected.json
~~~

The positive fixture is the source's Example 3.1 in its two-row `A x <= b`
form. It has auxiliary maximum 8, preserves the optimum after `x3 := 0`,
and exits zero. The rejected fixture has a feasible point whose lower-bound
replacement breaks its row, so it exits one.

This finite checker supplies neither a general MIP optimization algorithm nor
certified auxiliary MIP bounds for large models. The source's probing and
combined-reduction policy still requires its separate propagation and
zero-objective safeguards.
