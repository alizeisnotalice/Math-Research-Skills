# 有限冻结 slot 路由的精确等距证书

**Source.** OpenAI, Lipschitz Equivalent Separable Banach Spaces Need Not Be Linearly Isomorphic, Lemma 5.2 and equations (5.2)--(5.3), physical PDF pp. 15--16; local SHA-256 cc670229303a1ed9044a6bb04c397dd5b09a5c4046f08aa637ec8b112d6fa879.

## Input contract

Take finitely many Euclidean blocks, one explicitly supplied unit slot vector xi_n in each block, and finitely many extra scalar coordinates v_m.  Write

\[
\alpha_n=\langle \xi_n,u_n\rangle,\qquad
u_n^\perp=u_n-\alpha_n\xi_n .
\]

The finite routing retains the perpendicular block coordinates and serializes the scalar coordinates in the source order

\[
C_{2m-1}=v_m,\qquad C_{2m}=\alpha_m.
\]

It is therefore a checkable finite instance of the frozen-coordinate calculation in (5.2), with inverse u_n = u_n^perp + alpha_n xi_n.

Run python3 scripts/check_frozen_slot_routing.py --input examples/frozen-slot-routing-positive.json.  The checker uses only exact integers and rational strings, verifies that every supplied slot has square norm one, reconstructs every input, and checks all listed pair-distance squares.

## What the certificate proves

For the supplied finite data, the map from (u_n,v_m) to (u_n^perp,C_j) is a Euclidean isometry and the displayed inverse is exact.  This is a finite coordinate-transfer witness, rather than a generic comparison of two norms.

## Boundary

The paper uses an infinite routing with slots in prescribed block positions, then replaces frozen slots by input-dependent slots.  This finite checker does **not** construct those moving slots, establish their derivative budget or local coordinate separation, prove the limiting map is onto or globally bi-Lipschitz, or prove that any two Banach spaces are not linearly isomorphic.  Those conclusions require the additional arguments on pp. 16--22.

## Fixed source

- Physical PDF pp. 15--16, Lemma 5.2 and equations (5.2)--(5.3); SHA-256 cc670229303a1ed9044a6bb04c397dd5b09a5c4046f08aa637ec8b112d6fa879. [Fixed OpenAI manuscript](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Lipschitz-Equivalent-Separable-Banach-Spaces-Need-Not-Be-Linearly-Isomorphic-September-24-2026/paper.pdf)
