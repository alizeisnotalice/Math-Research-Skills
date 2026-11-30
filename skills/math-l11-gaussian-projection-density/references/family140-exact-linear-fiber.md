# Family 140 · exact linear fiber certificate

This card distils a common, deliberately small interface from the following
three local OpenAI-current preprints.  It records the mathematical model and
the pages actually read; it does **not** promote their full lower bounds to a
default theorem.

| Local PDF SHA-256 | Pages read | Checked role |
| --- | --- | --- |
| `4f43e1443f9fd51374f9b748a522508521266692c5965c19cf6b4c33b6d527a5` | PDF pp. 4--5, 81 | The paper states its exact Gaussian-row/noiseless-label setting, separates its localization mechanisms, and says that its equal-label and mixed-projection inputs come from companion articles.  Page 81 gives the row-space coordinate change for a spherical projection density. |
| `623197ae012dfb0c18f729ac81683eeee6e149eb0be9b729030f1e0f1141c9e9` | PDF pp. 9--10, 44--45, 48 | Proposition 2.4 uses exact labels and a projection density.  The terminal comparison conditions on exact rows and labels, then identifies the residual signal as uniform on a sphere in the row-kernel; its information and replacement inequalities require further hypotheses. |
| `a645c0aa5ef455784c6c57c7ee0b4271bb09446bad196c21a454fe61760f5bd8` | PDF pp. 16--19 | Theorem 6.1 takes independent standard Gaussian rows and labels `Xs`; its proof conditions through a row span and follows affine subspheres.  Its cap-moment and radius-weighted induction are not implemented here. |

## Exact finite contract

Let `A` be an `r × d` full-row-rank rational matrix and let the exact label be
`y`.  Put

\[
  P_A=A^\mathsf T(AA^\mathsf T)^{-1}A,
  c=A^\mathsf T(AA^\mathsf T)^{-1}y,
  K_A=I_d-P_A.
\]

The checker verifies, using rational arithmetic, `Ac=y`, `P_A²=P_A`, and
`AK_A=0`.

* If `X ∼ N(0,I_d)`, its regular conditional law given `AX=y` is the singular
  Gaussian with mean `c` and covariance `K_A`.
* If `S` is uniform on the sphere `||S||²=R²`, `r<d`, and
  `R²-||c||²>0`, then its conditional fiber `AS=y` is the uniform affine subsphere
  `c + sqrt(R²-||c||²) S(ker A)`.  Its sphere dimension is `d-r-1`.
* For a uniform unit-sphere signal, the unconditional row-space energy is
  `E ||P_A S||²=r/d`; this is reported as an exact rational identity, not as a
  sampled estimate.

An optional second full-row-rank matrix `B` is accepted.  Equality `P_A=P_B`
and compatibility `Bc=z` certify that the supplied exact labels describe the
same affine fiber (and hence the same linear observation sigma-field under the
two models).

## Scope

Run:

```sh
python3 scripts/check_exact_linear_fiber.py examples/family140-exact-fiber.json
```

The input must have full row rank.  The tool rejects rank-deficient inputs
instead of silently choosing a pseudoinverse.  Its finite identities are a
useful gate before applying a theorem with exact Gaussian rows, but they do
not establish mixed projection moments, entropy comparisons, adaptive-row
replacement, measurable versions at fixed null labels, or a streaming lower
bound.
