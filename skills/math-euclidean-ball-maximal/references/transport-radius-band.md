# Transport and a finite radius band

Use this tool only after fixing the ambient dimension, normalization of ball
averages, permitted radii, and the precise transport coupling.  It packages
Rounds 254–255 of the source project at commit
`7cd094c890a8478126157e45c1828ced29be5ab2`:
`rounds/254/report.md`, `rounds/254/verify.py`, `rounds/255/report.md`, and
`rounds/255/verify.py` in
`euclidean-ball-maximal`.
Their SHA-256 digests, in that order, are
`b30eb30ee4932867ce2f09034dc4d771063a55a9117e29fa5c209dba8f92ddcd`,
`fb1eafa6247d6fdeb1564b2344e83827133950ef1fc8e6ad8f02624050e6eb83`,
`0612de207751c364099f98a78ece9a619d1a4856483169abe48743a98b8d2f51`, and
`fc454ed85fc7aea20f1db267ce739887718629159c72cf2c20e012facd985514`.

## Fixed coupling, fixed radius band (R254)

Let `P,Q` be probability measures on `R^n`, and let `pi` couple `a~P` to
`c~Q`.  For `0<l<=u`, write `M_[l,u]` for the centered open-ball maximal
operator restricted to `l<=r<=u`.  For `tau>0`, put
`kappa=exp(tau/n)` and `b=sqrt(n)|a-c|/l`.  Define

```
E = (1+n log(u/l)) integral exp(-([tau/b-b/2]_+)^2/2) d pi,
```

with integrand zero at `b=0`.  Then there is a nonnegative integrable `G`
such that

```
M_[l,u] P <= exp(tau) M_[kappa*l,kappa*u] Q + G,
integral G <= E.
```

Consequently

```
W_[l,u](P) <= (sqrt(exp(tau) W_[kappa*l,kappa*u](Q)) + sqrt(E))^2,
```

and a strong `L^1` bound `S` for the right-side band yields
`exp(tau) S+E`.  The geometric proof compares each source-target pair in the
*same witness ball*: outside the dilated target ball, a spherical direction
must satisfy a cap event.  Its tail is bounded by `exp(-z^2/2)`, and radial
integration costs exactly `1+n log(u/l)`.

This is an arbitrary-coupling theorem, including atomic, continuous, and
mixed inputs.  It is **not** an all-scales statement for a fixed coupling:
the bound is only for the declared radius band.  To apply it computationally,
record a separate certified upper bound for the displayed integral (including
how its exponential/radical arithmetic was enclosed); sampling transport
pairs is not a certificate for that integral.

## Conditional directional second moment (R255)

Suppose `Q` is the law of `a+D`, with source `a~P`, and, for almost every
source and every unit vector `theta`,

```
E[(theta dot D)^2 | a] <= delta^2/n.
```

For one fixed `r>0`, let `b=sqrt(n)*delta/r`, `tau>0`,
`kappa=exp(tau/n)`, and

```
p=(b^2+2*b)/(2*tau).
```

If `p<1`, then, pointwise for every `x`,

```
A_r P(x) <= exp(tau)/(1-p) A_(kappa*r) Q(x).
```

The source-wise qualifier is essential.  It gives the one-sided escape bound
for each source/witness ball before integration; an unconditional covariance
bound, or a covariance bound obtained only after mixing sources, is refused.
For a band `r>=l`, one may use the common worst case
`b=sqrt(n)*delta/l`, but this still requires the **same source conditional
law** and should be stated as a lower-radius result.

`scripts/check_ball_transport_budget.py` verifies finite source laws exactly:
it checks each source distribution and uses exact Schur complements to certify
`delta^2/n I-E[D D^T|a]` positive semidefinite, as well as a rational
`b_upper` and the strict denominator.  It produces rational lower and upper
bounds for `exp(tau/n)` and an upper bound for `exp(tau)` from a geometric
Taylor tail.

For a rational upper dilation `kappa_up`, use the exact rational lower bound
`kappa_low` too.  Since
`A_(kappa r)Q <= (kappa_up/kappa_low)^n A_(kappa_up r)Q`, the checker reports
this extra volume factor and the resulting comparison factor.  Without that
factor, replacing the exact theorem radius `exp(tau/n) r` by an upper endpoint
is invalid: centered ball averages are not radius-monotone.

Run, for example:

```sh
python3 -B scripts/check_ball_transport_budget.py \
  examples/ball-transport-directional-positive.json --self-test
```

The self-test is an explicit floating-point finite grid replay and is labelled
numerical evidence.  The JSON certificate checks only the hypotheses and
rational bounds; it does not prove a general maximal estimate from a grid.

## Separate scaled smoothing family

R255 also proves the distinct reduction
`S_gamma P=sup_(t>0) K_t*G_(gamma*t/n)*P` and, for small fixed `gamma`,
`S_gamma P <= M P <= (1+C sqrt(gamma)) S_gamma P`.  Here the Gaussian law
depends on `t`.  This is a scale-indexed convolution family, not a single
fixed common coupling, and must never be substituted into the R254 band
theorem as though one coupling handled every radius.

## Refuse when

- radii or the radius band have not been specified;
- `b_upper^2 r^2 < n delta^2`, `p>=1`, or exponential bounds are only floating
  point assertions;
- a directional second-moment inequality is verified only after averaging
  different source locations;
- a conclusion for all radii is inferred from a fixed-coupling band result;
- the scaled Gaussian smoothing family is described as a fixed coupling.
