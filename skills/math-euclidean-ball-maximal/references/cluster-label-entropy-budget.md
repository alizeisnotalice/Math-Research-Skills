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

## Provenance and replay

Source project `Math-Research-euclidean-20261011`, commit
`f0df946ca424da90c7379c01d1f723a6a1842a56`.

| Source | SHA-256 |
| --- | --- |
| `euclidean-ball-maximal/rounds/251/report.md` | `21ebf5b877787dda25cd55cfcb67b0df9c8cd861a9cc339e4f12d129902a9c84` |
| `euclidean-ball-maximal/rounds/251/verify.py` | `97ab8ba7590debe5861a033d8c566e016858184c04c9b35c93364ddf0e55c28d` |

The source verifier integrates label entropy on explicit finite mixtures and
enumerates one-dimensional strict level sets. The new checker independently
validates the finite support and rational-envelope interface.
