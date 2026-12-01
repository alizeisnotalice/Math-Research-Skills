# Exact one-sided Sondow-form optimization

Use `scripts/check_sondow_one_sided_optimum.py` after another method has
already supplied exact rationals `A`, `E>0`, and optionally `B>0`, satisfying
the strict one-sided enclosure

\[
                         A<Bx<A+E.
\]

It normalizes to `A/B` and `E/B`, then computes, with rational arithmetic
only,

\[
 H=\min_{q\ge1}\left\{q\left(\frac{A+E}{B}\right)-\left\lfloor q\frac AB\right\rfloor\right\}.
\]

Use `B=1` when the input already is `A<x<A+E`. This is the default, so the
minimal input has only `A` and `E`.

Its output pair `(q,a)` is primitive and has `a=floor(q*A/B)`. Consequently
the enclosure implies the strictly positive, conditional gap

\[
                         0<qx-a<H.
\]

This is an exact finite certificate for the supplied interval.  It does not
produce an enclosure for Euler's constant, prove irrationality, or turn a
sequence of finite certificates into an infinite sequence.

```sh
python3 -B scripts/check_sondow_one_sided_optimum.py \
  --input examples/sondow-one-sided-rational.json
python3 -B scripts/check_sondow_one_sided_optimum.py \
  --input examples/sondow-one-sided-todd-small.json
python3 -B scripts/check_sondow_one_sided_optimum.py --self-test
```

## Farey certificate and scope

The program uses the normalized interval \((A/B,(A+E)/B]\), starts from the
two unbounded Farey parents `(1,floor(A/B))` and `(0,1)` in `(denominator,numerator)`
orientation, and batches repeated Stern--Brocot moves by exact integer
division.  It returns lower and upper parents plus their first mediant inside
the interval.  The determinant is one and all four endpoint comparisons are
reported.  The usual unimodular cone argument then proves the displayed
minimum over **all** positive denominators.  It is not a bounded search.

If the separately enclosed `x` were a reduced rational of denominator `b`,
the strict nonzero rational gap gives `b > 1/H`. This excludes only the
finite denominator range printed by the program.

The signed-cell interpolation tool emits `approximant`
(`A`), `endpoint_coefficient_B` (`B`), and the strict upper raw remainder
(`E`) for `B*gamma-A`. Pass those exact values only after verifying its
upstream enclosure. The Farey optimization accepts this normalization for any
positive `B`, but the R72 Todd correction presently composes directly only
when `B=1`; for `B!=1` the result is optimizer-only unless a separately
verified normalized correction is supplied.

The existing `certify_minimum_denominator_interval.py` instead finds a
rational *inside* a specified interval with least reduced denominator.  It is
useful Farey geometry but solves a different objective.  Here the lower Farey
parent is selected to optimize a one-sided integer form, not to select an
interior rational.

## Positive Sondow witness interface

For an actual R73 replay, use this exact `positive_witness` schema with
`B=1`:

```json
{
  "kind": "sondow-todd-compressed",
  "source_degree_L": 12,
  "integer_weight_count": 20,
  "max_integer_weight_bits": 19,
  "effective_weights_sha256": "..."
}
```

The verifier computes `m=ceil((2L+1)/q)`, `K=mq-1`, and
`y=m*{qA}`. It reconstructs the effective Todd vector of degree at most
`min(K,2L)`, checks its exact grid dot product, size fields, and SHA-256, then
checks that `y/(K+1)={qA}/q`. It emits only the compact facts, never the
ambient-degree coefficient vector. Any other `positive_witness` object is
explicitly retained as opaque metadata rather than called verified.
If `y=0`, the valid effective vector is still present but all its weights are
zero, so `max_integer_weight_bits: 0` is accepted.

## Round-73 L=384 source witness

The authoritative local Euler--Mascheroni research replay, round 73,
records the following compressed witness summary.  No expanded coefficient
vector is packaged here.

| field | value |
| --- | --- |
| source degree `L` | `384` |
| selected `q` | `760015879563667053622187163587315437945315439061272506` |
| selected `a` | `438693071258065398640861499312087804398442349577988013` |
| certified interval for `q*gamma-a` | `(692589057929/842498333348457493583344221469363458551160763204392890034487820288, 145982571585/52656145834278593348959013841835216159447547700274555627155488768)` |
| stated upper dyadic scale | `< 2^-177` |
| ambient degree | `q-1` |
| compressed effective degree and integer weights | `764` and `764` |
| maximum coefficient bit length | `760` |
| SHA-256 of ordered effective weights | `31d512454b350756c2c20759fac0dba1bef1f13298ff48c8c3ed25b6acbd0045` |

Source: `computation/formal/sondow_one_sided_optimum.json`, `positive_forms` record with `h=7`, replayed by its accompanying Python program.  This is provenance and a compact checksum record, not an independent irrationality proof.
