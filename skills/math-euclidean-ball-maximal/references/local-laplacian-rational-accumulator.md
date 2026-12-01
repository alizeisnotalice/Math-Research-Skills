# Rational accumulator for a certified local-Laplacian ledger

Use this only after a separate argument has established the hypotheses of the
full-dimensional witness-local estimate in
[local-laplacian-maximal-budget.md](local-laplacian-maximal-budget.md).
It computes the finite rational instance of

\[
 \lambda |\{Mf>\lambda\}|
 \le W+\frac1{2(n+2)}\int\ell(y)^2\,d(\Delta f)^+(y).
\]

The JSON field `threshold_normalization` is \(\lambda\omega_n\).  The
checker accepts a separately certified rational `global_radius_upper` satisfying

\[
 (\lambda\omega_n)L^n\ge W.
\]

For a stated positive-measure partition with exact masses \(q_j\) and
externally proved bounds \(\ell\le\widehat\ell_j\le L\), it returns

\[
 C_{\rm local}=\frac1{2(n+2)}\sum_jq_j\widehat\ell_j^2,
 \qquad
 C_{\rm global}=\frac{(\Delta f)^+(\mathbb R^n)L^2}{2(n+2)},
\]

and uses their smaller value.  A larger certified global upper radius remains
valid and can only weaken the global comparator. The supplied partition must
cover the whole positive Laplacian mass exactly. All rational JSON values must
be strings or integers, so binary floating-point values are refused.

```sh
python3 -B scripts/check_local_laplacian_budget.py \
  --input examples/local-laplacian-budget-positive.json
```

The sample has \(n=2\), \(W=8\), \(\lambda\omega_2=2\), \(L=2\), and
positive masses \(2,3\) with radius bounds \(1,2\).  It gives
\(C_{\rm local}=7/4<C_{\rm global}=5/2\), hence the conditional right-hand
side is \(8+7/4=39/4\).

The `external_facts` values are proof locators.  The checker does not prove
that the input is a nonnegative \(L^1\) density, that \(\Delta f\) is a
finite signed measure, that a listed partition covers \((\Delta f)^+\), or
that the strict witness argument gives the local-radius upper bounds.  It
does not obtain any of those facts from sample centres or a list of radii.
