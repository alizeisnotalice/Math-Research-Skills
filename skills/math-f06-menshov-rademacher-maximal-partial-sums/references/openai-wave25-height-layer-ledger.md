# OpenAI Fourier height-layer ledger

**Checked source.** *Almost-everywhere Fourier convergence in L log L*,
SHA-256 `9a77d41e5b9b9bebd18d958c58bbbd02facb910ede62e549b8887c877b3d6492`.
The local PDF was rehashed byte-for-byte before this note was made.  This
distillation reads physical pp. 64--68 (the preceding dyadic plateau and
scalar-level accounting), 70--74 (Theorem 10.1, Proposition 10.2, and the
height-layer assembly), and p. 75 (the separate weak-L1 consequence).

## Reusable finite ledger

Page 74 works for **one** of the four signed nonnegative component sequences
on the unit circle.  Its nonzero height layers are

\[
q_j\le |f|1_{\{e^{2j}\le |f|<e^{2j+1}\}},\qquad
m_j=\int q_j,\quad \rho_j=q_j/m_j,
\]

and it selects
\[
d_j=2j+1+\log^-m_j,\qquad \log^-t=\max\{0,\log(1/t)\}.
\]
Thus \(\rho_j\le e^{d_j}\).  The finite script
`scripts/check_llogl_height_layer_ledger.py` evaluates, for supplied positive
finite masses,

\[
\sum (2j+1)m_j,\quad \sum m_j\log^-m_j,\quad \sum m_jd_j.
\]

It also checks the source's two-case entropy envelope:

\[
m_j\log^-m_j\le
\begin{cases}
2j m_j,&m_j\ge e^{-2j},\\
2j e^{-2j},&m_j<e^{-2j}.
\end{cases}
\]

This is an actual height/mass ledger, not a finite collection of unrelated
numbers: every row contains the selected normalized-density cap and its
Theorem 10.1 cost.  Decimal values are explicitly numerical evidence, not
directed-interval certification.

## Non-local dependencies that the ledger keeps explicit

The tool requires an explicit `bounded_density_selection` contract.  It does
not fabricate a good set.  With Theorem 10.1's constants \(C,d_*\), the
contract records only the per-layer conclusions

\[
|G_{\rho_j}^c|\le C(\log d_j)^{-4},\qquad
\int_{G_{\rho_j}}\sup_N|S_Nq_j|\le C m_jd_j.
\]

Passing from any finite ledger to the source's pointwise statement is a
separate global argument.  It needs summability of both displayed families,
Borel--Cantelli, Tonelli, Proposition 10.2 for every bounded layer, and the
fixed-\(N\) termwise Fourier identity.  In particular the script never says
that a finite input proves almost-everywhere convergence, a weak-L1 bound, or
a conclusion for another partial-sum system.

The plateau calculations on pp. 64--68 are upstream of Theorem 10.1: they
construct a modulation-independent majorant and sum scalar levels with
convergent geometric weights.  They are not replaceable by the
Rademacher--Menshov finite orthogonal-prefix bound in this Skill.

## Example

```sh
python3 scripts/check_llogl_height_layer_ledger.py \
  examples/openai-llogl-height-layer-ledger-positive.json
```

The reject case omits the bounded-density selection contract and exits 2;
this is intentional, because the height algebra alone has no good-set or
pointwise-maximal conclusion.
