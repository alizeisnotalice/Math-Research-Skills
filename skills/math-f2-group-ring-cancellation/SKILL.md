---
name: math-f2-group-ring-cancellation
description: Verify finite group-ring certificates, including characteristic-two labelled cancellation, cyclic trace identities, and Hattori--Stallings class coefficients for a supplied rational idempotent; it does not establish torsion-freeness, nonzero factors, or a general Bass conjecture.
---

# Finite group-ring certificates

Use this skill when two finite labelled graph components are proposed as supports for sums in an F2 group algebra and the cancellation is meant to follow from simultaneous same-label steps.

Run `scripts/check_f2_cancellation.py certificate.json`. The certificate supplies directed labelled edges for both components, a fixed-point-free inverse on edge labels, vertex labels `g_x`, inverse right labels `h_y^{-1}`, and an exact finite multiplication table for every product queried. The script checks connected full supports, inverse-edge closure, odd common outgoing-label counts at every pair, constancy of `g_x h_y^{-1}` along each simultaneous-step component, and even component size. On success, every component contributes zero to the proposed product over F2.

Read [the certificate contract](references/group-ring-parity-certificate.md) before preparing data. The finite verifier accepts the group-label multiplication table as an oracle: it does not prove associativity, that the labels come from a group presentation, path-label well-definedness, root separation/nonzeroness, or torsion-freeness/asphericity.

## Cyclic trace identities

For a finite group table and an exact rational complex idempotent matrix, run `scripts/check_cyclic_trace.py certificate.json`. It checks the full group law, the idempotent equality, and the three finite analogues of the tuple identities in the cited ℓ¹-Bass manuscript: total class weight, twisted rotation, and every insertion/deletion sum through the requested dimension. The input is a finite, exact subcase of the source's absolutely convergent setting. Read [the cyclic-trace contract](references/cyclic-trace-certificate.md) before preparing it.

## Hattori--Stallings class coefficient

For one explicit finite group-ring idempotent and one conjugacy class, run `scripts/check_hattori_stallings_coefficient.py certificate.json`. It recomputes the complete finite group law and exact idempotence, constructs the stated conjugacy class, and verifies its exact rational-complex diagonal class coefficient. This makes the coefficient preserved by the tuple identities inspectable. Read [the coefficient-certificate contract](references/hattori-stallings-coefficient-certificate.md); it is neither a general trace-vanishing proof nor a torsion-free test.

## OpenAI 原稿中的方法

- [OpenAI finite representation interfaces](references/openai-representation-200-206.md)
- [Scoped Bass trace interfaces](references/wave4-pa2-bass-trace.md)
- [Integral Donovan scope disposition](references/wave23-integral-donovan-scope.md)
