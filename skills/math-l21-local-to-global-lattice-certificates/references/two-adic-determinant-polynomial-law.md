# Two-adic determinant polynomial law

Source: *The Dimension of the Two-Adic Hecke Algebra at Odd Level*, SHA
`b15081ee4a06c6c609eee447ee2dffd69578ce3550cbcd923e7206c7443333c5`,
physical p.4. Scoped reference.

For compatible continuous functions `t,d` obtained from dense classical data, the
two-dimensional determinant on a finite sum `sum_g x_g g` is the quadratic polynomial
`sum_g d(g)x_g^2 + sum_{g<h}(t(g)t(h)-t(gh))x_gx_h`. Its symmetry uses
`t(gh)=t(hg)`; coefficientwise classical specializations supply normalization and
multiplicativity. This records a polynomial-law construction, not a representation recovery.

For a finite integral multiplication table, run
`scripts/check_two_dimensional_determinant.py INPUT.json`.  It expands the two
degree-four polynomials in independent coefficient variables and exactly checks
the displayed law's multiplicativity and unit normalization.  The `C2` example
uses the diagonal representation with traces `(2,0)` and determinants `(1,-1)`.
It does not establish continuity, density of classical points, vanishing of
coefficients in a completed two-adic algebra, or construction of a Galois
representation.

## 固定来源

- 物理页 4。Lemma 2.2 constructs a two-dimensional determinant polynomial law from continuous trace and determinant functions, including when 2 is noninvertible. SHA-256 `b15081ee4a06c6c609eee447ee2dffd69578ce3550cbcd923e7206c7443333c5`。[The Dimension of the Two-Adic Hecke Algebra at Odd Level](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Dimension-of-the-Two-Adic-Hecke-Algebra-at-Odd-Level-October-5-2026/two-adic-hecke.pdf)
