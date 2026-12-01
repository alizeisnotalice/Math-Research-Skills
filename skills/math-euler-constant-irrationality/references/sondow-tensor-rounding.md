# Positive beta-product rounding for Euler's constant

## Scope

This is a reusable arithmetic component for a separately certified rational
approximant (A) to a target (in the intended application, the target is
Euler's constant).  It has two independent, exact parts.

For (d_m=\operatorname{lcm}(1,\ldots,m)), form the halving list

\[
 k=m,\lfloor m/2\rfloor,\lfloor m/4\rfloor,\ldots\quad(k\ge2),
 \qquad a_k=\lfloor(k-1)/2\rfloor,\quad b_k=k-1-a_k.
\]

The beta integral of (x^{a_k}(1-x)^{b_k}) is

\[
 Q_k^{-1},\qquad Q_k=k\binom{k-1}{a_k}.
\]

Every prime power at most (m) lies in exactly one half-open halving layer,
so Legendre valuations give (d_m\mid\prod_kQ_k).  Consequently

\[
 {1\over d_m}=
 {\prod_kQ_k/d_m}\prod_k\int_0^1x_k^{a_k}(1-x_k)^{b_k}\,dx_k,
\]

with a positive integer prefactor.  The checker recomputes all factors using
integer arithmetic; it does not numerically integrate a polynomial.

For a positive integer (T), a cutoff (H\ge2), and an **externally
certified** strict rational interval

\[
 0<\ell\le \tau-A\le u,
\]

put (p=\max\{r\text{ prime}:r\le H\}), (d_H=\operatorname{lcm}(1,
\ldots,H)), and

\[
 z=\lfloor d_HTA\rfloor,\qquad q={d_HT\over p},\qquad B={z\over p}.
\]

Then (q\) is an integer, (\operatorname{den}B\mid p), and the exact
certificate is

\[
 q\tau-B=q(\tau-A)+{\{d_HTA\}\over p}
 \in\left[q\ell+{\{d_HTA\}\over p},
            qu+{\{d_HTA\}\over p}\right].
\]

The lower endpoint is strictly positive.  The output deliberately separates
`rounded_integer_floor_dH_T_A` (and its residue modulo (p)) from the
positive real error interval.  A nonzero residue is not a proof that the
error is small, and an upper bound below one is only reported when the
provided upstream enclosure establishes it.

## Usage

```sh
python3 scripts/check_sondow_tensor_rounding.py \
  --input examples/sondow-tensor-rounding-positive.json
```

`target_minus_A_lower` and `target_minus_A_upper` are part of the input
certificate, not assumptions verified by the program.  Supply them only from
an independently checked positive-error construction, such as a compatible
R77 certificate.  The program rejects a zero or sign-ambiguous lower bound.

The shipped constructive example demonstrates the residual denominator (7)
at (H=8); its target is deliberately abstract and is not an enclosure of
Euler's constant.  It tests the arithmetic transformation only.  The rejected
example has lower endpoint zero and must exit nonzero.

## Boundary of the result

The beta product realizes the smallest positive (d_m^{-1}\mathbb Z) mass
by a nonnegative integer-polynomial integral.  It makes the R78 downward
prime-power descent exactly equivalent to scalar floor division.  It does not
control the remaining numerator (z\bmod p), nor does it show that the final
positive real error tends to zero.  Thus it does not prove irrationality of
Euler's constant.

There is also a useful limitation on any *single-variable* nonzero positive
correction. If `P` is a nonzero polynomial of degree `d`, nonnegative on
`[0,1]`, and `M = sup P`, the first-derivative Markov bound
`sup |P'| <= 2 d^2 M` gives the unilateral integral estimate

    integral_0^1 P(x) dx >= M / (8 d^2).

Indeed, on the inward interval of length `1/(4 d^2)` from a maximum, the
value is at least `M/2`. The underlying deterministic derivative statement
and its external-norm contract are recorded in the sibling
[polynomial Markov derivative-bound reference](../../math-l03-rational-and-interval-certificates/references/polynomial-markov-derivative-bound.md).
Together with Pritsker's Theorem 3.1, `t_Z > 0.4213 > e^{-1}`, it rules out an
individual universal nonnegative integer-polynomial moment of degree `m-1` at
the `e^{-m+o(m)}` scale of `1/d_m`. This concerns each nonzero correction
separately; it gives neither a lower bound on how often correction digits are
nonzero nor a resolution of the remaining numerator.

Formal source: Igor E. Pritsker, *Small polynomials with integer
coefficients*, J. d'Analyse Math. **96** (2005), 151--190, Theorem 3.1. The
[author-hosted final text](https://math.okstate.edu/people/igor/intcheb.pdf)
and the author's [bibliography](https://math.okstate.edu/people/igor/papers.html)
were verified for this citation.

## Provenance and replay

The construction was distilled from the local R78 commit
`09e6143e36e953b794fe330471c0b24f3e4eff6c` and R79 commit
`1ffa781d171d98fc0444f8579a2603645a2e31da`.

| Source artifact | SHA-256 |
| --- | --- |
| R78 positive-descent proof | `035d9b66b8bf52e32d3ac130c0c9c9bdd0874ef9e84cbc95db19c66a1062623d` |
| R79 tensor-rounding proof | `811e01d4f452b0557fb6128e3fdc0ff44868be2b41726e3e5efe7abf7ac4e462` |
| R78 verifier | `419aaac131495fad826e4b6d7c3c922118427dada7a75f4f8436e9bd1f2cf7bf` |
| R79 verifier | `8d33c41e16acc7d8595290c736f3774c834f35f30d5f799fdfe667fbe141dccf` |

The original R79 verifier replayed with SHA-256 output
`99ae9b5f35bbfb0a071edf51df47c15762333aa420286d60b2d26bb3adec1ceb`;
the original R78 verifier replayed with SHA-256 output
`9c2aa2f43de73143b0491185f53cdd2ce53026743267b074c3cb98c84e062990`.
Those are source-replay records, not a claim that the open irrationality
problem is solved.
