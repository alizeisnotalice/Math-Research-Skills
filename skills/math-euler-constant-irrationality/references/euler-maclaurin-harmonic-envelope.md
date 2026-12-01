# Exact harmonic-scale Euler--Maclaurin enclosure

This companion tool uses only public NIST DLMF identities and exact rational
arithmetic. It does not rely on any project-specific two-scale construction.

For a positive integer \(n\), [DLMF 5.4.14](https://dlmf.nist.gov/5.4.E14)
gives \(\psi(n+1)=H_n-\gamma\). [DLMF 5.11.2](https://dlmf.nist.gov/5.11.E2)
gives

\[
\psi(z)\sim\log z-\frac1{2z}-\sum_{j\geq1}\frac{B_{2j}}{2jz^{2j}}.
\]

The paragraph immediately following that formula says that, for positive real
\(z\), a finite remainder has the sign of and absolute value no larger than the
first neglected term. Substitution of \(z=n\), followed by the special value,
therefore yields, for every finite \(d\geq0\),

\[
q_d(n)=H_n-\frac1{2n}+\sum_{j=1}^d\frac{B_{2j}}{2j n^{2j}},\qquad
\min(q_d(n),q_{d+1}(n))<\gamma+\log n<\max(q_d(n),q_{d+1}(n)).
\]

The sign is checked by \(q_0(1)=1/2\) and \(q_1(1)=7/12\): the former is
below and the latter above \(\gamma\). Thus even \(d\) makes \(q_d(n)\) the
lower endpoint and odd \(d\) makes it the upper endpoint.

`harmonic_scale_euler_maclaurin.py` exposes
`gamma_plus_log_truncation(n, order)` and `harmonic_log_gamma_enclosure(n,
truncation_order)` for callers. The latter returns exact `Fraction` fields
`lower`, `upper`, `truncation`, `adjacent_truncation`, and `next_increment`.
The script reuses the skill's exact Bernoulli recurrence in
`bernoulli_enveloping_gamma_interval.py`. Run:

```sh
python3 -B scripts/harmonic_scale_euler_maclaurin.py --n 4 --truncation-order 2 --self-test
```

This is a finite analytic enclosure. Its length alone does not establish an
integer linear form suitable for an irrationality proof, and the divergent
asymptotic series is never summed to infinity.
