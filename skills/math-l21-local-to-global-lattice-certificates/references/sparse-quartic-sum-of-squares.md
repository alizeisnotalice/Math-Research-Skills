# Exact sparse quartic sum-of-squares check

Use `scripts/check_sparse_quartic_sum_of_squares.py` when a caller supplies a
JSON table of quadratic residuals and a separately supplied expanded sparse
polynomial.  It parses both inputs using only the Python standard library,
forms every square by sparse integer multiplication, and compares the
coefficient maps exactly.

## Accepted JSON schema

The top-level object contains `variables` (positive integer), `parameter`
(`C=<positive integer>^<positive integer>`), `input` (one-based coordinate),
and a nonempty list `residuals`.  Each residual has a string `name` and a
nonempty list `terms`; every term has exactly `parameterPower` (nonnegative
integer), `monomial` (a list of zero, one, or two one-based coordinates), and
an integer `coefficient` (integer literal or JSON integer).  The row denotes
the sum of `coefficient * C^parameterPower * product(x_i)`.

The expanded file must be one ASCII expression with no whitespace (one final
line feed is accepted for a hand-written fixture).  Its only
factors are decimal integers and `xN` or `xN^E`; its signed monomials must not
repeat.  This narrow grammar makes its meaning and failure modes auditable.

## V22 finite replay

For the Version-22 data pin `eb618fce9aac93acc9eafdafcaa6dd3ead0a3d8f`, run:

```sh
python3 -B scripts/check_sparse_quartic_sum_of_squares.py \
  --quadrics /path/to/quadrics.json --expanded /path/to/expanded175.txt \
  --expected-variables 175 --expected-rows 147 --expected-terms 3196 \
  --expected-degree 4 --require-full-coordinate-support \
  --require-primitive-content --require-input-square-binding \
  --expect-quadrics-sha256 e4ae76cf168cf634e9aa099d08cf1d9847e93dd165c26f8f07f09593cb551ff4 \
  --expect-expanded-sha256 efc0be237413e25f1308d0a2e8fa1750c5de526a83046cc3aac5123ea12d4292
```

At that pin the input declares coordinate 1, and its row named
`inputSquare.definition` contains `x1^2` with coefficient one.  The optional
input-binding check verifies that row-level normalization and the resulting
coefficient of `x1^4`; it does not interpret the coordinate semantically.

The script emits both input digests, counts, degree, coefficient content,
support size, normalized-input fields, and up to five exact differences on a
rejection.  Its self-test uses only the tiny two-coordinate fixtures in this
skill; no upstream table is copied into this repository.

## Boundary

An accepted result establishes only the exact displayed identity
`expanded = sum(residual_i^2)` for the supplied files and selected finite
normalizations.  It does not establish any zero-set interpretation,
Diophantine representability/definability assertion, rational solution,
manuscript correspondence, Lean replay, or external arithmetic theorem.
