# Finite two-mark disk-matching connectivity

Source: *Marked polygon correlations and one-arc bounds*, OpenAI (2026-09-26), SHA-256 `acb3276f993c6d8ec5a2d9cb52b8f3f48c78b3cc4080cc8510f24e2b0c84305a` (765,500 bytes; 61 physical pages, locally rehashed).  The adopted material is physical pp. 4--7, especially the disk-connectivity definition on p. 4 and Lemma 3.1 on pp. 6--7.

## Exact finite operation

For a pair of fully occupied noncrossing disk matchings on the same even ordered cut, form their alternating union.  With two distinct marked slots \(p,p'\), the spin contraction in Lemma 3.1 selects their common loop: they must belong to the same union component.  Every other component is an unmarked loop and has orientation sum

\[
k^2+k^{-2}=0,\qquad k=e^{3\pi i/4}.
\]

Consequently the finite matching skeleton survives precisely when the two marks are in the same component and that union has exactly one component.  `scripts/check_honeycomb_marked_pair_connectivity.py` exhaustively checks this selector and independently audits its generated noncrossing matchings by filtering all pairings for at most ten slots.

## Boundary of the claim

This is not the source's normalized half-cylinder state \(U_N\), its polynomial \(h_N\), a Yang--Baxter or splitting identity, a finite contour identity, or a weight computation.  In particular, it does not evaluate `C(p,p')`, prove a one-arc/polygon estimate, transfer a cylinder result to the plane, or infer any bridge-length window.  Vacant slots, partial matchings, rapidities, and every numerical amplitude remain outside this checker.
