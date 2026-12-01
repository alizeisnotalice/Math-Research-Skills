# Exact finite discrete Neumann splitting and boundary gluing

## Scope and source locator

This exact rational certificate independently derives a finite splitting and
gluing convention from the boundary-copy idea of Mircea Petrache and
Matias Gomez, *Sharp discrete isoperimetric inequalities in periodic graphs via
discrete PDE and Semidiscrete Optimal Transport*, arXiv:2012.11039v1 (2020),
Section 2.3, Lemma 2.5 and equations (2.9)--(2.12), physical pp. 12--13.
The locally checked v1 PDF has SHA-256
`bc9b15ea5f9c0b0b2b8a8923c7abf0e536d23b6ec717987301f73fc7ee16187b`.

Use this certificate for a supplied finite graph calculation. A transfer to
Theorem 4.4 requires a separate sign check and the geometric hypotheses of
that theorem. With the Laplacian printed there, a full-edge positive
difference \(u(y)-u(x)=g(x,y)/A(x,y)\) gives total Laplacian
\(-\sum_{(x,y)}A(x,y)g(x,y)\) over the interior. This contradicts the printed
positive equality total for nonzero nonnegative boundary data. Keep the
Theorem 4.4 equality characterization open pending a corrected convention.
Section 2.3 motivates splitting boundary copies and finding an attaining edge
at each exterior point. Its proof on PDF p. 13 prints a maximum for the
glued value. The convention below uses the positive outward difference and
an upper bound on every edge, so the direct proof gives a minimum.
The graph lengths in the certificate set their own reciprocal
conductances. An application of the manuscript's \(\Delta_A\), with its
printed sign and squared weights, requires a separate derivation.
[Version 1](https://arxiv.org/abs/2012.11039v1)

## Finite convention

Let `V` be a finite simple undirected graph, let every edge have a positive
rational length `A_xy=A_yx`, and let the nonempty interior be
`Omega ⊂ V`.  Put

\[
 \partial\Omega=\{y\notin\Omega: y\sim x\text{ for some }x\in\Omega\},
 \qquad
 (\Delta_\Omega u)(x)=
 \sum_{\substack{z\in\Omega\\z\sim x}}\frac{u(z)-u(x)}{A_{xz}}.
\]

For exact rational data `f` on `Omega`, `g` on `∂Omega`, and a supplied
interior potential `u`, the checked Neumann splitting identity is

\[
 \Delta_\Omega u(x)=f(x)-\sum_{\substack{y\in\partial\Omega\\y\sim x}}g(y).
 \tag{N}
\]

Consequently, every connected component `C` of the induced interior graph must
satisfy the compatibility condition

\[
 \sum_{x\in C}f(x)=
 \sum_{\substack{x\in C,\ y\in\partial\Omega\\x\sim y}}g(y).
 \tag{B}
\]

The verifier checks (B) separately for every component, then (N) at every
interior vertex.  Thus it rejects a globally balanced datum whose imbalance is
hidden by cancellation between disconnected interior components.

For each outer neighbour it constructs the glued value

\[
 U(y)=\min_{x\in\Omega,\ x\sim y}\bigl(u(x)+A_{xy}g(y)\bigr).
 \tag{G}
\]

It then checks every boundary-edge upper inequality

\[
 \frac{U(y)-u(x)}{A_{xy}}\le g(y),
\]
and checks that every `y` has at least one genuine contact, namely equality in
that inequality. Adding the boundary inequalities to (N) gives
\(\Delta_{\mathrm{full}} U(x)\le f(x)\) under the stated outward convention.
These statements are finite rational equalities and order comparisons.
Edges with both endpoints outside
`Omega` play no role in this certificate.

## Supplied shared-exterior fixture

In [`examples/shared-exterior.json`](../examples/shared-exterior.json), the
interior is `x1,x2`; its internal edge has `A=2`; the two edges to the common
outer neighbour `y` have lengths `A_x1y=1` and `A_x2y=2`.  Take

\[
 g(y)=1,\quad (f(x_1),f(x_2))=(0,2),\quad (u(x_1),u(x_2))=(0,-2).
\]

The internal Laplacian is `(-1,1)`, while `f-g=(−1,1)`, and the compatibility
total is `2=1+1`.  Formula (G) gives

\[
 U(y)=\min\{0+1,\,-2+2\}=0.
\]

There is exactly one contact: `x2--y`; on `x1--y` the normalized outward
difference is `0<1`. Taking the maximum would instead give `U(y)=1`
and violate the upper bound on `x2--y`, where the difference would be `3/2`.
The nearby
[`imbalanced.json`](../examples/imbalanced.json) changes the total source to
one and must be rejected.

## Reproduction

Run from this skill directory:

```sh
python3 -B scripts/check_discrete_neumann_gluing.py examples/shared-exterior.json
python3 -B scripts/check_discrete_neumann_gluing.py --expect-reject examples/imbalanced.json
python3 -B scripts/check_discrete_neumann_gluing.py --expect-reject examples/component-cancellation.json
```

The JSON format deliberately requires all numerical inputs as rational strings
(for example `"-2"`, `"1/3"`).  The program is a verifier for a supplied
`u|Omega`; it does not silently replace the certificate by a numerical solve.
