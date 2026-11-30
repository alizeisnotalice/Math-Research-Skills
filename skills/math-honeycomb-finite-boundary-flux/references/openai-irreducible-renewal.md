# Strict-bridge renewal and additive rewards

## Source and extracted component

This record distils the finite algebraic part of the OpenAI manuscript
*Renewal and changes of law for critical honeycomb walks* (26 September 2026),
PDF SHA-256
`d179fa55e4b82fed6e226b4d9b9894f4ea28c990283e0b55173dc98b10c42356`.
The source was first queued as a publication-version-only dependency hub.  Its
Proposition 2.2 and Lemma 2.3 (PDF pp. 6--7) are a separately usable component.

Fix a root port.  A strict bridge is cut at every row crossed exactly once.  If
the resulting irreducible pieces have positive integral heights and normalized
weights (p), unique ordered concatenation gives

[
 B=delta+B*p .
]

For a nonnegative reward (f) attached to one irreducible piece, set
(p_f(j)=mathbb E_p[f;H=j]).  Marking one piece and cutting immediately
before and after it gives the exact nonnegative-sum identity

[
 B_f=B*p_f*B .
]

The script checks finite coefficients of these two identities for an explicitly
supplied **complete finite** normalized law.  It uses rational arithmetic and
does not need, infer, or approximate the source's asymptotics.

## Required input and boundary

Each input record supplies a strictly positive integer `height`, a positive
rational `mass`, and a nonnegative rational `reward`; all input masses must
sum to one.  The result at a cutoff is exact for that finite law.

For an actual honeycomb application, separately establish the port convention,
strict-bridge condition, unique factorization, weight multiplication, and
normalization.  In particular, the checker does **not** establish any of:

- the source's finite bridge estimates;
- normalization of the real, infinite irreducible honeycomb law;
- a change of measure, a prescribed endpoint, a cylinder amplitude, a mass
  exponent, or a covering exponent.

The finite boundary-flux, marked-pair, and six-tile seam operations in this
skill remain independent operations; none may be silently substituted for the
factorization assumptions above.
