# Jet-truncation compatibility and finite lifting ledger

Sources (rehash on 2026-11-30):

- *Fourfold nonvanishing by minimal metrics and moving jets*, SHA-256
  `1946d50201ab1ae0c02a6ba95143b55528b2525d45673a2985404aee4d8f2cb4`,
  38 physical pages.  Physical pp. 9--10 state that the full kernels of
  successive moving jet evaluations are differentiated, and p. 12 uses the
  jet-evaluation rank condition for scalar order.
- *Lifting sections from the reduced support of an adjoint*, SHA-256
  `ecbc1b8c73fefb32ddbd51ef6fcc0cb2a91e935bea46075c557f07bcc86fb9ed`,
  40 physical pages.  Physical p. 11 defines (A_d=|g|_*(\mathcal O_Z/\mathcal
  I^d)) and assumes the successive maps (A_{d+1}\twoheadrightarrow A_d);
  pp. 15--21 supply the separate filtered-frame and lifting argument.

`scripts/check_jet_truncation_lifting.py` is the common finite residue: for a
single supplied rational section space it checks that matrices representing
(V\to V/I^d) commute with the supplied consecutive quotient maps, that each
quotient map has full target rank, and that a displayed section is zero in a
specified finite quotient.  Thus it confirms a finite compatible truncation
diagram and a *supplied* ideal-power membership.

It is not a moving-centre/differentiation proof, a test of dlt or SNC
conditions, a construction of a residue injection or mixed-Hodge filtered
frame, a proof of surjectivity on sheaves, or an ambient section-lifting or
nonvanishing theorem.  Those are strict caller-side hypotheses.  The adjacent
minimal-metric, finite-null, and conditional-good-model manuscripts remain
scoped because their curvature, analytic contraction, and MMP/abundance inputs
are not finite consequences of this diagram.
