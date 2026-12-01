# Finite isolated-leading-gap certificate

The companion checker uses the exact Sondow prime-exponent rows from
`sondow_dense_kernel.py` (Sondow, *Criteria for Irrationality of Euler's
Constant*, *Proc. Amer. Math. Soc.* 131 (2003), 3335–3344, Theorem 1 and the definition of `S_n`). [Published article](https://doi.org/10.1090/S0002-9939-03-07081-3) · [Author's arXiv v2](https://arxiv.org/abs/math/0209070v2)

For fixed `N`, `gap`, and selected tail indices in `[N+gap,2N]`, it forms
`L`, the product of primes in `(2N,2(N+gap)]`, and checks each actual selected
tail row exponent is divisible by `L`.  It then checks the exact two-leading-
row identity

`T(U2 E[p1,N]-U1 E[p2,N]) = 2 lcm(1,...,2N) D`

for the first two primes `p1<p2` in `(N,3N/2]`, with `U`, `T`, and `D`
recomputed by rational arithmetic.  The elementary elimination consequence is

`L/gcd(L,D) divides v`

for every integer vector whose prime rows cancel. If a vector is supplied,
the checker independently verifies all the rows. This condition can reject
a proposed leading coefficient before solving the full system. The scope is
the given finite index window.

The smallest default-tail structural fixture found by exhaustive exact testing
through `N=32` is `N=9, gap=1`: primes `[11,13]`, `L=19`,
`D=2155628160`, and forced divisor `19`.  The structural example checks the necessary divisor.
The rejection fixture supplies `v=1` and gives a nonzero prime-row residual.

```sh
python3 -B scripts/check_sondow_isolated_leading_gap.py examples/sondow-isolated-leading-positive.json --require-structural-certificate
python3 -B scripts/check_sondow_isolated_leading_gap.py examples/sondow-isolated-leading-rejection.json --require-valid-vector
```

The first command exits zero. The second exits one and displays the residual.
If the leading prime pair is unavailable, the divisor field is null.
