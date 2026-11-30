# Group-ring idempotent shear determinant ledger

Source: *A Counterexample to the Group-Ring Determinant Conjecture*, SHA-256
`3524b6f2390f17d5af1f06d76bfa0a6560cbdc3cb6d1d316fcdf17a715d0de40`,
Lemmas 3.1--3.2 and Proposition 4.3 (physical pp.4--7).

Let \(P=P^*=P^2\in M_m(\mathbb Q[G])\), let odd \(D\) clear its denominators,
and suppose its mod-2 reduction factors \(\bar P=uv\) through \(r\) columns.
For \(q=2^k\equiv1\pmod D\), Lemma 3.1 lifts the factorization modulo \(q\),
and Lemma 3.2 builds an integral, rationally invertible block-shear matrix \(A\).
Proposition 4.3 gives
\[
 \log\det_{\mathcal N(G)}T_A=(r-\tau_m(P))\log q,
\]
with positive-square spectrum bounded away from zero.

Use only when the supplied self-adjoint idempotent, denominator clearing,
finite mod-2 factorization, and congruence choice have been checked.  The
ledger does not find those inputs or establish a group-theoretic consequence
such as nonsoficity.

## Exact finite specialization

`scripts/check_group_ring_shear.py` checks the trivial-group specialization:
an exact rational symmetric idempotent matrix `P`, an odd denominator-clearer
`D`, a power `q=2^k` with `q = 1 (mod D)`, and integral lifts `U,V` with
`UV=P (mod q)`.  It forms the exact block matrix from (3.1), verifies that
its lower-right block is integral, and proves the ordinary determinant
identity
\[
 |\det A|=q^{r-\operatorname{rank}P}.
\]
This is the finite-matrix counterpart of the source's trace/determinant
calculation.  It does **not** represent a nontrivial group ring, prove the
lift in Lemma 3.1, or calculate a Fuglede--Kadison determinant.  The valid
fixture uses \(P=\frac13\mathbf1\mathbf1^T\), \(D=3\), \(q=4\),
\(U=\mathbf1\), \(V=3\mathbf1^T\); its block matrix has determinant \(-1\).
`examples/group-ring-shear-expansion.json` retains the same projection and
adds a zero factor column, giving the nonzero coefficient
\(r-\operatorname{rank}P=1\) and determinant \(-4\).

## 固定来源

- 物理页 4, 5, 6, 7。Lemmas 3.1--3.2 and Proposition 4.3 (physical pp.4--7) SHA-256 `3524b6f2390f17d5af1f06d76bfa0a6560cbdc3cb6d1d316fcdf17a715d0de40`。[A Counterexample to the Group-Ring Determinant Conjecture](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf)
