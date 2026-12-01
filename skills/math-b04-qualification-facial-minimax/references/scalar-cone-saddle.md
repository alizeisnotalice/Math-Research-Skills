# Scalar cone saddle certificate

The checker accepts only the scalar conic problem

\[
 \min f(x)=ax^2+bx+d\quad\text{subject to}\quad x-r\in\mathbb R_-
\]

and the displayed augmented Lagrangian

\[
 L_c(x,\mu)=f(x)+\mu(x-r)+c\max(x-r,0)^2,
 \qquad \mu\in\mathbb R_+,\ c>0.
\]

It requires a supplied boundary candidate \(x_*=r\), \(a>0\), \(\mu_*\ge0\),
and the exact stationarity identity \(b=-2ar-\mu_*\). These inputs give

\[
 f(x)=f(r)+a(x-r)^2-\mu_*(x-r),
 \qquad
 L_c(x,\mu_*)=f(r)+a(x-r)^2+c\max(x-r,0)^2.
\]

The first identity proves feasibility-side optimality. The second proves global
minimization over \(x\). At the boundary, \(L_c(r,\mu)=f(r)\) for every
\(\mu\ge0\), which gives the multiplier-side supremum.

For this kernel, assumptions (A1)--(A3) in Dolgopolik's Proposition 1 are
checked directly. On \(y\le0\), \(\mu y+c\max(y,0)^2\le0\), with equality at
\(\mu=0\). If \(y>0\), the ray \(t\in\mathbb R_+\) gives
\(ty+c y^2\to+\infty\). Proposition 1 then agrees with the direct proof.

This is a finite scalar specialization. It does not certify the paper's general
kernels, assumptions (A4)--(A12), multiplier localization, KKT conditions, or
augmented-dual exactness.

Run the positive example from the skill directory.

```sh
python3 -B scripts/certify_scalar_cone_saddle.py --input examples/scalar-cone-saddle-positive.json
```

The source checked is M. V. Dolgopolik, *Augmented Lagrangian Functions for
Cone Constrained Optimization*, arXiv:1707.05747v6, Proposition 1, physical
page 14. The local archived PDF has SHA-256
`f93c905861aac0cfd4e40ec43362626f1b078ba729a9decd51bf4a660913af94`.
[Primary record](https://arxiv.org/abs/1707.05747)
