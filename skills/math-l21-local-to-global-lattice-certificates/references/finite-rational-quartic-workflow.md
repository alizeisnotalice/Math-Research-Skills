# Finite rational-quartic certificate workflow

This is a **decision procedure for supplied finite data**, not a proof of a
global Diophantine theorem.  It joins four independently checkable records:

1. an exact sparse quartic sum-of-squares expansion;
2. an explicitly supplied pair of rational elliptic-curve points and its
   rational pole witness;
3. the sound local valuation consequence of the three pole equations; and
4. a finite projective-contact separation calculation.

Keep the records separate.  In particular, exact agreement of a quartic with
a sum of squares does not make it the V22 quartic, a point-to-pole conversion
does not supply points, and contact separation does not transport a local
statement to a global theorem.

## Pinned inputs and source boundary

The V22 object referred to here is the release at commit
`eb618fce9aac93acc9eafdafcaa6dd3ead0a3d8f`; the associated PDF digest in
the release record is
`11b5217654f5f1f9476b19fcb387fc90498509ca62ad637a1b8bdf85274ef264`.
The finite sparse-SOS replay specified for that pin has 175 variables, 147
rows, 3196 expanded-polynomial terms, and separately pinned input hashes; see
[`sparse-quartic-sum-of-squares.md`](sparse-quartic-sum-of-squares.md).
The two release data files remain separately hash-pinned. On 2026-12-01
CPython 3.13.18 replayed the full data pair, returned zero coefficient
differences, and verified the primitive-content, full-coordinate-support and
coordinate-1 normalization checks. The 856-page manuscript at the printed
digest gives the expanded-data digest on PDF p. 33, and this digest matches
the replay input byte for byte. PDF p. 20 names `X=x_1` and `C=331^{21}`.
The finite identity leaves the forward point supply and the global gluing
premises in effect. Use the digests and exact command in
[sparse quartic SOS](sparse-quartic-sum-of-squares.md) for a repeat of the same test.

The two-point example is indexed to Bhargava--Burungale, arXiv:2611.16130v2,
physical p. 5: `j=7`, `k=113`, `n=21`, with `(28,98)` on `E_21` and
`(23548,3595130)` on `E_2373`.  The local source artifact digest recorded in
the current source ledger is
`11ab4dc80292a06dffedf5b3afadf5c11b5d56a0d916afb1910d1a04d62cf38f`.
These are provenance locators, not an acceptance of that paper's existence,
rank, or infinitude conclusions.

## Decision table

| Input decision | Concrete input and exact test | Accepted finite conclusion | Stop here: it does **not** establish |
| --- | --- | --- | --- |
| Sparse quartic SOS | `examples/sparse-quartic-sos-positive.json` and `examples/sparse-quartic-sos-positive-expanded.txt`; run `check_sparse_quartic_sum_of_squares.py` with the stated counts, degree, primitive-content, full-support, and input-binding gates | The supplied expanded polynomial equals the sum of squares of the supplied quadrics in `Z[x1,x2]`; the input row has coefficient 1 on `x1^2` and the resulting `x1^4` coefficient is 1 | Any meaning of its zero set, a rational solution, correspondence with the 175-variable release asset, or an integer-definition claim |
| Rational points to a pole witness | `examples/zq-v22-pole-curve-pair.json`; run `check_zq_v22_native_pole_witness.py` | For its supplied points and `d=112/225`, the three rational residuals vanish for `(e,p,U,V,q)=(3/4,15/16,29/15,113/580,1265/464)` | Existence of such curve points for a new input, the point-supply theorem, or a converse from arbitrary local data |
| Local valuation obstruction | A rational six-tuple satisfying `e^2+d p^2=1`, `UV=e(1-d)`, `U^2-V^2=dq^2`; run `check_zq_v22_local_valuation.py` on a supplied JSON record | Every negative valuation `v_l(d)` is even (including `l=2`); equivalently the reduced denominator of nonzero `d` is a square | The reverse implication, positivity, a dyadic square class, any point supply, or a global parameterization |
| Projective contacts | `examples/zq-v22-projective-contact-negative-valuation.json`; run `check_projective_contact_transfer.py` | For the declared ten contact rows, all determinant/content support lies in the declared exception list; at the supplied good prime `73`, `v_73(t)=-1` and no primitive row is divisible by `73` | A height inequality, the radical/local-model transfer, or any global Diophantine conclusion |

The four checks may be used as a proof ledger only after each row's input
files, digests, command line, and output are preserved.  A rejected finite
row is a rejected input claim, not evidence against a broader assertion.

## Reproducible fixture replays

Run from this skill directory with the local environment used for this note:

```sh
python3 -B scripts/check_sparse_quartic_sum_of_squares.py \
  --quadrics examples/sparse-quartic-sos-positive.json \
  --expanded examples/sparse-quartic-sos-positive-expanded.txt \
  --expected-variables 2 --expected-rows 2 --expected-terms 4 \
  --expected-degree 4 --require-full-coordinate-support \
  --require-primitive-content --require-input-square-binding

python3 -B scripts/check_zq_v22_native_pole_witness.py \
  examples/zq-v22-pole-curve-pair.json

python3 -B scripts/check_projective_contact_transfer.py \
  examples/zq-v22-projective-contact-negative-valuation.json
```

These were executed on 2026-12-01.  The first reported exact equality with
four terms and zero differences.  The second reported all three equation
residuals as zero.  The third certified the stated `Z_p` separation outside
the supplied exception list and reported `v_73(t)=-1` with no positive odd
contact form.  They are small regression fixtures, not a replay of the
release-scale quartic.  For a separate valuation fixture, use
`examples/zq_v22_local_valuation_positive.json` with
`check_zq_v22_local_valuation.py`.

## Exact V22 gates that remain outside this workflow

The source's local-pole *converse* has all of the following hypotheses:

\[
0<d<1,\qquad \text{the reduced denominator of }d\text{ is a square},
\qquad d/7\in\mathbb Q_2^{\times 2},\qquad v_2(d)\geq4.
\]

It also requires either a square complement `1-d=eta^2`, or supplied
positive integers `n,k`, a factorization `1-d=k eta^2`, and nonzero-ordinate
points on both `E_n` and `E_{nk}` with the required abscissa square classes.
The finite point checker verifies this construction only *after* those points
are supplied.  To invoke the cited existence result one must separately
check its squarefree-twist and mutual quadratic-residue assumptions; a Monsky
kernel vector alone is not a rational point.

Even after a valid local pole record, the local-to-global transport is a
separate argument.  In the V22 dependency map it retains, among other
things, the height theorem for the original contact forms, the relevant local
model/radical and conductor transfer, the scalar and shared-product
valuation antecedents, the chart and formal-ratio premises for the Lucas
comparison, and the simultaneous prime/conditional point suppliers.  The
contact checker proves only the displayed projective `Z_p` separation outside
its declared exceptions.  It cannot discharge those transport premises.

Consequently the full 175-variable V22 property remains unverified here:
this note neither proves the release quartic's coefficient identity nor a
zero-set interpretation, completeness, a definition of `Z` in `Q`, or a
Lean theorem binding that explicit quartic and its first coordinate.

## Related records

- [Sparse quartic sum of squares](sparse-quartic-sum-of-squares.md)
- [Native pole witnesses](zq-v22-native-pole-transfer.md)
- [Local valuation obstruction](zq-v22-local-valuation-obstruction.md)
- [Projective-contact transfer](zq-v22-projective-contact-transfer.md)
- [Monsky finite checker](monsky-finite-checker-usage.md)
- [Bhargava--Burungale source ledger](bhargava-burungale-2026-monsky-source-ledger.md)
- [V22 release evidence](zq-v22-release-evidence.md) and
  [dependency audit](zq-v22-dependency-audit.md)
