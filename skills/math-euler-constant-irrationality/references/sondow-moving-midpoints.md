# Moving-midpoint grids for signed Sondow cells

This is a local, finite-construction note.  It records a useful improvement
to a log-free Sondow interpolation family, but it is **not** an irrationality
proof for Euler's constant.  In particular, all denominator statements below
refer to the actual reduced rational denominator; they must not be replaced
by the Todd multiplier alone.

## Construction

Fix an interpolation degree \(L\geq2\), an integer centre \(C\), and the
integer short-telescope weights \(w_n(C)\).  They have
\[
 \sum_n w_n=1,\qquad \sum_n w_n\log n=0.
\]
For every occupied cell \([n,n+1]\), choose the unique
\[
 a_n\in\{\lfloor(L-1)/2\rfloor,\ \lfloor(L-1)/2\rfloor+1\}
 \quad\hbox{such that}\quad w_n(-1)^{a_n}>0,
\]
and put \(s_n=n-a_n\).  If every \(s_n\geq1\), interpolate
\(H_{j-1}\) at \(j=s_n,\ldots,s_n+L\), integrate that degree-\(L\)
polynomial over the cell, and sum the results with the weights \(w_n\).
Call the rational sum \(A\).

The resolvent identity is cellwise, so the log moment still cancels and the
parity selection makes every cell remainder positive.  Thus
\[
                         0<\gamma-A.
\]
After multiplying by
\[
 T_L=\prod_p p^{\lfloor L/(p-1)\rfloor},
\]
the result is a rational harmonic form
\[
 U=T_LA=T_LH_{b-1}+\sum_{k=b}^{M}\frac{c_k}{k},
 \qquad b=\min_ns_n,\quad M=\max_n(s_n+L)-1,
\]
with integral \(c_k\).  This is the practical output to factor or to test
prime-by-prime; it is not generally an integer.

## What is new relative to the fixed two-grid family

The fixed two-grid quadratic analysis (R82) used one common pair of grid
starts.  Its condition \(0<c<4/25\), for \(C\asymp cL^2\), is the
eventual *containment of every cell in those fixed grids*.  At \(c=4/25\)
the source retains the same limiting calculation only on subsequences on
which containment still holds; for \(c>4/25\), some cells eventually leave
the grids.  The sharp R82 optimum therefore concerns that specified
fixed-grid, nearest-integer placement only, not all log-free weights.

Here the start \(s_n\) moves with the cell, placing every occupied cell at
one of its two central parity-compatible positions.  Hence the fixed-grid
upper restriction \(c<4/25\) disappears.  It does **not** disappear because
positivity was relaxed: positivity is still an exact finite statement, whose
actual conditions are \(w_n(-1)^{a_n}>0\) and \(s_n\geq1\).

For \(C=\lfloor cL^\alpha\rfloor\), fixed \(c>0\), and \(\alpha\geq2\),
the source proves
\[
 \log(\gamma-A)=-(\alpha-1)L\log L-[1+\log(2c)]L+O_{c,\alpha}(\log L),
\]
\[
 \log\bigl(T_L(\gamma-A)\bigr)=-(\alpha-2)L\log L
 -[2+\log(2c)]L+O_{c,\alpha}(\sqrt L\log L).
\]
For the quadratic case the coefficient often called the exponential slack is
\(\eta(c)=2+\log(2c)\).  Its strict positivity is only
\[
 c>\frac1{2e^2}=0.067667641618306351\ldots.
\]
There is no separate \(\eta\)-parameter or stronger \(\eta\)-threshold in
the pinned proof or checker.  For \(\alpha>2\), the negative
\(- (\alpha-2)L\log L\) term gives decay for every fixed \(c>0\).
For example, the source's numerical values are
\(\eta(3/20)=0.79602719567406388\ldots\) and
\(\eta(4)=4.0794415416798362\ldots\); these are floating-point checks of
the exact formulas, not interval certificates.

## Arithmetic obstruction

In this moving family, \(b\sim M\sim C\),
\(M-b=O(\sqrt C+L)\), and \(L\log L=o(C)\).  The harmonic-prefix result
used by the source yields
\[
       \log\operatorname{den}(U)=(1+o(1))C.
\]
Consequently, after clearing the **full reduced denominator**, the positive
error grows as \(\exp((1+o(1))C)\).  The good estimate for
\(T_L(\gamma-A)\) has paid only the universal Gregory/Todd part; it gives no
small integer linear form after the remaining rational denominator is paid.
No complete prime-by-prime factorization, cancellation theorem, or rational
phase control is supplied that reverses this obstruction.  Thus this route
is useful for finding a denominator mechanism, not as a completed
irrationality criterion.

## Reproduce, then adapt

Run the source's standard-library replay from the pinned Euler-gamma project root.

```sh
python3.13 -B computation/formal/sondow_moving_midpoints.py | \
  cmp - computation/formal/sondow_moving_midpoints.json
```

At the pinned revision this command exited successfully under CPython
3.13.18: stdout matched the JSON byte-for-byte.  It uses exact
`fractions.Fraction` arithmetic for the rational construction.  For
degrees at most 11 it also compares direct Lagrange quadrature; for degrees
at most 48 it checks the analytic positive bounds against an independent
gamma interval.  The JSON's \((L,C)=(32,4096)\) case has independent scaled
error floor \([-171,-171]\) and a reduced denominator of 6001 bits.

To adapt the construction, retain the short-telescope weights and exact log
check, replace only the common grid start by the per-cell rule for \(a_n\),
reject an input if any \(s_n<1\), then compute and reduce \(U=T_LA\) before
making any arithmetic claim.  Do not infer an integer linear form from the
small scaled error; separately account for every residual prime factor of
\(\operatorname{den}(U)\).

## Pinned source and verification scope

Local unpublished Euler-gamma project, commit
`e076e767ab88621866008ee6b60e25d02887b6ea`:

- `euler-gamma-irrationality/proofs/sondow-moving-midpoints.md`, blob
  `6673959a6e956a83a07880b0cf1a0edadfdda3de`
- `euler-gamma-irrationality/rounds/085.md`, blob
  `e9d50a60355cd7dbccd487b77b9c8263a5f908c2`
- `euler-gamma-irrationality/computation/formal/sondow_moving_midpoints.py`,
  blob `4baced46a77d9249320e70a4c0b14f2d6e8c305c`
- `euler-gamma-irrationality/computation/formal/sondow_moving_midpoints.json`,
  blob `33c7b7b7b9fc270c31d33575782a754feeecd8ff`

The R82 comparison is pinned by
`proofs/sondow-quadratic-optimum.md` (blob
`4fce6f16c3ee84946056046fd1cb738bde309c4b`) and `rounds/082.md` (blob
`daaa36d8464bd37748c704b60f7236c307975583`) at the same commit.  This note
records the source's local proof and finite replay only; it does not claim an
external publication or a general irrationality result.
