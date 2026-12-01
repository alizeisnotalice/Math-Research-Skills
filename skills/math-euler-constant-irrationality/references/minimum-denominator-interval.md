# Least denominator in an exact rational interval

`scripts/certify_minimum_denominator_interval.py` accepts a nonempty finite
interval with exact rational endpoints and independently specified endpoint
membership.  It returns one rational with the least positive reduced
denominator in that interval.  This is a finite Farey-geometry certificate,
not an irrationality criterion and not a statement about any named constant.

Use strings (or JSON integers) for endpoints; binary JSON numbers are rejected.

```json
{
  "lower": "1/3",
  "upper": "1/2",
  "lower_included": false,
  "upper_included": false
}
```

```sh
python3 -B scripts/certify_minimum_denominator_interval.py \
  --input examples/minimum-denominator-interval-open.json
```

The procedure first detects a contained integer, which is automatically
optimal.  Otherwise it subtracts `floor(lower)`, leaving an interval in
`[0,1]` with neither endpoint integer admitted.  It begins with the unimodular
Farey parents `0/1` and `1/1`.  When their mediant is outside the requested
interval, it performs the maximal run of identical Stern--Brocot updates by
exact integer binary search.  This makes a very large continued-fraction
partial quotient a logarithmic-time event rather than a denominator-by-
denominator loop.

At termination the selected fraction is the mediant of returned parents
`a/b < c/d`, whose determinant is `ad-bc=-1`.  The tool checks that both
parents are excluded on opposite sides and that the mediant satisfies the
open/closed endpoint flags.  The classical Farey-neighbour lemma says every
reduced fraction strictly between those parents has denominator at least
`b+d`; the mediant has exactly that denominator.  Since the whole requested
interval lies strictly between the excluded parents, this proves minimality.

Run `--self-test` for independent bounded enumeration over many signed,
open/closed rational intervals, together with a large-partial-quotient case.
The enumeration is a test aid, not the certificate method.

## Optional composition with an existing gamma enclosure

For a Gregory positive-kernel input accepted by the companion local program,
`--gamma-kernel` reruns that program and only proceeds if the original
logarithms cancel and it returns a strict reduced form `q*gamma-p`.  It maps
that strict interval affinely to a strict gamma interval, then applies the
same generic Farey certificate.  The resulting bound excludes only the listed
finite range of reduced rational denominators; it is not an irrationality
proof.

```sh
python3 -B scripts/certify_minimum_denominator_interval.py \
  --gamma-kernel examples/minimum-denominator-interval-gamma-kernel-128.json
```
