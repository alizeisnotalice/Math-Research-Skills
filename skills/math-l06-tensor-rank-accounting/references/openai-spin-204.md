# Even-spin fixed-flag composition certificate

OpenAI, *Tensor saturation for even spin groups*, physical pp. 3, 5--6,
SHA-256 `aa18cc9fdf4734cca86ca3a36d6a9be7544e29ca24e2700e0537c938b93d5be3`.

Use the finite checker only when a proposed tensor occurrence has already been
presented as a chain of extremal highest-coordinate maps.  In type `D_n`,
store every weight as `2x` in `Z^n`.  The integrality gate is that all
coordinates have the same parity; dominance is
`x_1 >= ... >= x_(n-1) >= |x_n|`.  For a proposed
`V(h) tensor V(theta) -> V(h')`, Lemma 2.3 supplies the extremal
highest-coordinate intertwiner if `h' = h + w(theta)` is dominant.  The
checker verifies that condition segment by segment, using the standard
type-`D` simple reflections `s_i` for `i<n` and
`s_n(x_(n-1),x_n)=(-x_n,-x_(n-1))`.

The supported restriction of Lemma 2.4 uses torus-fixed flags.  Then their
past and future limits agree, so the required comparison is the finite
Bruhat condition `w_j >= w_(j+1)`.  Supply each comparison as a reduced,
length-increasing simple-reflection chain; the program checks the action and
the positive-root inversion length.  It also reports the central congruence
`h_0 + sum_j theta_j - xi in Q(D_n)`, where `Q(D_n)` consists of integral
vectors with even coordinate sum.

Run:

```bash
python -B scripts/check_even_spin_fixed_flag_chain.py \
  examples/even_spin_fixed_flag_chain_positive.json
```

An accepted output is a certificate for this fixed-flag composition: Lemmas
2.3--2.4 give a nonzero map on the indicated Cartan summand.  It does **not**
construct arbitrary flag coefficients, establish moment feasibility, prove a
general tensor lower bound/rank statement, or independently reprove the
paper's saturation theorem.  In particular, do not use a root-lattice pass
alone as an occurrence certificate, and do not apply this checker to a
proper root subsystem or an orthogonal central factor without a separate
reduction.

## 固定来源

- 物理页 3（`D_n` roots/weight lattice/root lattice and Bruhat convention）与 5--6（Lemmas 2.3--2.4）。[Tensor saturation for even spin groups](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026.pdf)
