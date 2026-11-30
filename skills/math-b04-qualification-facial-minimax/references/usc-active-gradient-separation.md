# Active-gradient separation without a sphere minimax swap

Source context: M. E. Abbasov, *The Unified Separation Condition: A General
Constraint Qualification for Smooth and Nonsmooth Optimization*,
[arXiv:2609.16981v1](https://arxiv.org/abs/2609.16981), Lemma 3.1 and
Theorem 3.4 (physical pp. 6--8). The official v1 PDF was byte-identical to
the local source: SHA-256
`3ddb21fea039dbe46d48d0da0c34b7d61bcf9753e03c11ce5d25934a6e1aceeb`,
16 physical pages. No journal version was listed by the checked primary
record.

For a nonempty compact convex set `K` of active gradients, let `p` be a
closest point of `K` to zero.  The projection inequality gives
`dot(v,p) >= ||p||^2` for every `v in K`.  If `p != 0`, putting
`d=-p/||p||` yields

`max_{v in K} dot(v,d) = -||p||`.

This supplies the finite-dimensional separation identity directly; it does
not use the source proof's minimax interchange over the nonconvex unit sphere.
The companion checker verifies a caller-supplied finite convex-hull projection
certificate with exact rational arithmetic. A positive norm produces a strict
direction. A zero norm is a finite active-set non-separation result, and
`--require-strict-separation` rejects it.

This reference does **not** establish the paper's exact-penalty theorem.
Physical p. 5 imports Demyanov's theorem, whose stated hypotheses include an
objective lower bound, penalized-infimum attainment, a uniform local descent
bound, and local Lipschitz control. The finite certificate also does not prove
the neighborhood quantifier in USC. Those proof steps remain dependencies.
