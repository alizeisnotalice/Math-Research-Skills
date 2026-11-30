# Bounded Sondow dense-relation search

`scripts/search_sondow_signed_relations.py` turns a short, explicitly chosen
interval of Sondow rows into exact candidate relations.  It is intended to
feed `sondow_dense_kernel.py` and the signed-beta certificate, rather than to
replace either verifier.

The input must state `N`, `range.start`, and `range.end`.  It also states an
integer `coefficient_bound`, a hard `max_enumerations`, and one of these Abel
filters:

- `none` retains every nonzero integer-form candidate.
- `either` accepts either strict Abel orientation.
- `positive` and `negative` accept only the corresponding orientation.

The script computes every prime-exponent row twice using the two exact
implementations in `sondow_dense_kernel.py`.  It obtains a rational RREF
nullspace, clears denominators in its basis vectors, and recomputes prime
cancellation for every enumerated candidate from the independent rows.
Every returned `certificate_input` is consequently usable unchanged as the
input object for `sondow_dense_kernel.py`; it has `N`, a range object, and a
dense integer `weights` array.

The returned integral basis consists of primitive vectors spanning the
rational kernel.  It is not asserted to be a saturated integer kernel basis.
Accordingly, the only exhaustive claim is exactly the one printed by the
tool: all nonzero coefficient tuples in the finite box
`[-coefficient_bound, coefficient_bound]^d` for that displayed basis were
examined.  An empty result is not a no-relation claim for the full integer
kernel, for a larger coefficient box, or for another interval.  The script
refuses to run a box larger than `max_enumerations` rather than silently
sampling it.

Candidates with `A=B=0` are discarded and counted separately.  A retained
pair means only that the formal integer linear form is `B*gamma-A`; it does
not establish that its residual is nonzero.  The Abel orientation is the
existing sufficient finite sign gate and does not yield an infinite family.

```sh
python3 -B scripts/search_sondow_signed_relations.py \
  examples/dense-search-n1-end5.json
python3 -B scripts/sondow_dense_kernel.py \
  examples/dense-search-n1-end5-certificate.json \
  --require-exact-cancellation --require-nonzero-abel
```

The first example has a one-dimensional rational kernel for the five public
rows `j=1,...,5`.  It is deliberately a compact finite regression example,
not a short relation suitable for a denominator bound or an irrationality
argument.
