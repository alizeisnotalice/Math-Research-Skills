# Near-peak all-scale budgets

Use `scripts/check_ball_near_peak_budget.py` for the exact scalar ledger from
rounds 261--263. It takes rational input, certifies the displayed parameter
gates, and leaves the source's unspecified absolute constants symbolic.

```bash
python3 -B scripts/check_ball_near_peak_budget.py \
  --input examples/ball-near-peak-r263-parameters.json
python3 -B scripts/check_ball_high_external_pair_budget.py \
  --input examples/ball-high-external-pair-positive.json
```

The second command is an exact directed-root ledger for the geometric factor
in round 267. Its output is a bound for one dyadic witness-mass stratum after
the caller has independently established the near-peak and qualifying-pair
hypotheses. It is not a search procedure for those hypotheses.

## The near-peak object

For a Borel probability `P`, threshold `lambda`, and an open ball `B(x,r)`,
write `m=P(B(x,r))`. The all-scale object is the union of points `x` for
which some positive `r` has

\[
 P(B(x,r))>\lambda V(r),\qquad
 \int g_r(x,a)\,dP(a)<\epsilon m.
\]

There is no finite-support, captured-mass, doubling, or radius-band condition
in the all-scale theorems below. The strict complete heat-maximal near-peak
set is a subset of this witness set.

## Routes and current scope

Rounds 261--263 retain their exact parameter ledger. Round 263 proves the
all-radius sufficient condition

\[
 \epsilon^{1/(2n)}\sqrt{n\log(n+1)}\longrightarrow0.
\]

Round 264 changes the grid payment and obtains the local positive-mass
condition `n^(3/2) epsilon/p -> 0`. Its unrestricted high-dimensional route
still has a superexponential-looking condition
`epsilon^(1/n)*sqrt(n log(n+1))->0`, so it is useful where a capture lower
bound is already present.

Round 265 is the current all-Borel, all-threshold, all-radius route. It uses
the closed-ball distance-rank inequality together with a local external-mass
estimate to prove

\[
 \epsilon e^{4n}\longrightarrow0
 \quad\Longrightarrow\quad
 \sup_{P,\lambda}\lambda|E(\epsilon)|\longrightarrow1.
\]

Thus `epsilon=exp(-(4+beta)n)` works for every fixed positive `beta`. This is
a sufficient asymptotic family. A single finite parameter value does not
certify a limiting claim, and the argument does not establish that 4 is a
critical exponent.

Round 266 identifies the sharp external-mass obstruction for a fixed dilation
`L>1` under the complete heat-maximal near-peak assumption. The extremal
ratio is

\[
 H_n(L,\epsilon)=\inf_{s>0}
 \frac{1+\epsilon-h(s,1)}{h(s,L)},\qquad
 h(s,v)=s^{-n}\exp\!\left[\frac n2(1-v^2/s^2)\right],
\]

and, for fixed `L`, it is asymptotic to
`min(epsilon*exp((L^2-1)n/2), (1+epsilon)L^n)`. In particular, the
threefold-ball mass alone cannot be `o(m)` when `epsilon*exp(4n)` fails to
vanish. This is an obstruction for that intermediate comparison, not a
counterexample to the near-peak union conclusion.

Round 267 isolates qualifying high-external-mass point pairs. For
`0<alpha<4`, set

\[
 \kappa=\sqrt{1+2\alpha}-1,\qquad J=1-\kappa^2/4.
\]

Such a pair has separation above `kappa*r`, and its common observation region
has volume factor at most `J^(n/2)`. With qualifying ordered-pair mass at
least `eta*m^2`, the new checker reports the directed finite-stratum factor.
The entropy and all-stratum estimates require exactly the discrete or
positive-mass hypotheses stated in round 267. Continuous inputs with no
mass lower bound and no entropy control remain outside that corollary.

The unrestricted fixed-`epsilon` endpoint, a fully dimension-uniform
`epsilon`-to-zero theorem, and the general weak `(1,1)` constant are open.

## Earlier routes

Rounds 258--260 concern finite atom counts, positive capture mass, or a
small-mass copying statement. Do not use them to weaken the quantifiers of
rounds 261--265. Conversely, the later all-scale theorems do not provide a
numeric weak-type constant because their local absolute constants are not
spelled out by the source.

## Frozen source record

The following are read-only project sources. Reports provide the Borel and
all-radius proofs. Verifier runs check their displayed finite identities and
parameter calculations, rather than replacing those proofs.

| Round | Commit | Report SHA-256 | Verifier SHA-256 |
| --- | --- | --- | --- |
| 261 | `52da5b5a5453170bdb67d53649ef9958d0118445` | `5dccdb3bbe05e424c9fbd36d8ce576d8ca3189e7cd3a9210847b8f010da88e97` | `b48ca998ef734fa4d26f02eebe63e529d799faed884476dcd20c643f0b9e9778` |
| 262 | `534b1905086c2f498bff1244604ff2146843ca03` | `7d94d5bf53cabebb67f6fd36406ba43ec1f6b15e424e120783bc53d65c6774c2` | `aca6ffe9ebc27638c4120974583ed35ad0b1378e2405ae4d7f26986d22331a9b` |
| 263 | `947c4c48a9373c058e0c7a45c3a359254f8aebac` | `978647ac0078d75701e8e5cf331c06ed162f3b2ff0da4baae7f11bfda0e2cd93` | `aa2fd23b0649ff86801e86a3b2bba6503782b1b31ae9f46b6b31a5cfb8cda149` |
| 264 | `8f2988801152a4c46b0ee57f4e20db45edcc92b4` | `8ff8bb3791018c42b790acccd34ef385c32b11f56a81cf23cf5d2b2c2ce5d51a` | `fc4caee6136ffa6f7b386f2f400d330ebe1dae95d12af4de9412d77ee45ff519` |
| 265 | `7cd094c890a8478126157e45c1828ced29be5ab2` | `98221a6430a26736502574239a86f2a15b762c757e05291a43d55bd5d6285d97` | `5f607f605faabaf8efc0478e4f4e23dee25f5207a3bbfc85d6defcb508a29d8e` |
| 266 | `2f0b80dfe90d9de3b6840010965df41de5b59039` | `20004ff7357e3d442a0587e17dc25e9f4469280456671d669a6ca18829116667` | `08782a362b2617b7a41af2efc2d4657564f4e1fac2242159e6876ddac9c59a7f` |
| 267 | `37a8038dc5c2623210a905557e30f3f9daafa469` | `b7dc94bea89df5be2caf3ed1a425100dce63fae4b7ea37950a9785f9bd4abf46` | `24be9ff839147889f62f322d347b7c91a28979329329a64fab890492ed2a1ff2` |
