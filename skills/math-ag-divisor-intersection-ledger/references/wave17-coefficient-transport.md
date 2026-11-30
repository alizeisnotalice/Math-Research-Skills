# Exact coefficient transport across three algebraic-geometry interfaces

The three local manuscripts below share a limited reusable core: once the
geometric construction has supplied a *complete finite coefficient table*, the
remaining transport is exact arithmetic in `Fraction`.  The calculator is
`scripts/ag_divisor_intersection_ledger.py`; it adds three task kinds rather
than attempting any of the papers' global conclusions.

## 1. Rounded-section multiplication

*Uniform effective log Iitaka fibrations for fourfolds*, OpenAI manuscript,
SHA-256 `8036215575dbf6199927ae50571f50d8e89928b091dc07fa723fec2cbfe5a41e`,
physical pp. 7--8, Lemma 2.3 and its proof.

For a caller-supplied normal-projective contraction and
`D ~_Q f^* A`, the paper multiplies a degree-`m` section `u` by
`s^(k-1)` and uses the coefficientwise inequality
`k floor(mD) <= floor(kmD)`.  The `rounded_section_multiplier` task checks
the two input pole inequalities and the resulting pole inequality for one
explicit pair of rational sections.  It also exposes every coefficient of the
floor gap.  It does not construct `H^0`, prove the contraction hypotheses,
show a section is nonzero, or prove a ratio-field or Iitaka conclusion.

## 2. SNC monomial retraction

*Fujita's freeness conjecture*, OpenAI manuscript, SHA-256
`73aefa0b0e5578dfba86cca2231608f2ba628519238cad062e49b3dc095be40b`,
physical p. 4, Lemma 2.2 and equation (2.3).

On a caller-supplied log resolution with SNC components `E_j`, and with
weights `u_j = v(E_j)`, the manuscript states

`v(D_i) = sum_j u_j ord_{E_j}(D_i)`,
`A(v) >= sum_j u_j A(E_j)`.

The `snc_monomial_retraction` task checks the finite dot products and the
one-sided discrepancy comparison.  It does not produce a log resolution,
identify a centre, establish that the weights come from a valuation, or
calculate a log canonical threshold.

## 3. Scaling exceptional value

*Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*,
OpenAI manuscript, SHA-256
`37e6d650c989c3fb3316987648aff5865f1615323274b50e5bea4794155bd22f`,
physical pp. 8--10, equations (3.2)--(3.3).

For caller-supplied MMP scaling values and discrepancy increments, the draft
writes

`F_i(t;u) = sum_{j<i} (1 - t/lambda_j) Delta_j(u)` for `0 < t <= lambda_i`.

The `mmp_scaling_exceptional_ledger` task replays exactly that finite sum,
rejecting a nonmonotone scaling table, negative increment, or a mismatch with
the supplied exceptional value.  It does not construct an MMP, establish
klt/nef/semiample properties, identify canonical pullbacks, or prove
termination.

## Executable examples

```bash
python3 scripts/ag_divisor_intersection_ledger.py examples/wave17-coefficient-transport-positive.json
python3 scripts/ag_divisor_intersection_ledger.py examples/wave17-coefficient-transport-rejected.json
```

The first contains a concrete `P^1`-style coefficient table
`D = 3/2 [infinity]`, `s=t`, `u=1`, together with two rational SNC rows and a
two-step scaling row.  Its output is exact: the three checks respectively
give the product margin `(zero,infinity)=(1,2)`, weighted orders `(8,5)` with
lower discrepancy `3`, and scaling exceptional value `2/9`.  The second
input deliberately disagrees with both the scaling sum and an SNC valuation
order/discrepancy bound and must exit nonzero.

All sources are current OpenAI manuscripts pinned by the SHA above; under the
user's stated policy they are treated as source-correct, not independently
reproved here.
