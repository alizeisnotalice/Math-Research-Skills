# Near-peak all-scale parameter ledger

Use `scripts/check_ball_near_peak_budget.py` when a proposed application of the
round 261--263 near-peak argument needs an exact parameter audit.  The input
is one JSON object with exact rational strings.

```bash
python3 -B scripts/check_ball_near_peak_budget.py \
  --input examples/ball-near-peak-r263-parameters.json
python3 -B scripts/check_ball_near_peak_budget.py --self-test
```

Required fields are `dimension`, `epsilon`, `q`, `relative_radius_t`, and
`thin_band_s`.  The inherited R261 all-scale gate requires `0<t<1/4`.  It
checks `epsilon <= q^2` and
`2q + n*t^2 <= s/2`, then returns directed rational enclosures for

- `d = epsilon exp(12n)`
- the local capture lower bound `p = (t/3)^n/(1+d)`
- the round 261 radial shell and residual-cover terms
- the round 262 directional term `2n exp(-A)/A` with
  `A = s^2/(32nt^2)`
- the round 261 and round 263 sampling ratios.

The exponential bounds are rational Taylor certificates.  The positive fixture
also checks membership in the round 263 sufficient family
`epsilon <= n^{-(1+beta)n}`.  This is only a finite member test.  Its limit
statement requires `n` tending to infinity with fixed positive `beta`.
When the exponent is nonintegral, the checker instead tests the exactly
equivalent rational inequality `epsilon^b <= n^(-a)` for
`(1+beta)n=a/b`.

## Scope and current result

The result concerns the whole observation union

\[
 E=\{x:\exists r>0,\ P(B(x,r))>\lambda V(r),\
       \int g_r(x,a)\,dP(a)<\epsilon P(B(x,r))\}.
\]

There is no hypothesis of a lower captured mass, finite atom count, local
doubling property, or restricted radius range.  The ball is open and the
inequalities are strict, as in the source.  The complete heat-maximal strict
near-peak set is contained in this `E`.

Round 261 proves the fixed-dimension limit and gives the sufficient condition
`epsilon <= (n+1)^(-16n)` for a high-dimension limit.  Round 262 improves the
sufficient scale to
`epsilon^(1/(3n))*sqrt(n log(n+1)) -> 0`.  Round 263 is the stronger route
incorporated in this frozen reference.  It replaces the local `epsilon/p^3` estimate by
`epsilon/p^2` and proves the sufficient condition

\[
 \epsilon^{1/(2n)}\sqrt{n\log(n+1)}\longrightarrow0,
\]

for the unrestricted union.  In particular
`epsilon=n^{-(1+beta)n}` works for every fixed `beta>0`.

The source states absolute constants `c,C` in its local sampling theorems
without numerical values.  Therefore the checker exposes the exact ratios but
does not claim a finite numeric upper bound for `lambda*|E|`.  It also does
not turn a single finite input into an asymptotic conclusion.

## Relation to rounds 258--260

Round 258 applies to a fixed finite atom count.  Round 259 adds a positive
captured-mass threshold.  Round 260 transfers a small-mass copying statement
but does not bound an arbitrary full layer by itself.  None of those caveats
may be used to weaken the quantifiers of rounds 261--263.  Conversely, these
rounds do not settle the unrestricted fixed-epsilon endpoint or a fully
dimension-uniform epsilon-to-zero limit.

## Frozen source record

This reference was distilled from the read-only local project
`euclidean-ball-maximal`.
It is frozen to the commits through R263 listed below.  Later project rounds
are not represented here until separately checked.

| Round | Commit | Report SHA-256 | Verifier SHA-256 |
| --- | --- | --- | --- |
| 258 | `c8f9798b06f0a5098e74d81d6ff3ca2ce72a9b65` | `229ec4e78ce10ff973d15df17a0e11a5176adbdc6f82c4be7315eb76d0740477` | `e745b836b66a1ee05f6ad4a42f4af42c99757d91bac98337f2c0f7d1a0abc030` |
| 259 | `134d11f2b3701f3b81ff5678420f82f98b944b11` | `855a8dfe676d8bfb404ab4a2b46c85f4adb0cb703a44beaa0614f08537b83306` | `82c3c5ce17ba934b9dc6aae19cbb3b12160e3616d3509be2134ce8a5ec38fd8b` |
| 260 | `06bd3b1c3dd4bd18a9a72190974e8e5f8ef2d2ad` | `fe57826c537d98bbad8d486b2705d8b3a4e6ec93ad710fa437235f41dab85413` | `0d1cfd9496529211913d9f4e16d1ceb9c4af5ffd957d8e13bed6dd5f5c79e4c9` |
| 261 | `52da5b5a5453170bdb67d53649ef9958d0118445` | `5dccdb3bbe05e424c9fbd36d8ce576d8ca3189e7cd3a9210847b8f010da88e97` | `b48ca998ef734fa4d26f02eebe63e529d799faed884476dcd20c643f0b9e9778` |
| 262 | `534b1905086c2f498bff1244604ff2146843ca03` | `7d94d5bf53cabebb67f6fd36406ba43ec1f6b15e424e120783bc53d65c6774c2` | `aca6ffe9ebc27638c4120974583ed35ad0b1378e2405ae4d7f26986d22331a9b` |
| 263 | `947c4c48a9373c058e0c7a45c3a359254f8aebac` | `978647ac0078d75701e8e5cf331c06ed162f3b2ff0da4baae7f11bfda0e2cd93` | `aa2fd23b0649ff86801e86a3b2bba6503782b1b31ae9f46b6b31a5cfb8cda149` |

The source verifiers were executed as a separate formula check.  Their finite
checks support the stated identities.  The all-Borel-measure and continuous
all-radius conclusions come from the corresponding reports.
