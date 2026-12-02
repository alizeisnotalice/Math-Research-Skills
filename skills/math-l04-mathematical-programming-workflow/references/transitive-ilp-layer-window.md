# Layer window for a transitive-symmetry integer program

Source: Naghmeh Shahverdi, Seyyedmahsa Banihashemi, and David Bremner,
*Outer Approximations of Core Points for Integer Programming*, Fields
Institute Communications 91 (2026), pp. 175--207,
DOI 10.1007/978-3-032-03844-9_8. The checked local text follows
arXiv:2007.10863v7; its title page renders Banihashemi's given name as
"Seyyedemahsa", whereas the primary arXiv record renders it "Seyyedmahsa".
Lemma 3.9 is on physical p. 12. The statement is retained as a source-scoped
finite reduction.

If a transitive permutation group preserves an integer program with objective
`sum_i x_i`, first solve its global LP relaxation `R`, let
`ell = floor(sum_i x_i^*)`, and certify feasibility in each integer layer
`ell-n < j <= ell`.  Under the source's invariance and normalization
hypotheses, the highest feasible such layer is integer-optimal; if none is
feasible, the integer program is infeasible.

The reduction does not replace global LP optimality, transitivity, or exact
layer-feasibility certificates.  It is not a general symmetry-breaking rule.
