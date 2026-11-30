# Segment-lens to diamond certificate chain

**Status:** source-pinned conditional interfaces; structural certificates are required before the scalar checks.

*Midpoint lenses in segment spaces*, local `manuscript.pdf`, SHA-256
`e5fa3ffa1ac9778a6f3c639304abed4104d9e905f1407b7f9d78e2eebb42f2eb`, physical p. 1,
Theorem 1.1, states for its finite-height forest dual or its specified infinite-height coordinate
predual, a finite ancestral `H`, `x=P_H x`, and `||x+y||,||x-y||<=R`, that

`||Q_H y|| <= 2 sqrt(R^2-||x||^2)`.

Physical pp. 4–5, Lemmas 2.1–2.2, supply the model-specific contractive projections and the
orthogonal cone decomposition; they are hypotheses/proved structure of those two spaces, not
properties of an arbitrary coordinate norm.

*Distortion of countably branching diamonds from midpoint and tree energies*, local `manuscript.pdf`,
SHA-256 `d71f7eafe03d0d83cf972e144eaf726573ca2e8e8dc17e37f520295951e85f5e`, physical pp. 1–2,
Theorem 1.1, and p. 6, (2.5), Lemma 2.2 and the proof of Theorem 1.1, state that this tail inequality
for either named segment model yields, for every normalized depth-`k` countably branching diamond
embedding of distortion `D`, `D^2 >= 1+k/4`.

Use `lens` only after independently supplying the actual model, finite ancestral head, center support,
endpoint norm, segment-norm, and projection certificates.  Use `diamond` only after additionally
certifying the all-pairs normalized diamond embedding and the source lens hypothesis.  The tool then
performs exact rational scalar comparisons; it cannot derive either structural premise from finite
coordinates or samples.
