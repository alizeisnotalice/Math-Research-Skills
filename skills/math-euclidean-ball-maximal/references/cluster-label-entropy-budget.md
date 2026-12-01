# Cluster-label entropy budget for bounded radii

Use this card for a finite labelled mixture \(P=\sum_i w_iP_i\) when a
source law within each label can be complicated, but its label conditional
entropy after uniform ball noise is controlled. It does not replace direct
atomic entropy calculations when individual atoms matter.

For \(0<r_0\le R\), suppose \(P_i\) is supported in
\(\overline B(c_i,\delta_i)\). Let \(I\) have law \(w_i\),
\(A\sim P_I\), and \(Y=A+RZ\), with \(Z\) uniform in the unit ball. If
\(H(I\mid Y)\le H_0\), R251 gives

\[
 W_{[r_0,R]}(P)
 \le (1+\epsilon)\sum_i w_i(1+\delta_i/r_0)^n
 +2H_0\left(\frac1{\log(1+\epsilon)}+\frac1{\log2}\right).
\]

Run the exact-rational interface checker with either a derived zero-entropy
certificate or an external entropy contract.

```sh
python3 -B scripts/check_ball_cluster_entropy_budget.py --input examples/ball-cluster-entropy-separated.json
python3 -B scripts/check_ball_cluster_entropy_budget.py --input examples/ball-cluster-entropy-external.json
```

The checker replaces logarithms by
\(\log(1+\epsilon)\ge\epsilon-\epsilon^2/2\) and \(\log2>2/3\), so every
returned bound is rational. In `external` mode the supplied entropy cap is in
natural-log units and remains an explicit external contract. In `separated`
mode it proves \(H(I\mid Y)=0\) from

\[
 |c_i-c_j|\ge2R+\delta_i+\delta_j \quad(i\ne j).
\]

Equality is allowed because the enlarged support balls can meet only on a
null boundary. A failed separation check only rejects that zero-entropy
shortcut. It does not refute an independently certified entropy bound.

The support term is a labelwise sum upper bound for the actual Minkowski union
in R251. It can be nonsharp. This card controls the full strict-witness
observation union for the declared radius band and does not yield an
unrestricted Euclidean-ball endpoint bound.

## R252: an RMS budget outside the central critical balls

R252 replaces the support-radius expansion by a supplied second-moment
certificate.  Keep the same finite mixture and arbitrary label centres
\(z_i\), and set

\[
 D^2=\sum_iw_i\int |a-z_i|^2\,dP_i(a),\qquad b=\sqrt nD/r_0.
\]

For \(s=|a-z_i|\) and a removed centre ball of radius \(\rho\ge r_0\),
the exact proof envelope used here is

\[
 J\le 2\sqrt n\,s/r_0+\tfrac23ns^2/r_0^2\quad(s\le\rho/2),
 \qquad
 J\le 8ns^2/r_0^2\quad(s>\rho/2).
\]

Thus, using the larger quadratic coefficient in both cases and
Cauchy--Schwarz on the linear term, the source charge is at most
\(2b+8b^2\).  Consequently the R252 interface certifies

\[
 W_{[r_0,R]}(P)\le1+\epsilon+2b+8b^2
 +2H(I\mid Y)\left(\frac1{\log(1+\epsilon)}+\frac1{\log2}\right).
\]

Add exactly one of `rms_upper` (a bound for \(D\)),
`rms_squared_upper` (a bound for \(D^2\)), or `b_upper` to a usual
certificate. All must be nonnegative rational strings. For the first two,
the checker creates a rational upper bound for \(b\) by integer square-root
rounding; it never uses floating point. The RMS/b statement is an explicit
external certificate. In its `external` entropy mode, each component may omit
`support_radius` entirely (allowing unbounded component laws), but must retain
its positive weight and centre and must supply the explicit natural-log
entropy cap. `separated` still requires listed support balls, because only
those prove its zero entropy claim.

```sh
python3 -B scripts/check_ball_cluster_entropy_budget.py --input examples/ball-cluster-rms-b-upper.json
python3 -B scripts/check_ball_cluster_entropy_budget.py --input examples/ball-cluster-rms-squared.json
```

The first fixture deliberately uses the endpoint \(\epsilon=1\), an
external cap \(H\le1/7\), and \(b\le1/2\), has no support-radius declaration,
and yields the rational envelope \(W\le6\). The second uses
\(n=4,r_0=2,D^2\le1/16\), so \(b\le1/4\) and returns \(W\le5/2\) with
separated entropy zero.

### Scope caveat from R253

The R252 conclusion is conditional on a useful cluster/RMS and entropy
budget. It is not a scheme for deriving a dimension-free general endpoint by
choosing a new finite decomposition for each input. For the uniform law on a
wide cube with \(r_0=R/2\), R253 proves
\(\inf\{b^2+H(I\mid Y)\}=\Theta(n)\) over all such finite decompositions,
while the actual band weak-type ratio tends to \(1\). This is a limitation of
the all-input cluster-budget strategy, not a counterexample to the conditional
R252 bound.

## Provenance and replay

Source project `Math-Research-euclidean-20261011`, commit
`f0df946ca424da90c7379c01d1f723a6a1842a56`.

| Source | SHA-256 |
| --- | --- |
| `euclidean-ball-maximal/rounds/251/report.md` | `21ebf5b877787dda25cd55cfcb67b0df9c8cd861a9cc339e4f12d129902a9c84` |
| `euclidean-ball-maximal/rounds/251/verify.py` | `97ab8ba7590debe5861a033d8c566e016858184c04c9b35c93364ddf0e55c28d` |
| `euclidean-ball-maximal/rounds/252/report.md` | `4734dd36e033e508ee86443aa90e26f6eb76afcc8ccc11f03702c5335e66791d` |
| `euclidean-ball-maximal/rounds/252/verify.py` | `054d59717828e92f43c1f3a75caf38161b0a485668b2a1a46cbcd3e156f73bb3` |
| `euclidean-ball-maximal/rounds/253/report.md` | `8d67c2718fe3b3933aca3c11e8c7e5a42a1e8c20d7b43d337409cb3ffc871738` |
| `euclidean-ball-maximal/rounds/253/verify.py` | `abb45b0b274c26c8fc3a73f1bba71ad538f621c3f37b4e95f88a7954cdd94219` |

The source verifier integrates label entropy on explicit finite mixtures and
enumerates one-dimensional strict level sets. The new checker independently
validates the finite support or externally certified RMS interface and its
rational envelope. R252--R253 were read from source commit
`7cd094c890a8478126157e45c1828ced29be5ab2`.
