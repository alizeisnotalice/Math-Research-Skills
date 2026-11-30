# Random-subspace trace reference

Scoped reference. The regular-trace smoothing construction uses the draft's partial-deck smoothing, noncommuting row/column symmetries, random-subspace overlap tests, multiplicity weights and induction. Input must retain that representation model and test family; output is the stated trace-smoothing estimate, not an ordinary normal-operator bound.

## Audited finite subroutine

Physical p. 9, in the proof of Lemma 4.2, isolates a computable Weyl-dimension
factor after fixing a highest weight and a reference `r`-plane.  The package
tool `../tools/random_plane_weyl_retention.py` evaluates that factor exactly
for supplied finite `H,r,ν,N` and checks the source-style floor
`(N+H)^(-rH)` when `|ν|≤N`; its scope and inputs are recorded in
[the certificate note](random-plane-weyl-retention.md).  It does **not**
instantiate the source's tensor test, multiplicity-space argument, or the
regular-trace induction.

Source: *Random-subspace tests and trace smoothing for coordinate sweeps*, SHA-256 `9e1c693d0e6175b9f2ff38ffc881725f9214571f35a583883a0cd44b43e71c2f`, physical pp. 2, 9 and 11.

## 固定来源

- 物理页 2, 9, 11。regular trace and subspace tests SHA-256 `9e1c693d0e6175b9f2ff38ffc881725f9214571f35a583883a0cd44b43e71c2f`。[Random-subspace tests and trace smoothing for coordinate sweeps](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-subspace-tests-and-trace-smoothing-for-coordinate-sweeps-September-26-2026/paper.pdf)
