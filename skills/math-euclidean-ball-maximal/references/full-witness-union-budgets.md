# Full-witness low-variance and near-pair budgets

Use this reference when the proposed conclusion must control the **entire
union** of observation points having a qualifying witness.  It is not the
R233 radius-ordered new-volume partition: a point may have many witnesses,
including a qualifying submeasure that is not the row selected by a partition.

Run the exact-rational parameter checker from this skill directory:

```sh
python3 -B scripts/check_ball_full_witness_union_budget.py --input examples/ball-full-witness-near-pair.json
python3 -B scripts/check_ball_full_witness_union_budget.py --input examples/ball-full-witness-critical-cube.json
```

Inputs and outputs are JSON.  Rational parameters must be strings (for
example, `"99/100"`); binary floating point is not accepted.

## Low variance (R234)

If every qualifying witness contains a positive submeasure with normalized
variance at most \(v r^2\), \(0\le v<1/2\), then for every
\(2v<a<1\),

\[
 \lambda |G_v|^*\le
 \frac{\mu(\mathbb R^n)}{(1-a)\sqrt{1-2v/a}}.
\]

This applies to the full witness union in every dimension, for arbitrary
finite positive Borel measures and varying witness submeasures.  It does not
bound the unrestricted Euclidean-ball maximal operator.

`mode: "low_variance"` accepts `variance_ratio`, optional `a`, and
`root_bits`.  With no `a`, the checker solves the actual auxiliary-parameter
optimization.  For \(v>0\), the minimizer is the positive root of

\[
 a^2-va-v=0,\qquad a_*=(v+\sqrt{v^2+4v})/2.
\]

It chooses an admissible upward dyadic enclosure of \(a_*\), and uses a
downward enclosure for the denominator square root, so the displayed output
coefficient is rigorously an upper bound.  For \(v=0\), it returns the exact
coefficient \(1\), rather than a limiting positive `a` estimate.

## Near pairs (R235 strengthened by R236)

For a normalized witness distribution \(P\), write
\(A(d)=\Pr(|Y-Z|\le d)\) and
\(q(s)=\sup_zP(\overline B(z,s))\).  If \(A(\gamma)\ge\alpha\),
\(0<\gamma<1\), choose
\(\gamma^2/2<s^2<1/2\).  R236's weighted barycentres use

\[
t_j=\frac2{j+1},\qquad
c_j=(1-t_j)c_{j-1}+t_jX_j,
\]

with weights \(2i/[j(j+1)]\).  They give

\[
s^2\left(2-\frac4{m+1}\right)\ge\gamma^2
\quad\Longrightarrow\quad q(s)\ge\frac{A(\gamma)^m}{m}.
\]

The checker takes half of that guaranteed supremal mass,
\(\beta=\alpha^m/(2m)\), to keep the strict witness threshold.  It then
calls the R234 calculation at variance ratio \(s^2\), and returns the full
witness-union coefficient \(C_v/\beta\).  Its default is
\(s^2=(1+\gamma^2)/4\).  When its finite exact scan is inexpensive, the JSON
output also reports the original R235 equal-weight sample threshold.  That
number is a comparison diagnostic, not an additional assumption; an
unavailable comparison never affects the certified weighted bound.

This route is sufficient and dimension-free.  It becomes expensive as
\(\gamma\uparrow1\), and does not claim a sharp endpoint estimate.

## Critical obstruction (R236)

At the boundary \(\gamma=1\), no uniform positive captured-mass fraction
follows from a fixed near-pair probability.  `mode: "critical_cube"` accepts
either `L` (giving the exact critical radius \(s^2=1/2\)) or an
`epsilon` in \((0,1/8]\) (and uses \(L=\lfloor1/(4\epsilon)\rfloor\)).
It certifies the hypercube source in dimension \(L^2\):

\[
 A(1)\ge3/32,\qquad
 q(s)\le\exp\!\left[-\frac{L^2}{2}
       \left(1-\frac{s^2}{R^2}\right)\right].
\]

The same exponential upper bound holds for the mass of **any** reweighted
submeasure whose normalized variance is at most \(s^2\).  The checker emits
the exponent exactly and a separate elementary rational exponential upper
enclosure.  This is a counterexample certificate, not a construction of a
general weak-type bound.

## Provenance and replay

Source project: `Math-Research-euclidean-20261011`,
commit `ecdff00796f316c89ff007188edd3084b1dcf1cf`.

| Source | SHA-256 |
| --- | --- |
| `rounds/234/report.md` | `a09eb457536ea78680b35ec0f366d21d20eae2ffb89b16cf5254ce51a4b0ee61` |
| `rounds/234/verify.py` | `7ac8a283d20d7cd3e0b3a6244f66f799432c436ff825fc7b30efa2c69ef261d6` |
| `rounds/235/report.md` | `4c21836cc09d3e0a2000eeb1d601d6b509d024cdbb23e92b92c9389371413918` |
| `rounds/235/verify.py` | `029bc79b9c1fdbf945f2263b6b3a10aea58cd401297974e142ce97073d9f0097` |
| `rounds/236/report.md` | `d651028514ab6a81cd87e5c1588f994f92f375d5629e7bbf58918f839487c0b6` |
| `rounds/236/verify.py` | `c367ae6887900fe6137a780ddb41fe8d8c80593a98f4c7231aec0a72f854edd1` |

The source verifiers test finite identities supporting their proofs; the new
checker separately verifies its own exact parameter and directed-root logic.
