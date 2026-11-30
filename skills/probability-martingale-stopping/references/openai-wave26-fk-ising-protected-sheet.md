# Protected two-branch sheet ledger for the thermal FK--Ising fermion

Original source: *Thermal FK--Ising interfaces and massive SLE*, SHA-256
`c2a2a4a8b4213752e486fdc5efc675ddabfe6fd2360fd88fac0b91860619bd49`,
50 physical pages. This component was re-read on physical pp. 15--16
(Proposition 3.10), with the source's earlier scalar/massive-interface material
remaining separately scoped in [Wave 4 PA3](openai-wave4-pa3.md).

At a protected active test edge, the source has two hypothetical exploration
pairings, each with conditional probability at least \(p_0>0\). It stops
predictably before a proposed branch loses a smaller protection buffer or its
square changes by more than \(\varepsilon\). Equation (3.3) bounds the chance
of such a hypothetical bad-alternative stop by the observed bad-step chance.
When a current signed field value \(f\) obeys \(|f|\ge a>0\) and both next
squares are sufficiently close to \(f^2\), a candidate next value lies near
either \(f\) or \(-f\). A near-negative alternative, combined with its
probability lower bound, contradicts the conditional martingale average when
\(\varepsilon\ll p_0a^2\). Thus the source obtains local sheet coherence; it
then handles small amplitudes and continuous-root neighborhoods separately.

`scripts/audit_protected_sheet_martingale.py` is a deliberately narrower,
exact finite ledger. For supplied rational complex values at one two-branch
decision, it checks: probability normalization and lower bounds, the exact
conditional martingale identity, a declared nonzero protection threshold,
square errors, and positive projection onto the current sheet. It records the
last condition rather than pretending that finite arithmetic derives the
source's uniform \(K\), its protection event, or the lattice probability
bound. The positive fixture is a normalization check; the rejecting fixture
has a sign switch and a square error outside the declared budget.

**Boundary.** This does not construct the FK--Ising fermion, verify its
bounded-martingale interpretation, establish the uniform \(p_0\), prove
Equation (3.3), pass to the limit, select a signed field through swallowing,
or identify massive SLE. It is only a finite conditional-decision audit that
must be used after those source-specific hypotheses have independently been
established.
