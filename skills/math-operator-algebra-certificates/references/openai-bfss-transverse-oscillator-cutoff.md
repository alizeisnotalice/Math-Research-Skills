# BFSS transverse oscillator cutoff

Scoped primary source: *Positive eigenvalues of the relative SU(2) BFSS
Hamiltonian* (OpenAI, 5 Oct 2026), SHA-256
`3501f8a562e65fc545fbc82070b0d5260ee0df6893cf232db3777015be1f7164`,
physical pp. 5--7, Lemmas 3.1--3.3.  On a fixed nonzero color direction the
two transverse vectors give a 16-dimensional oscillator

\[
h_r=-\tfrac14\Delta_z+r^2|z|^2,\qquad \operatorname{spec}(h_r)=\{r(n+8):n\ge0\}.
\]

For a supplied Spin(9) highest-weight coordinate `lambda_2`, a supplied
upper bound `fermion_weight_cap = M` for the first Spin(8) fermion weight, and
an integer `cutoff_level = m`, the source combines the branching lower bound
\(\nu_1\ge\lambda_2\) with the level upper bound
\(\nu_1\le n+M\).  The strict condition \(\lambda_2>m+M\) excludes every
level \(0\le n\le m\), hence gives the exact lower energy \(r(m+9)\).

`scripts/check_bfss_transverse_cutoff.py` checks precisely that supplied
finite implication with rational arithmetic; it accepts half-integral weights
and requires a positive supplied `radial_frequency = r`.

```sh
python3 -B scripts/check_bfss_transverse_cutoff.py \
  examples/bfss-transverse-cutoff-positive.json
python3 -B scripts/check_bfss_transverse_cutoff.py \
  examples/bfss-transverse-cutoff-rejected.json
```

The positive fixture certifies \(\lambda_2=13/2>M+m=11/2\), removes levels
0 through 4, and returns \(13(7/3)=91/3\).  The rejection fixture has equality
at the strict cutoff and is rejected.

Related normalization source: *The unique threshold bound state of the SU(N)
BFSS model* (OpenAI, 24 Sep 2026), SHA-256
`7a4b12bd2a7e8902c19fbda1fd0a9e73c063d8a7a0353667bceaf4194bffadef`,
physical pp. 2 and 7--8, equations (1.1)--(1.2) and Proposition 2.1.  It fixes
the same finite Clifford/gauge-invariant supercharge framework, but is not
used by this checker to infer any threshold-state, kernel-dimension, or
continuum conclusion.

This is not a verifier for Spin(9)-to-Spin(8) branching multiplicities, a
certificate that a supplied sector occurs, the fermionic weight cap, the BFSS
form estimate, compact resolvent, or any positive-eigenvalue theorem.  Those
are hypotheses or additional analytic steps in the source.
