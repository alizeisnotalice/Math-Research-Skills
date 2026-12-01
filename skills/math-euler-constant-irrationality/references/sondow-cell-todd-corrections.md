# Signed-cell interpolation and Todd corrections

Use `scripts/check_sondow_cell_interpolation.py` for a finite, exact replay of
the R70 signed-cell construction and the R72 Todd correction. It is useful
when an explicit logarithm-free Sondow seed must retain a positive remainder,
or when its rational denominator is to be moved to a prescribed scale. It is
not an irrationality criterion.

Run the checked R70/R72 dyadic instance from this skill directory:

```sh
python3 -B scripts/check_sondow_cell_interpolation.py \
  --input examples/sondow-cell-todd-dyadic-r70-r72.json
```

The negative fixture must reject because its prime-log row does not cancel:

```sh
python3 -B scripts/check_sondow_cell_interpolation.py \
  --input examples/sondow-cell-todd-log-rejected.json
```

## Exact signed cells

The input is an object with `mode: "signed_cells"`, an integer `degree` in
`1..384`, and distinct cells `[{"n": integer, "weight": "canonical signed
integer"}, ...]`. Each cell must be in the strict interior of the selected
adjacent interpolation grid. The checker chooses its start \(b\in\{1,2\}\)
from the parity of the signed weight, requires \(B=\sum_n w_n>0\), and checks
every prime row in

\[
  \sum_n w_n\log n=0.
\]

It computes the exact rational interpolant \(A\) with the Gregory expansion
of \(z/\log(1+z)\). For every cell, with

\[
 i=n-b,\quad j=b+L-n-1,\quad D_b=(b)_{L+1},
\]

the check forms the one-cell factorial bounds

\[
 \ell_n=\frac{i!j!}{6(n+1)D_b},\qquad
 u_n=\frac{(i+1)!(j+1)!}{6nD_b}\left(1+\frac bL\right),
\]

then certifies

\[
 \sum_n|w_n|\ell_n<B\gamma-A<\sum_n|w_n|u_n.
\]

Thus
`raw_remainder` always describes the pre-correction object \(B\gamma-A\),
not an integer-scaled form and not a floating-point estimate.

## Optional R71 denominator-prime gate

Set `denominator_prime` to an integer (p\). This optional diagnostic checks
the R71 strict Newton-pole gate only when (p) is prime, (p\mid L),
(p-1\mid L), and (p\nmid B). It then compares

\[
 \max_{1\le j<L}\left(\left\lfloor\frac j{p-1}\right\rfloor+
 v_p(j(j+1))\right)
 < \frac L{p-1}+v_p(L).
\]

With strict inequality, `predicted_reduced_denominator_v_p` is the right-hand
side and the checker independently calculates the actual valuation of the
already reduced exact rational (A). It reports
`strict_R71_gate_certified` only if they agree. For the public degree-12
fixture at (p=2), both values are 14. The two nonconclusive statuses are
intentional: `not_applicable` for a failed arithmetic hypothesis and
`tied_or_insufficient_gate` when a competing Newton pole ties or exceeds the
top one. Neither status makes a denominator claim.

## Todd denominator correction

Optional integer `todd_q=q` is accepted only when \(q\ge2L+1\). The exact
R72 pole statement checked here is

\[
 \operatorname{den}(A)\mid T_{2L},\qquad
 T_K=\prod_{p\le K+1}p^{\lfloor K/(p-1)\rfloor}.
\]

This is intentionally reported as `raw_denominator_pole`; it does **not** say
that the reduced denominator is small. Put \(x=\{qA\}\), \(a=\lfloor qA\rfloor\),
and \(C=x/q\). The correction is subtracted from the rational approximant:

\[
 A-C=\frac aq,\qquad
 B\gamma-\frac aq=(B\gamma-A)+C,
\]

while the separately labelled integer-scale residual is

\[
 qB\gamma-a=q(B\gamma-A)+x.
\]

The output never conflates these three quantities. It checks
\(x\in T_{q-1}^{-1}\mathbb Z\), so \(C\in(qT_{q-1})^{-1}\mathbb Z\). Set
`construct_todd: true` to replay the decreasing-level CRT representation on
the virtual Todd generators and verify its binomially expanded integer
coefficients. The default reports only exact membership. Construction is
deliberately capped at \(K=q-1\le384\): membership stays exact beyond that
range without forcing a large coefficient expansion. `emit_coefficients`
is opt-in; normally a hash and exact size diagnostics are sufficient.

For a nonzero target the R72 common-kernel argument supplies a strictly
positive half-line correction even if the displayed integer coefficients have
mixed signs. If the target is zero, no correction is needed and the original
strictly positive raw remainder is retained; the JSON reports these cases
separately.

The advertised degree cap applies to the signed-cell calculation. In
particular, a degree-384 seed may still use its cheap Todd-membership check
with \(q\ge769\), without expanding a degree-768 correction.

## Scope and provenance

The source construction was reduced from the authoritative T2 worktree:

- R70 commit `b225572d2b9681adb862a3d37ba7449264d19f55`,
  `computation/formal/sondow_cell_interpolation.py`
  (SHA-256 `c47dedbcb94fe59bd950366b0bd6eda56b7de52d810b104a9ff73a0dceb7df62`)
  and `proofs/sondow-cell-interpolation.md`
  (SHA-256 `52e10ea44cfc035a2156c7dcd6c28a157997e6f47d496df2d70afa4f0206dc9f`).
- R72 commit `d25c1467e7e1fd70a5bc79509f1cfc01c36ffcf2`,
  `computation/formal/sondow_todd_rounding.py`
  (SHA-256 `c74f69010f6e3a90b26b4cbf83f444f819a492063e36e7784eb9a89e5700e55a`)
  and `proofs/sondow-todd-rounding.md`
  (SHA-256 `fd33f39bbeee8b957bb751607f3249713ab2c61c11be847ec6d4358687111b43`).
- R71 commit `9a9858b03cf86155e9a0e930ea8d160b3c663d1c`,
  `computation/formal/sondow_cell_denominators.py`
  (SHA-256 `a4aacaad63f86ac269de0fdcea39ba63053599b557f6d0fc57b66fb6aafaa427`)
  and `proofs/sondow-cell-denominators.md`
  (SHA-256 `f1cd5c3db8336721e6cb6c5e3ace2d50dd77fc74c165b8618213287aad5bc3c9`).

R71 is the denominator-pole audit used through both its strict optional
prime gate and the explicit \(\operatorname{den}(A)\mid T_{2L}\) gate above.
Neither a finite positive
remainder nor a finite Todd correction proves that the fractional terms tend
to zero on an infinite sequence; no irrationality conclusion is licensed.
