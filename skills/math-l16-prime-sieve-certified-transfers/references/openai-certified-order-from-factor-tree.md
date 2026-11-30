# Certified order from a supplied factor tree

Scoped reference. *Exact quantum factoring over a fixed finite gate set*
(OpenAI, 25 Sep 2026), SHA-256
`35e89279253b6c8ae5ae7c941283b4b9de517243564f87e9b323ffeae4a85699`,
physical pp. 12--13. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf).

The source uses an already completed factor tree to recover the factorization of
\(\varphi(m)\), then starts at \(v=\varphi(m)\) and repeatedly replaces
\(v\) by \(v/q\) exactly when \(q\mid v\) and \(a^{v/q}=1\pmod m\).  By
Lagrange's theorem and the terminal no-extra-prime-factor test, the final
integer is \(\operatorname{ord}_m(a)\).  The paper uses this retrospective
calculation to evaluate transitions; its quantum generation and exact-probability
claims are not part of this finite certificate.

Run `scripts/certified_order_from_factor_tree.py n a p1^e1 ...`.  It checks
the supplied distinct prime powers by trial division, requires that they multiply
to `n`, reconstructs \(\varphi(n)\), and outputs the exact order for the given
unit.  It does not discover or certify an absent factor tree, make a quantum
claim, or state a complexity bound beyond this concrete finite computation.
