# Unbounded-radius transport tail gate (R334)

Use this route when a transport comparison has one fixed lower radius `l`, no
upper radius cutoff, and an individual transport pair has a certified
normalized displacement

```
b = sqrt(n) |a-c| / l.
```

It packages Round 334 of the source project at commit
`f0942af1c1e309a8e82644aac00f80dd4011ef23`,
`euclidean-ball-maximal/rounds/334/report.md` and `verify.py`.  Their
SHA-256 digests are, respectively,
`2e5b278dbfaf6bdb7168a75334664f6e5100f49ef310f9a20764582b8d180d53`
and `d25981a42cd23fcf1c59a710f8505d6fc2da3150598dee79e916aee4528d53d6`.
This route uses the formula in the report's first section.

For a square dilation `q=kappa^2>1`, define

```
A = n(q-1)/(2b),     h = A-b/2.
```

If `b>0` and the exact rational gate

```
n(q-1)-b^2 > 0
```

holds, the R334 pairwise error on all radii `r>=l` satisfies

```
g_n(b,tau) <= exp(-h^2/2) * (1+n/(A*h)),
tau = (n/2) log(q).
```

There is no upper-radius `n log(u/l)` loss in this route.  The checker works
with rational `q,b`, checks the sharp positive gap exactly, and obtains a
rational upper bound on the right side from a positive Taylor lower bound for
`exp(h^2/2)`.  Hence an optional rational `tail_budget` comparison is also
exact.  Its decimal rendering, if any, is only presentation.

Run:

```sh
python3 -B scripts/check_ball_unbounded_transport_tail_r334.py \
  examples/ball-transport-unbounded-tail-r334-source-threshold.json
```

The accepted source-threshold example deliberately has a positive gap but no
claimed small-error budget.  It is a faithful `(n,q,b)=(128,101/100,3/4)`
parameter triple from the exact threshold comparisons in the source `verify.py`.

## Scope and refusal

The result controls one transport-pair contribution only.  To obtain an
integrated error `G`, a separate argument must bound its integral over the
specified coupling.  A single `b` does not certify a displacement distribution
or replace that averaging step.  For `b=0`, the pair error is exactly zero.
The checker refuses the sharp boundary `n(q-1)=b^2` and the negative-gap side:
R334's exponential tail estimate requires `h>0` and gives no positive-gap
certificate there.  It does not conclude a dimension-free weak `(1,1)` bound,
and it does not control radii below `l`.
