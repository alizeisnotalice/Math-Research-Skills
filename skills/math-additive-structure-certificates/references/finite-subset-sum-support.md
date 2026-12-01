# Exact finite positive-rational subset-sum support

`scripts/check_finite_subset_sum_support.py` computes the number of distinct
subset sums of a finite **list** of strictly positive rational numbers.  A list
is deliberate: repeated entries are separate selectable summands.  Decimal
floating point is never accepted.

The default convention is `include_empty: true`, so the empty sum `0` belongs
to the support.  This agrees with `FS(A)` in the locally verified frozen copy
of [arXiv:2605.05498v2](https://arxiv.org/abs/2605.05498v2), pp. 1--2.  Its
SHA-256 is `e1f2e63f37042ad5ee964997854c0279ca164720b53e1c8359bfbcfe67d995a7`.
Set `include_empty` to `false` only when the calling statement explicitly uses
nonempty finite sums.

The minimal input is:

```json
{"values": ["1/6", "1/3", "1/2"], "include_empty": true}
```

Values must be JSON integers or strings accepted by exact `Fraction`, such as
`"17/30"` or `"0.125"`.  JSON floating-point values are rejected.  Output
includes a common denominator, primitive integer weights, their rational
lattice unit, and the exact rational total.

For primitive positive integer weights `w_i`, the full lattice interval is
`0,...,sum(w_i)` (or `1,...,sum(w_i)` without the empty sum).
`exception_count_from_full_lattice_interval` counts its missing points.  A
`claim` can check an exact count and/or a complete lattice partition:

```json
{
  "values": ["1/6", "1/3", "1/2", "2/3"],
  "include_empty": true,
  "claim": {
    "support_size": 11,
    "exception_count": 0,
    "partition": {"support": [0,1,2,3,4,5,6,7,8,9,10], "exceptions": []}
  }
}
```

The partition coordinates are primitive-lattice integers, not rationals.  The
two lists must be a duplicate-free, disjoint partition of the full interval;
the claimed support is then checked against the enumerated support.

## Algorithms and resource status

After common-denominator scaling and gcd reduction, the script uses an integer
bitset when `sum(w_i) <= --bitset-max-total` (default: ten million).  Larger
instances use an exact sparse set guarded by `--max-states`.  Both count
distinct sums exactly.

If the sparse guard is crossed, output has `"status": "lower-bound-only"`
and `"exact": false`, with a certified lower bound from a processed prefix.
It is not an exact count, and exits with code 2.  Malformed input or a failed
claim exits with code 1.  `--at-most N` and `--at-least N` are evaluated only
after exact enumeration.

## Optional R103 concrete gate

Top-level `near_minimum_M` is separate from the generic enumerator.  It
requires the paper convention `include_empty: true`, at least four distinct positive values,
and `0 <= M <= n-4`.  As in Theorem 1.1 of the cited paper (pp. 4--6), it
reports both concrete comparisons: exact support against `n(n+1)/2 + 1 + M`,
and primitive total against `n(n+1)/2 + M`.  The field `near_minimum_criterion_met` is true when both tests pass. The field
`passed` reports agreement of the two tests, which also occurs when both bounds
fail. The theorem applies under the exact hypotheses on p. 2. Its proof uses
Lemma 2.1 at pp. 4–5 and the finite progression argument at pp. 5–6.

Run the fixtures:

```sh
python3 -B scripts/check_finite_subset_sum_support.py examples/finite-subset-sum-support-positive.json
python3 -B scripts/check_finite_subset_sum_support.py examples/finite-subset-sum-support-invalid.json
```

The first must pass exactly.  The second deliberately includes zero and must
be rejected because this checker is restricted to positive inputs.
