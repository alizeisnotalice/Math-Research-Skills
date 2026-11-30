# Exact nonnegative facial-reduction chain

For a finite feasible slack system
\[
M s=b,\qquad s\in\mathbb R_+^n,
\]
the checker accepts a sequence of row multipliers \(\lambda_i\).  On the
current coordinate face, it forms \(y_i=M^T\lambda_i\), requires
\(\lambda_i^Tb=0\), requires \(y_i\ge0\) on every remaining coordinate, and
requires at least one strict coordinate.  Since every feasible slack satisfies
\(y_i^Ts=\lambda_i^TMs=0\), all strictly positive coordinates of \(y_i\) are
zero on every feasible slack.  Repeating this implication produces a certified
coordinate face containing the supplied feasible slacks.

This is the finite polyhedral instance of the reducing-direction invariant in
Lourenço, Muramatsu, and Tsuchiya, *Facial Reduction and Partial
Polyhedrality*, Definition 6 and Theorem 10, physical pp. 7--11.  The local
PDF hash is `552143febc99a7463ceb8f027e95a62140b18e5ac8c9d0b0aa2f389bdffdd56e`.
The published record is *SIAM Journal on Optimization* 28(3) (2018),
DOI `10.1137/15M1051634`; the local preprint `arXiv:1512.02549v4` supplies the
actual page-level dependency.

Run the supplied instance with:

```sh
python3 scripts/check_nonnegative_facial_chain.py \
  --input examples/nonnegative-facial-chain-positive.json
```

The result establishes only the displayed finite coordinate-face containment.
It does not find reducing directions, prove the resulting face minimal for a
general cone, establish a partial-polyhedral Slater condition, solve an
auxiliary optimization problem, establish strong duality, or transfer a finite
encoding to a probability model.
