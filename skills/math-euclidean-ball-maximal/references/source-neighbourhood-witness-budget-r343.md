# Source-neighbourhood witness budget

Use this route when strict centered-ball witnesses carry fractional marked
sources and some witnesses use common portions of the same measure. For a
known global allocation, see the [fixed-source budget](fixed-source-budget.md).

For each witness ball \(D=B(x_D,r_D)\), let
\(\sigma_D=f_D P\), where \(0\le f_D\le1\), is supported in the open ball,
and \(m_D=\|\sigma_D\|>\lambda V(r_D)\). For a general family, fix
\(t_0>0\) and let \(\Gamma(B)\) contain the demands with
\(r_D\le(1+t_0)r_B\) that are not mutually singular with \(\sigma_B\).
For a finite list sorted directly by decreasing radius, the narrower rule
\(r_D\le r_B\) is sufficient. Supply a compact core \(K_B\), a width bound
\(w(K_B)\le\delta r_B\), and an envelope \(g_B\) satisfying
\[
 f_D\le g_B\quad P\text{-a.e. on }K_B^c\quad(D\in\Gamma(B)),
 \qquad \int_{K_B^c}g_B\,dP\le h m_B,
\]
with \(0\le h<1\). R343 then inherits the R342 full-family estimate
\[
 \frac{\lambda |U|^*}{P(\mathbb R^n)}
 \le \frac{1}{(1-p)(1-\sqrt{h/p})^2}
      +\frac{(\delta+\sqrt3/2)^n}{p-h},\qquad h<p<1.
\]
For \(h=0\), the bound is \(1+(\delta+\sqrt3/2)^n\). These are analytic
consequences for a whole witness family satisfying the hypotheses. The bound
uses the outer measure \(|U|^*\) of the centre set.

## Finite atomic ledger

For finite atoms \((a_i,w_i)\), the least off-core envelope mass is exactly
\[
 \sum_{a_i\notin K_B} w_i\max_{D\in\Gamma(B)}f_D(a_i).
\]
The checker verifies this coordinatewise envelope, strict open-ball support,
strict marked success \(m_D>\tau r_D^n\), radius-ordered source-neighbour
relations, and the first representative-to-child domination. Core membership
and its width bound are supplied inputs. For a nontrivial outer-volume
estimate, verify the hypotheses across the entire family of observation centres.

Every number that enters a rational calculation must be a JSON string or an
integer. Floating-point literals are rejected. Distinct atom ids must have
distinct coordinate vectors, so a shared physical source cannot be hidden by
duplicate labels. A zero marked demand is reported as a rejected claim with
an empty source neighbourhood.

Run from this skill directory.

```sh
python3 -B scripts/check_ball_source_neighbourhood_budget.py \
  --input examples/ball-source-neighbourhood-r343-positive.json
python3 -B scripts/check_ball_source_neighbourhood_budget.py \
  --input examples/ball-source-neighbourhood-r343-envelope-rejected.json
```

The second input has the same valid strict witnesses but falsely budgets the
minimal outer envelope with \(h=1/4\). It exits with status 1.
The `duplicate-position-invalid` input exits with status 2, while the
`zero-mark-rejected` input exits with status 1 and reports its empty
neighbourhood explicitly.

## Local source record

Distilled from the untracked local research records
`Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/343/report.md`
and `verify.py`, read on 2026-12-02. Their SHA-256 values are respectively
`1b4ec9e1fe461e158b95e6672cb656328ae99b0869eb2d9953f78efe408b7777` and
`02a1d27dc358eaba0bddcb739dd5bd9e01e0012df3afd60825b98a86caeeebdd`.
The source project HEAD was `0a8acf720193ddc10fab26d92ef584f3e852b877`.
The inherited all-centre bound is from R342, whose report and verifier hashes
are `660c9b91044d5e864250c9d1d54df726f11054b4b6a7712b544caf42bfc5402e`
and `61bce9499df3d2fe5c98b83abebb5387300779a10f650ead6390299295ef00f6`.
