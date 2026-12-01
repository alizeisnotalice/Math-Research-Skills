# Sharp diameter threshold for a local source budget

Let $P$ be a finite positive Borel measure on $\mathbb R^n$, let
$\lambda>0$, and let $G_\gamma$ consist of those $x$ for which there are
$r>0$ and a Borel set $J\subset B(x,r)$ such that

$$
 \operatorname{diam}(J)\leq \gamma r,
 \qquad P(J)>\lambda\omega_n r^n.
$$

Here $\omega_n$ is the volume of the unit Euclidean ball and the level is
strict.  The following is an all-scale statement: $r$ is not selected from a
grid, $J$ may depend on $x$, and overlapping choices of $J$ are allowed.

## The exact threshold

For every $0<\gamma\leq1$,

$$
 \lambda |G_\gamma|\leq P(\mathbb R^n).
$$

The constant one is sharp: a single atom has normalized weak quotient one.
The assertion is valid for every finite positive Borel measure, not just for
finite atomic inputs.  It is also the optimal constant after restricting to
nonnegative integrable densities (by smoothing the atomic equality/lower
examples, while the Borel theorem already supplies the upper bound).

To prove the upper bound, attach to a witness $J$ of mass $m$ its critical
radius $R=(m/(\lambda\omega_n))^{1/n}>r$ and the convex set

$$
 K_J=\bigcap_{y\in J}\overline B(y,R).
$$

When $\operatorname{diam}(J)\leq r$, this set contains $J$ and contains the
observation point in its interior.  For finitely many witnesses, order by
decreasing $R$ and give each $K_J$ only its new part.  For a fixed source
point $y$, the new parts of all tasks with $y\in J$, scaled by their own
$R$, are disjoint subsets of the unit ball.  Integrating that source budget
against $P$ gives $\lambda|\bigcup K_J|\leq P(\mathbb R^n)$.  Finite
subcovers of compact subsets of the open union and inner regularity extend
the argument to all witnesses.  This proves the claim without a measurable
selection of $J$.

The equivalent small-cluster formulation is exact for a cluster that fits a
closed ball of radius $\eta r$ when $0<\eta\leq1/2$: its intersection with
the query has diameter at most $2\eta r\leq r$.  Equality at $\eta=1/2$ is
therefore allowed; no strict geometric inequality is being silently used.

## Above the threshold: a real finite witness in every dimension

For $\gamma>1$, dilation of a witness ball from $r$ to $\gamma r$ gives

$$
 1 < D_n(\gamma)\leq\gamma^n,
$$

where $D_n(\gamma)$ is the best restricted weak constant.  The upper bound
is an exact certified bound; it does **not** assert that $\gamma^n$ is the
optimal value.

For the strict lower inequality, choose
$0<a<\min(1,\gamma-1)$, put $d=1+a$, and place masses $1-a^n$ at $0$ and
$a^n$ at $de$, for a unit vector $e$.  Normalize
$\lambda\omega_n=1$.  The single-atom critical balls have radii

$$
 R=(1-a^n)^{1/n},\qquad a,
$$

are disjoint, and their normalized total volume is exactly one.  The
two-atom capture region includes the open lens

$$
 B(0,1)\cap B(de,1).
$$

The part with $R<|x|<1$ has positive volume: along the positive axis take
$\max(R,d-1)<|x|<1$ and then a small open neighborhood.  It is disjoint from
both single-atom critical balls and has a strict joint query, since
$d<\gamma r<\gamma$.  Thus the actual quotient exceeds one.  Smoothing the
two atoms with small compactly supported nonnegative densities preserves a
fixed finite family of strict witness balls; Fatou then transfers the lower
bound to the density-only setting.

`scripts/check_ball_diameter_threshold.py` gives a wholly rational subball
certificate for the gain.  It uses the convenient sufficient range
$0<a<\min(1/2,\gamma-1)$, not because the theorem requires $a<1/2$, but so
that the printed containment inequalities need no algebraic-number oracle.
With $t=a^n$, its centre is $(1-t/(2n))e$ and its radius is

$$
 \rho=\min\left\{\frac{t}{8n},\frac{1-a-t/(2n)}2\right\}>0.
$$

Concavity gives $R\leq1-t/n$ (with equality possible only for $n=1$), and the checker prints positive rational margins
showing that $B((1-t/(2n))e,\rho)$ lies in the fresh annular-lens region.
Its normalized volume is exactly $\rho^n$, so it certifies
$D_n(\gamma)\geq1+\rho^n>1$ in every dimension, including both odd and even
dimensions.

## Replay

```sh
python3 -B scripts/check_ball_diameter_threshold.py --input examples/ball-diameter-threshold-sharp.json
python3 -B scripts/check_ball_diameter_threshold.py --input examples/ball-diameter-threshold-strict-gain-odd.json
python3 -B scripts/check_ball_diameter_threshold.py --input examples/ball-diameter-threshold-strict-gain-even.json
python3 -B scripts/check_ball_diameter_threshold.py --input examples/ball-diameter-threshold-invalid.json
```

The last command must fail: at the equality threshold, no parameter $a$ is a
valid strict-gain certificate.  This rejection is deliberate and prevents
the $\gamma>1$ construction from being misreported at $\gamma=1$.

Source provenance: the finite-positive-Borel critical-ball proof and the
two-atom construction are distilled from the local Euclidean-ball project,
rounds 219--220, reports `rounds/219/report.md` and
`rounds/220/report.md`, verified there by `python3 -B verify.py`.
