# Fixed-support fractional marking LP

Use this finite atomic interface after strict ball geometry has already
provided each row's captured atoms and a permitted compact core.  It fixes a
**closed support pattern** \(T_i\): atom \(i\) may be marked in precisely the
listed rows, and every such row must actually capture it.  For row \(b\),
write \(m_b=\sum_iw_ix_{bi}\) and form
\[
 \Gamma(b)=\{b\}\cup\{d:r_d\le r_b,\ \exists i\ (b,d\in T_i)\}.
\]
The use of \(r_d\le r_b\), including equal radii in both directions, is
essential.  The finite budget is
\[
 m_b\ge s t_b,\qquad
 \sum_{i\notin K_b}w_i\max_{d\in\Gamma(b)}x_{di}\le h m_b,
 \quad 0\le x_{bi}\le1.
\]

For a fixed pattern, finite LP duality gives its exact best scale:
\[
 \min_{u,v\ge0,\ \sum_bt_bu_b=1}\sum_iw_i\max_{A\subseteq T_i}
 \left[\sum_{d\in A}(u_d+hv_d)-
 \sum_{b:i\notin K_b,\ \Gamma(b)\cap A\ne\varnothing}v_b\right].
\]
The checker introduces one epigraph variable per atom and verifies every
subset maximum with `Fraction` arithmetic.  It also verifies an optional
primal mark and accepts an optimality claim only if its scale equals the
exact dual optimum.  Enumeration is intentionally bounded (default at most
12 dual variables, 64 constraints, and 250,000 proposed bases); a size-limit
failure is not an infeasibility certificate.

```sh
python3 -B scripts/check_ball_fixed_support_marking_lp.py \
  --input examples/fixed-support-marking-r344-two-lens-t5-4.json
python3 -B scripts/check_ball_fixed_support_marking_lp.py \
  --input examples/fixed-support-marking-r344-two-lens-t4-3.json
python3 -B scripts/check_ball_fixed_support_marking_lp.py \
  --input examples/fixed-support-marking-r344-capture-permission-invalid.json
```

For the two-lens data the first run gives the fixed-pattern and all-16-mode
cap \(16/15\), with a primal marking attaining it.  At \(t=4/3\), the
corresponding cap is exactly one: this is equality of the closed LP and hence
**not** strict success.  The 16-mode report is a complete cap only for the
four captured row--atom incidences in this input; it does not cover changing
radii, cores, supports, or a general centre family.

## Local source and replay

Distilled from the untracked local source
`Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/344/`.
`report.md` has SHA-256
`5e81bc268a7334cdfb7c23ee6934d6604316e81e56dd721420a1c8d105f308fb` and
`verify_lp.m` has SHA-256
`93c2defe92a0e04301ef43941de1193ca79dc7c6855963e74eb5cd978c24f1b5`.
The source repository HEAD observed during replay was
`8cf93a305d99ec46b7877b6be74cf5b139a40a6e`.
MATLAB replay of the original fixed-seed script reported a maximum primal--dual
gap of `8.88e-16` over 240 random pairs and values `16/15`, `1`, and `20/21`
at \(t=5/4,4/3,7/5\).  That floating replay checks the source implementation;
the installed checker above independently uses exact rational arithmetic on
its bounded input.
