# Quasi-Riemann finite local gates

The current OpenAI manuscripts are used here under the requested default
acceptance policy. The checker below isolates three finite, reusable logical
steps; it is not a reimplementation of their global analytic argument.

## Finite Euler-factor nonvanishing

For the alternate 11/12 manuscript, physical p.12 writes
`L_{S,K}(s,nu)=L_K(s,nu) product_{p in S}(1-nu(p)N(p)^(-s))` and observes that
the omitted factors are nonzero in `Re(s)>0`. For an explicitly supplied
finite list of norms and a finite-order value of modulus one, this follows
from `|nu(p)N(p)^(-s)|<1`. The script checks that implication exactly from
rational `sigma_lower` and integral norms. It does not test, or infer,
nonvanishing of the L-function.

Source: *The Quasi-Riemann Hypothesis* (alternate 11/12 proof), physical p.12,
SHA-256 `f919b57829b178c8e60e7c17b018cf773e7907cf642ef5a3347d8a826e8dbf18`.

## Near-one normalization gate

The September manuscript defines `H_eta` at physical p.71 and records the
uniform estimate `sup_{Re(s)>7/8}|H_eta(s)-1| <= 1/2` in (10.2). Given such a
uniform bound as an external certified premise, the reverse triangle
inequality gives `|H_eta(s)| >= 1/2` on that domain. The checker only
validates this last finite logical implication; a JSON number is not evidence
for the domain-wide bound itself.

Source: *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s)>7/8*,
physical p.71, SHA-256
`8fe93046f8cf5ef1ba5969c89addc02d76311adc4ee907509ff9cd96f7ec99e7`.

## One recursive scale-transfer edge

Physical p.21, Proposition 5.4, constrains a transferred tuple by
`Sigma'=X'F'`, `H' <= HL Sigma F`, `H'Sigma' <= H Sigma`, and `Sigma' <= L`,
under `max(H,LF)<=Sigma`. The checker tests one fully specified rational edge
and an optional separately supplied induction cap. It does not quantify over
the supremum in (5.11), provide the analytic inequality, or prove that a
finite iteration closes.

Source: *The Quasi-Riemann Hypothesis* (alternate 11/12 proof), physical
pp.21--22, SHA-256
`f919b57829b178c8e60e7c17b018cf773e7907cf642ef5a3347d8a826e8dbf18`.

## Use

Run `scripts/check_quasi_riemann_local_gates.py` on one of the three example
JSON files. The output deliberately labels its limited scope and never
reports a zero-free region.
