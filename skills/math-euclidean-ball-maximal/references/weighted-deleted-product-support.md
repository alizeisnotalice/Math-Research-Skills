# Weighted deleted-product support

This card is an **asymptotic route selector**, distilled from Euclidean-ball
rounds R278--R283.  It is deliberately narrower than a general weak `(1,1)`
claim and deliberately stronger than a numerical experiment: it records the
precise product-separation hypothesis under which R283 proves a uniform
bound.  Use
[`check_ball_deleted_product_support.py`](../scripts/check_ball_deleted_product_support.py)
to certify a finite input's exact structural hypotheses and an optional
single-scale rational pair-energy envelope.  The checker cannot make the
asymptotic constants effective.

Let
\[
 P=\sum_{a\in A}w_a\delta_a,\qquad W=\sum_{a\in A}w_a,
 \qquad Q=\frac{\alpha|\{MP>\alpha\}|}{W}.
\]
The level set is strict and all weights are positive.  Normalize by a largest
critical atom, so that
\[
 \max_{a\in A}w_a=\alpha\omega_n=1.
\]
Here `A` must be an arbitrary (possibly very sparse) subset of
\(S_1\times\cdots\times S_n\), where every finite one-dimensional set
\(S_i\subset\mathbb R\) is `d`-separated.  The weights need not factor,
need not be comparable, and may be correlated with the deleted sites.

## Safe R283 conclusion

There are absolute constants \(B,C\) and an absolute sufficiently-large
dimension condition such that
\[
 d\sqrt n\ge B\quad\Longrightarrow\quad
 \alpha|\{MP>\alpha\}|\le CW.
\]
Both constants and the onset dimension are unspecified in the source.  Thus
this is a **uniform boundedness result for a restricted class**, not an
effective finite-`n` test, not a displayed numerical value of `C`, and not a
claim that \(Q\to1\).  A finite configuration satisfying the checker can
only be labelled structurally compatible with this route.

The proof has three payments.

1. A radius below `d/2` captures at most one atom and is paid by its critical
   ball; together these cost at most `W` after the normalization.
2. At sufficiently large separation, a successful witness has radius below
   `4`; this uses the product cell count and \(w_a\le1\).  It is not an
   independently effective cutoff in this card.
3. On logarithmic windows of width \(n^{-1/2}\), the source-and-direction
   distribution controls far atoms by the symmetric pair energy
   \[
   \frac2W\sum_{a,c}\sqrt{w_aw_c}\,q_{ac}^2e^{-q_{ac}^2/16},
   \qquad q_{ac}=\frac{\sqrt n\,|a-c|}{s}.
   \]
   Product separation bounds its Gaussian row sums; after discarding one
   joint exceptional set, the radial and scale derivatives separate the
   windows.  This joint step is why arbitrary mass ratios do not reduce to a
   per-source high-probability assertion.

## Do not merge the predecessor scopes

| Round | Input class | Safe output | Boundary |
| --- | --- | --- | --- |
| R278 | finite subsets of a cubic grid with arbitrary positive weights in the subcritical mesh regime | high-tail bounds for captured mass | It does not bound the complete level set. |
| R279 | an equal-weight **contiguous** grid box, side `M=n^2` | completes the intermediate-mass estimate; for `4<=A<8`, `limsup Q<=1`, with a coarser subcritical bound for `A<4` | No arbitrary deletion or irregular weighting. |
| R280 | the same equal-weight contiguous box | for sufficiently large `n` and absolute but unspecified `B`, `d sqrt(n)>=B` gives `Q<=C` | Its brief bounded-downweight corollary has an average-mass loss; it is not R283. |
| R281 | a **full Cartesian product** of one-dimensional separated sets, with tensor-product weights satisfying the coordinate log-Lipschitz condition | bounded `Q` at large `d sqrt(n)` | Deleting arbitrary vertices destroys the coordinate factorization.  Deleting whole coordinate layers can preserve a product. |
| R282 | an arbitrary deleted subset of a Cartesian product, all surviving atoms equal weight | bounded `Q` at large `d sqrt(n)` | Arbitrary unequal weights were still open at this stage. |
| R283 | an arbitrary deleted subset with arbitrary positive, correlated weights | the uniform boundedness stated above | No effective `B,C`, no onset dimension, no general-input conclusion. |

In particular, R279 and R280 remain equal contiguous-box results; R281 is
weighted but full-product; R282 allows arbitrary deletion but equal weights;
only R283 permits both arbitrary deletion and arbitrary weights.

## Exact finite gate and diagnostic

The checker takes exact rational coordinate locations and masses.  It checks
that all sites lie in a declared Cartesian product, each coordinate set is
`spacing`-separated, sites are distinct, weights are positive, and the
normalization has maximum mass exactly one.  It reports exact squared
separations and \(n d^2\).  It intentionally does **not** compare
\(d\sqrt n\) with the unpublished `B`.

An optional `directional_budget` is only a finite diagnostic.  For a listed
reference radius `s`, an exact rational upper bound is computed for the
far-pair expression using
\[
  2\sqrt{uv}\le u+v,\qquad
  e^{-x}\le\left(\sum_{j=0}^{m}\frac{x^j}{j!}\right)^{-1}.
\]
This provides a checkable one-scale envelope after a user-chosen far cutoff;
it neither proves the required Gaussian product row bound across all windows
nor certifies the R283 theorem.  The included positive example has deleted
sites and a mass ratio `64`; the rejected example has coordinate separation
strictly below its declared spacing.

```sh
python3 -B scripts/check_ball_deleted_product_support.py \
  --input examples/ball-deleted-product-support-positive.json
python3 -B scripts/check_ball_deleted_product_support.py --self-test
```

## Source record

Source project: `euclidean-ball-maximal`; source revision `54da991` (R283),
with R278--R282 pinned by the commits in the table below.  The original
verifiers were replayed with `python3 -B`; all exited successfully.

| Round and revision | `report.md` SHA-256 | `verify.py` SHA-256 | Replay result |
| --- | --- | --- | --- |
| R278 `78ae852` | `472668eca63ab1c50c9a73ed0a03511f90dc444f730acae9d219056da5a7a074` | `1deb719429816790296fd1fb2250e682b81ec4b953cb8a9b9f331fc58cd9ccb6` | 108 direct configurations; four scaled-integral checks |
| R279 `3511635` | `960277c311643a716afbbf6b0807af874b08c5077848037346a6e0ed1f19387b` | `92bc046bc11da6319b65c70e64bb0783f28e36a0ed7850ed7960ead616bb7926` | 36 successful comparisons |
| R280 `7c34387` | `52f298d91fb6af9ae79dfd6c39ef9b3ee8df1ddfa50c34471a0390e759d5c55a` | `4c30a5c0b4fc19ac784534a5bea586a1d7327ee2f55d8829fae6c68ff8f167f` | four derivative and three window-separation checks |
| R281 `17596eb` | `1ffb8d03c55648d4a2623ddf81eda3145a529bf434975d99ed9e5cc6be62a2e9` | `af95011a489141bca185bfcd97f57ac548e04c6eaefb0af1772f401dc31c7aa6` | 108 independent scale comparisons |
| R282 `7bb3f16` | `7f62bffa5337bc2b5fdd95efcdc3d2d6e050c812a7679108bfe0a75eeeac3d2c` | `114e469dd3aebee3fafe1a211993f00dc79d2d7c32f0ebba9a8d2366a7fa1e55` | 144 correlated-configuration checks |
| R283 `54da991` | `08e587937457f789271188ae90d1bd66d669035cccafcdc226654fb360d39b12` | `b31282f48c3563ea8b556e75fa4069dba7e6b5816a868877a6cefccbf694b5ac` | 144 weighted comparisons, mass ratio `2^44` |
