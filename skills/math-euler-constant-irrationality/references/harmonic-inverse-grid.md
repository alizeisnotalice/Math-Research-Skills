# Inverse-moment odd-denominator grid (R58--R60)

Use this route for a finite exact arithmetic certificate when a harmonic
linear form must retain zero endpoint, every prime-log row, and the first
`J` inverse moments while its rational harmonic output is prescribed. It is
a grid-construction tool. It is not a proof that the resulting `B gamma - A`
is small, nonzero, or part of an irrationality sequence.

## R59 column and its scope

For `J >= 1`, `r >= 2J`, and `t >= 2`, start from the four-term vector

\[
 V_t=e_{2t}-e_t-e_{2t+2}+e_{t+1}
\]

and form

\[
 W_{t,r,J}=(-1)^{J-1}\sum_{i=0}^{r}(-1)^i\binom ri
 [(t+i)(t+i+1)]^J V_{t+i}.
\]

It has zero endpoint, zero log coefficient at every prime, and
`sum_n w_n/n^j = 0` for `1 <= j <= J`. Its exact harmonic output is

\[
 A(W_{t,r,J})=
 \frac{2^{r-2J}r!}{\prod_{i=0}^{r}(2t+2i+1)}.
\]

With `nu = r - 2J + v_2(r!)`, the reduced numerator is exactly `2^nu`.
If the final odd factor `m = 2(t+r)+1 = p^e` is a prime power, then

\[
 m A(W_{t,r,J}) \equiv (-1)^r 2^{-2J}\pmod p.
\]

Round 59 uses this unit in a directional descending clearing operation. With
a separately certified sign of an R58 seed error, its selected correction
sign retains that finite sign and the stated displacement estimate. An
arbitrary R60 CRT combination below has no such automatic sign or real-error
control.

## R60 generator and CRT lift

Fix odd `M >= 3R`, where `R=2r+5`, and define

\[
 D=\operatorname{lcm}\{m\le M:m\text{ odd}\}.
\]

The integer span of the permitted `W_{t,r,J}`, with
`2 <= t <= (M-1)/2-r`, has harmonic image exactly

\[
 \frac{2^\nu}{D}\mathbb Z.
\]

Its smallest positive generator is `2^nu/D`. The checker accepts
`grid_index=1` for that generator and records every exact lift step:

1. It descends through odd prime powers `m=p^e>R`, choosing the unique
   digit `0 <= c_m < p` that removes the top `p` residue.
2. For each maximal odd prime power `q <= R`, it selects an odd multiple in
   `[R,3R]`, rescales its column to `1/q`, and uses a CRT digit. An integral
   closure column completes the output.

It rechecks in exact rational arithmetic the output, reduced numerator and
denominator, `v_2`, all inverse moments, every prime-log row, endpoint,
support, and coefficient sizes. Floats are rejected.

## R66 sharp denominator cutoff

For an odd cutoff `M`, the R59 translated column denominators are

\[
d_{t,r}=\frac{\prod_{i=0}^{r}(2t+2i+1)}{\operatorname{odd}(r!)}
\quad\hbox{and}\quad D_r(M)=\operatorname{lcm}_t d_{t,r}.
\]

Let `Q=p^e` be the least odd prime power strictly exceeding `M/3`. The
`sharp_cutoff` mode first requires the proved finite range

\[
M\ge101,\qquad 8Q+16\le3M.
\]

It then enumerates the exact translated-column denominators and certifies
\(D_{Q-1}(M)=D(M)\), \(D_Q(M)=D(M)/p\), and the loss of the prime power
`Q` from every later order. An optional `r` reports the actual denominator
at that order. It does not invoke the R60 CRT construction, whose separate
range is `M >= 3(2r+5)`.

```sh
python3 -B scripts/check_harmonic_inverse_grid.py \\
  --input examples/harmonic-inverse-grid-sharp-m239.json
python3 -B scripts/check_harmonic_inverse_grid.py \\
  --input examples/harmonic-inverse-grid-sharp-outside.json
```

The first command records `M=239`, `Q=81=3^4`, last full order `80`, and
the first missing factor `3`. The second input lies outside the theorem's
finite hypothesis and must be rejected. This certificate describes the
rational harmonic image of the translated corrections. A seed, a real
remainder estimate, and a nonzero integer form require the additional
conditions of their own routes.

```sh
python3 -B scripts/check_harmonic_inverse_grid.py --self-test
python3 -B scripts/check_harmonic_inverse_grid.py \
  --input examples/harmonic-inverse-grid-r60-smallest.json
```

## R58 seed interface

For `h >= 1`, set

\[
 F(X)=\prod_{j=1}^{J}(2^jX-1),\quad C=F(1),\quad
 P_h(X)=F(X)\{C-(hC+F'(1))(X-1)\}.
\]

At indices `2^(h+i)`, its coefficients have odd endpoint `C^2`, cancel the
same log rows and inverse moments, and have a reduced harmonic numerator
divisible by `2^(2h+1)`. The `seed` mode permits an odd seed multiplier and,
when `nu <= 2h+1` and `M >= 3R`, moves the output to a chosen integer
`2^nu k`. It therefore certifies the finite pair `(C^2 b, 2^nu k)` for odd
`b`.

```sh
python3 -B scripts/check_harmonic_inverse_grid.py \
  --input examples/harmonic-inverse-grid-r58-seed.json
```

This interface does not establish the missing infinite-sequence result: an
unbounded odd multiplier and a separately proved corrected real-error bound
tending to zero are still needed. A finite grid replay, large denominator, or
search result is not an irrationality proof.

The implementation is distilled from T2 rounds 058--060 and their exact
standard-library CPython 3.13.18 verifiers:
`geometric_harmonic_valuation.py`, `harmonic_inverse_corrections.py`, and
`harmonic_inverse_grid.py`.

The sharp-cutoff extension is distilled from T2 round 066, fixed at commit
`50a23d3f2797000639877bbd5878820c5f090bd0` in the authoritative
`euler-preparation` clone. Its three source files byte-match the T2 working
copy used for this distillation.
Its source report has SHA-256
`2b600b1f77c1719815d68581ee686f566fd87627e80bf6d2934adb60a7f9304d`.
The proof card has SHA-256
`b728cf81f679bdd6084087386d9821c41888c7309a1837acd99f91977892e367`,
and the independent finite verifier has SHA-256
`99703a7886d4a57773d9f50e285f561ccd50235fae474a263673869197028d41`.
