# Finite signed beta-model certificate

For a supplied block `j=N,...,J`, with `8 <= N <= J <= 2N`, this helper
checks the signed-model gate associated with Sondow's double integral.  It is
for evaluating a fixed vector, not for searching for or asserting an infinite
family.

Write `d_(2j)=lcm(1,...,2j)`,
`beta_j=[(2j+1) binom(2j,j)]^{-2}`, and

\[
s_k=\sum_{j=N}^k v_jd_{2j}16^{N-j},\qquad H=\max_k|s_k|.
\]

For `m_a(j)=(1/2)_a/(j+3/2)_a`, the program forms

\[
 W_{ab}=\sum_jv_jd_{2j}\frac{\beta_j}{\beta_N}m_a(j)m_b(j),\quad
 F_q=\sum_{a+b\le q}\kappa_{ab}W_{ab}.
\]

Here `kappa_ab` is the moment of
`binom(tau,2a)binom(tau,2b)` for the geometric--exponential Mellin law.  It
is evaluated as a rational polynomial in `1/log(4)`.  The script encloses
`log(4)=4 atanh(1/3)` using a positive rational series and tail.  The
resulting model interval is exact apart from this displayed rational
enclosure.

The finite error is

\[
 \epsilon(N,0)=\frac2{2N+3},\qquad
 \epsilon(N,q)=\frac{15}{19\cdot21}
 \prod_{r=0}^{q}\frac{19+2r}{2N+3+2r}\quad(q\ge1).
\]

Thus only an interval for `F_q/H` strictly above `epsilon`, or strictly below
`-epsilon`, certifies the sign of the corresponding `R`.  Intersection with
the error band is intentionally **inconclusive**, not a negative result.

```sh
python3 -B scripts/sondow_signed_beta_certificate.py examples/signed-beta-positive.json --cross-check --require-strict-sign
python3 -B scripts/sondow_signed_beta_certificate.py examples/signed-beta-below-error.json --cross-check --require-inconclusive
```

The main calculation uses
\(
 {t\choose r}{t\choose s}=\sum_{h=0}^{\min(r,s)}
 \frac{(r+s-h)!}{h!(r-h)!(s-h)!}{t\choose r+s-h},
\)
so it first combines all terms in a binomial basis before taking Mellin
moments.  It therefore supports `q=N` without a separate kernel polynomial
for every moment pair.  `--cross-check` retains a slower direct polynomial
expansion for small public fixtures.  `--arithmetic` calls the existing
`sondow_dense_kernel.py` routines to recompute prime rows and, only if the
logs cancel, report the integral form `B*gamma-A`.

Neither a strict finite sign nor an exact finite logarithm cancellation says
anything about infinitely many blocks or proves irrationality of Euler's
constant.
