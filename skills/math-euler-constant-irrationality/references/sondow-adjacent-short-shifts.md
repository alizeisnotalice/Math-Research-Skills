# R81 short harmonic shifts and R82 quadratic guidance

This narrowly scoped tool joins two adjacent facts about the existing R77
Todd-scaled, log-free Sondow construction.  It always rebuilds the R77
approximants and strict rational error intervals.  It neither accepts a
floating approximation to a phase nor promotes a finite result to an
irrationality statement.

## Exact adjacent transfer

Let `b_L=floor(3L^2/20)`, let `T_L` be the R77 Todd multiplier, and put
`U_L=T_L A_L`.  R81 writes

\[
U_L=T_LH_{b_L-1}+\sum_{k=b_L}^{b_L+L}C_{L,k}/k
\]

with integer `C_{L,k}` extracted from the same scaled Gregory/Newton data as
R77.  For `r_L=T_{L+1}/T_L`, the common harmonic prefix cancels exactly:

\[
W_L=U_{L+1}-r_LU_L
=\sum_{k=b_L}^{b_{L+1}+L+1}
 \frac{T_{L+1}{\bf1}_{k<b_{L+1}}+C_{L+1,k}-r_LC_{L,k}}{k}.
\]

Thus the `L` to `L+1` update uses only its displayed short consecutive
window.  The checker verifies the equality over `fractions.Fraction`, its
local-LCM accounting, and the strict finite interval

\[
r_L\ell_L-u_{L+1}<W_L<r_Lu_L-\ell_{L+1},
\]

where `0 < ell_j < T_j(gamma-A_j) < u_j` is reconstructed by R77.
The eventual exponential estimate in the research source is not asserted for
an arbitrary finite input by this tool.

For any rational `x`, `x mod 1` here means the unique canonical fraction in
`[0,1)`.  Writing `rho_L=U_L mod 1`, the script checks

\[
rho_{L+1}=(r_Lrho_L+W_L)\bmod1.
\]

An optional asserted prior residue is accepted only if it is already in
`[0,1)` and equals the rebuilt R77 value.  A negative representative is
rejected rather than silently normalized, because that would hide a changed
residue convention.

## R82 design constraint

For the same telescope with a fixed quadratic start
`b_L=floor(cL^2)`, R82 proves, for `0<c<4/25`,

\[
\log[T_L(\gamma-A_L)]= -\kappa(c)L+O_c(\sqrt L\log L),
\quad
\kappa(c)=2+\log c+h(1/2-5\sqrt c/4),
\]

where `h(x)=-x log x-(1-x) log(1-x)`.  The boundary `c=4/25` cannot improve
the optimum, but the same limiting exponent is available there only on a
subsequence for which every cell remains in the two grids.  The checker
independently replays the source's rational-log
bisection and obtains

\[
0.150036748630829<c_*<0.150036748630830,
\]

and an improvement over R77's `c=3/20` strictly between
`0.000000127801982` and `0.000000127801983` in the exponential rate.  This is
guidance for this fixed family only.  It does not certify a residue hit, an
infinite recurrence property, or a different weight design.

## Inputs and regression fixtures

`scripts/check_sondow_adjacent_short_shift.py --input FILE` accepts only:

* `mode: "sondow_adjacent_short_shift"` and
  `method: "r81_short_harmonic_shift_r82_guidance_v1"`;
* `degree` in `40..384`, `start=floor(3*degree^2/20)`, and
  `next_start=floor(3*(degree+1)^2/20)`;
* optional `asserted_prior_circular_residue` and supported `expected` checks.

`examples/sondow-adjacent-short-shift-l96.json` is an exact finite success:
its local block has 127 terms and its strict R77-derived interval contains the
reconstructed increment.  The paired
`sondow-adjacent-short-shift-noncanonical-rejected.json` has the same genuine
R81 instance but supplies `-1/2`; rejection makes the `[0,1)` convention
observable.  `--self-test` additionally checks 3,159 signed rational residue
classes and the R82 gain bracket.  Neither fixture concerns gamma
irrationality.

## Source record

The checked R81 revision was `3cdea9f5f3b532ed81df3624a73b2c083b91ba42` and
the checked R82 revision was `741f186ca9f48c83a5ef26d4283740759d92a148`.
SHA-256 values of the reviewed source artifacts were:

* `rounds/081.md`: `cbc4fb47c8030c0a6599f6d3a278db80aad03ce1d0b7908d6aa02c577f99c664`
* `proofs/sondow-local-increments.md`: `2faacf54ed300ce94329dffabee413435a51ffcca38e3a2c19e634299bf3bbc9`
* `computation/formal/sondow_local_increments.py`: `554f1935b22be520378ac08ba396437a3152cc3f7d3311acd349acc22b4c5518`
* `computation/formal/sondow_local_increments.json`: `371b33bedf6d489a644fc915da2e69390e11393d1b6830e0ff56c2eba883ef17`
* `rounds/082.md`: `d064238cac5525d407c20bd97940b1b6946e597a65e19ee702165e5716207d1e`
* `proofs/sondow-quadratic-optimum.md`: `73c5c666ea39f9122720d2011fc34a5d8be1702010c508e68df08fe1a39d7678`
* `computation/formal/sondow_quadratic_optimum.py`: `09cf1310b92ca276951221cd4a7defc877addf1f5e309748b22a4bd7dfd1dd57`
* `computation/formal/sondow_quadratic_optimum.json`: `5375ab4ccaac3a7af94b22d1725c2d008b02a0040f4b1c9e569d7652bd5e109a`

Both pinned original verifiers were executed with CPython's standard library
and their stdout compared byte-for-byte with the corresponding recorded JSON.
