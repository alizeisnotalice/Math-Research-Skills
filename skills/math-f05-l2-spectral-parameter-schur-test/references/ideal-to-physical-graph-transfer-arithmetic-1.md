# Ideal-to-physical graph transfer

Source SHA-256: `4b54d35506a1928022ac21e6d270d30f6533423ddc5990975270a1e39a87bce7` (74 physical pages; Wave 4 index checked). Physical pp.40--41 state the exact graph contract.

Proposition 6.2 takes fixed group data, patterns `nu`, bounded multipliers with `sum_nu sup |K_nu| <= L^C1`, and an ideal-space operator `T_zeta(Theta)` satisfying `sup_Theta ||T_zeta(Theta)||_{2->2} <= L^(-E_id)`. For sufficiently large fixed `J`, and functions supported on `I=[X,2X)`, independent of chosen marks, with the stated supremum and L2 bounds, it concludes the physical correlation estimate

`|<f,A_zeta g>| << X L^(-E+2C3)`.

Proposition 6.3 supplies the particular raw/comparison family with the requisite ideal norm. Before transferring, check every pattern cardinality, coefficient bound, support and mark-independence condition; the physical conclusion is not available from a pointwise or unsymmetrized norm surrogate.

The last paragraph of physical p.41 contains the reusable finite Schur
substep only: after the source and target lists are given the same symmetric
joint normalization, it obtains absolute row and column sums at most
`L^Cabs`; the column estimate relies on that two-sided normalization, not just
on a row tally. For a finite weighted kernel
`Tf(i)=sum_j K(i,j) f(j) nu(j)`, the corresponding independently proved
certificate is `sum_j |K(i,j)|nu(j)<=R` and
`sum_i |K(i,j)|mu(i)<=C`, hence `||T||^2<=RC` from
`L^2(nu)` to `L^2(mu)`. The exact rational checker
`scripts/check_symmetric_weighted_schur.py` verifies these two sums; it is not
a verifier for the source's ideal-to-physical transference theorem, its
logarithmic exponents, or its prime-pattern hypotheses.

## 固定来源

- 物理页 40, 41。Propositions 6.2–6.3 and equations (6.7)–(6.8) (physical pp.40–41) SHA-256 `4b54d35506a1928022ac21e6d270d30f6533423ddc5990975270a1e39a87bce7`。[The Poisson-Dirichlet law for prime predecessors](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf)
