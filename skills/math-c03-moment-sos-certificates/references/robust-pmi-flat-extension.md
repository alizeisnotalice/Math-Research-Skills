# Exact flat-extension gate for a robust PMI relaxation

## Source, version, and checked dependency

F. Guo and J. Wang, *A Moment-Sum-of-Squares Hierarchy for Robust Polynomial
Matrix Inequality Optimization with Sum-of-Squares Convexity*, *Mathematics of
Operations Research* 50(3) (2025), 1734--1761,
DOI [10.1287/moor.2023.0361](https://doi.org/10.1287/moor.2023.0361).
The local original hashes to `c5f8382a8abdf2fd9f3860040cb8e2fd24c0997ecda894bf90475a72c4718a98` and is
arXiv:2304.12628v5 (8 October 2024), 38 physical pages.  The local v5 records
the RPMIO model and Assumption 1 on pp. 1--2, the SOS-matrix Gram definition on
p. 6, the hierarchy at (4.4)--(4.5) on pp. 19--20, and the relied-on
Theorem 4.11 on p. 21.  The official journal metadata verifies the published
title, authors, DOI, online date, and 2025 volume/pages; this component does
not infer that page-level preprint wording is identical to the typeset article.

## Finite callable component

For an already solved relaxation of order `k`, put

\[
k_x=\max\{\deg_x P_{ij},\deg G\},\qquad
d_G=\lceil\deg G/2\rceil.
\]

When `k >= ceil(k_x/2)` and some `d_G <= t <= k` has
\(\operatorname{rank}M_t(S)=\operatorname{rank}M_{t-d_G}(S)\), Theorem 4.11
uses this flat-extension condition to obtain a finitely atomic matrix-valued
representing measure.  Under the source's Assumptions 1 and 3, equality of the
primal and dual relaxation values then certifies equality to the RPMIO optimum;
the first moments give an optimizer.

Run `scripts/check_robust_pmi_flatness.py` only after independently deriving a
common truncated moment sequence and the relaxation.  It performs exact rational
matrix ranks and all principal-minor PSD tests, and requires explicit
attestations for the facts it cannot establish: common origin of the truncations,
SOS-convexity, the Archimedean matrix-module condition, and robust Slater.

## Boundary

The checker neither solves the SDP nor reconstructs atoms, checks localizing
matrices, proves that input matrices came from one moment sequence, or proves
any of its attested assumptions.  A flat rank equality alone is not a generic
certificate for arbitrary PMI programs.
