# Small-cluster tree budgets

Use this card only for a rooted decomposition already supplied by the input.
It is not a decomposition theorem for arbitrary positive measures.

At an internal node \(v\), let \(P_v\) be a finite positive Borel measure of
mass \(m_v\). Its at least two positive-mass children \(P_u\) add to \(P_v\),
are supported in \(\overline B(a_u,\delta d_v)\), and have distinct centres at
distance at least \(d_v\). Set \(V(r)=\omega_n r^n\) and
\(t(m)=(m/(\alpha\omega_n))^{1/n}\). In R285--R286, centres at each node are
a subset of a Cartesian product of coordinatewise \(d_v\)-separated sets in
a node-specific orthogonal coordinate system. Every node satisfies

\[
d_v\sqrt n\ge B\max_u t(m_u),
\]

with R284's absolute \(B\). Finite trees have atomic leaves. The source then
extends to finite-branching infinite trees by truncation and weak convergence.
That extension can have a non-atomic limit. It does not say every infinite
branch ends at an atom.

R284 controls witnesses of radius \(r\ge d_v/4\) by \(C m_v\). Its proof
allows arbitrary finite positive Borel measures inside child balls. Atomicity
is only the finite-tree leaf hypothesis.

## R285: first mass stop

Stop a root-to-leaf path at the first internal node satisfying

\[
 m_v>\alpha V(d_v/4).
\]

The first stops \(F\) and remaining terminal leaves \(E\) are an antichain,
and their masses total \(W=m_{\rm root}\). At a non-stop node, a strict
successful ball has radius below \(d_v/4\), touches exactly one child support,
and is passed to that child without changing the ball or threshold. The R285
two-generation argument gives

\[
 \alpha|\{M P_{\rm root}>\alpha\}|
 \le (2C+1)W+\alpha\sum_{v\in F}K_vV(2\delta d_v),
\]

where \(K_v\) is the child count. Therefore \(K_v\le(8\delta)^{-n}\) at
each first stop is sufficient for a \((2C+2)W\) budget. More generally, only
the displayed residual sum needs an independent bound. There is no uniform
R285 conclusion when that sum is uncontrolled.

## R286: stop at a first heavy child

At node \(v\), call a child \(u\) heavy when

\[
 m_u\ge\alpha V(2\delta d_v).
\]

For sufficiently small absolute \(\delta\), separated-centre packing bounds
the light mass captured by every ball of radius \(r\ge d_v/4\) by
\(\alpha V(r)/2\). A strict successful parent ball is consequently strict
successful for the heavy submeasure at threshold \(\alpha/2\). Invoke R284
once for that submeasure. The threshold change enlarges a critical radius by
at most \(2^{1/n}\), so R286 uses \(B_*=2B\) and \(\delta\le1/64\).

For radii below \(d_v/4\), pass the unchanged witness only through light
children. Stop at a first heavy child. The first heavy children and all-light
terminal leaves are an antichain of mass \(W\), which yields

\[
 \alpha|\{M P_{\rm root}>\alpha\}|\le(1+3C)W.
\]

The \(\alpha/2\) invocation occurs once at a node. It is not iterated down a
light branch. This removes R285's branch-count condition but not the per-node
geometry or scale hypotheses.

## R287: local centre packing instead of a product grid

R287 removes the coordinate-product condition. It retains finite positive
measures, finite trees with atomic leaves, and the infinite-tree limiting
statement above. At each node, with
\(t=\max_u(m_u/(\alpha\omega_n))^{1/n}\),

\[
 d\ge2t e^{-n},\qquad
 \sup_{a\in S}\#\{c\in S:|c-a|\le512t\}\le e^{\eta n},
\]

for a sufficiently small absolute \(\eta\) and sufficiently large \(n\). The
R284 posterior estimate is summed by Euclidean annuli. The local count controls
the row sum and the Gaussian tail is exponentially small. A finite centre list
with a small observed count does not establish the required asymptotic
\(\eta\), the large-dimension threshold, or the analytic R284 estimate.

## Exact finite bookkeeping

Run the checker on a literal finite rational tree. Its leaves are modeled as
atoms by requiring a centre and `support_radius: "0"`. It uses only `Fraction`
arithmetic to verify mass addition, declared support-ball containment, sibling
separation, the R285 first-stop frontier, the R286 first-heavy antichain, and
optional R287-style counts at declared child centres.

```sh
python3 -B scripts/check_ball_small_cluster_tree_budget.py --input examples/ball-small-cluster-tree-positive.json
python3 -B scripts/check_ball_small_cluster_tree_budget.py --self-test
```

Its optional `t_upper` and `local_count_cap` validate a finite count at radius
\(512t_{\rm upper}\). The program does not certify the R284 single-layer
estimate, a maximal-function level-set measure, the R287 exponential count
condition, or a dimension-uniform numerical constant.

## Replay and provenance

All four original finite verifiers were replayed with `python3 -B` from source
revision `2efc92f5cee40e1bd4cf0f01ecb55a746ad7b8c4`:

| Source | Replay output | SHA-256 |
| --- | --- | --- |
| `rounds/284/report.md`, `rounds/284/verify.py` | `cluster posterior checks: 72` | `4825b81987c97072c991709e3393c7d104b078a3317a3131f7595ea81d3a3663`, `c8202d2c6505cdac56d776d06a7faa37194bee9967e84a14a892a33218573544` |
| `rounds/285/report.md`, `rounds/285/verify.py` | `unchanged-ball transfers and two-generation covers: [124, 8]` | `d45f1711304bf7d76a6aa262149d51a22216874882de06f71a85adec0611e115`, `b9d7648929a9cee1cff30c14e9bedd59b21c87549acb823a0a7c92ecc4fddff5` |
| `rounds/286/report.md`, `rounds/286/verify.py` | `930 175 30 207359083/207360000 917/207360000` | `ff7afa4ee027a38cd2fefe94ad661f331cb5b4a16e06b2bb561af9e60b67b814`, `c92eb910554625fcc50afc7e021011b71af37fb2e22f3f500cdb5ea99f2d5e94` |
| `rounds/287/report.md`, `rounds/287/verify.py` | `exact neighborhood checks 90 centers 15`; `thinned half-threshold checks 8` | `b202c46f551a58e6114e9a4764ca75c5ee36cf01f6a37d6574b84a7df5276e90`, `f0c1507cff01183446558486822129f078c6be990a9e4116058fd51a5fa25415` |

The source reports are the theorem provenance. Their finite verifiers check
selected proof fragments, not the full asymptotic measure theorem.
