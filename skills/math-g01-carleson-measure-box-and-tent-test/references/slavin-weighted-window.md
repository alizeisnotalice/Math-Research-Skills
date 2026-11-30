# Slavin weighted dyadic window (restricted component)

**Source.** Leonid Slavin, *Best constants for a family of Carleson
sequences*, *Advances in Mathematics* **289** (2016), 685--724,
doi:[10.1016/j.aim.2015.11.004](https://doi.org/10.1016/j.aim.2015.11.004).
The local file is the 29-page arXiv:1501.00093v1 manuscript dated 16 July
2014, SHA-256
`1525e1c76bb1a99160227f259bf63781bb0483ee2c30dbc8b7ec163605252407`.
The publisher record identifies the published version as the 2016 article;
this skill does not assert that the local manuscript is page-identical to
publisher typesetting.

## Adopted component

Pages 1--2 define the dyadic `A_2` characteristic, a Carleson sequence, and

\[
c_{\Phi,J}(w)=|J|\Phi(\langle w\rangle_J\langle w^{-1}\rangle_J)
\left(\frac{(\Delta_Jw)^2}{\langle w\rangle_J^2}+
\frac{(\Delta_Jw^{-1})^2}{\langle w^{-1}\rangle_J^2}\right).
\]

For the finite, rational, four-leaf witness only, the bundled script takes
`\Phi=1`, recomputes these quantities at every non-leaf dyadic node, and
reports the exact maximum of `sum_{J subseteq I} c_J / |I|`.  Its positive
case has leaf values `(1,2,1,2)`, `Q=9/8`, and exact Carleson norm `8/9`.
The strict comparison uses the elementary inequality
`log(1+x) > x/(1+x)` for `x>0`, hence `8/9 < 8 log(9/8)` without replacing
the logarithm by a floating-point value.

Page 5, Theorem 2.6, is a contextual source result: for increasing `Phi`,
the stated global implication has its own dyadic `A_2` and divergence
conditions.  The script does **not** use that theorem to infer a general
Carleson bound, nor does it adopt the paper's sharp/Bellman branches.  In
particular the h-concave upper estimate discussed on p.4 remains a
best-known, not claimed-sharp, estimate.

## Reject boundary

Reject a nonpositive leaf value before forming `w^{-1}`; reject a request
whose tree, `Phi`, or normalization is not the finite `Phi=1` witness rather
than silently transferring this calculation to tents, product trees, or
analytic embedding problems.
