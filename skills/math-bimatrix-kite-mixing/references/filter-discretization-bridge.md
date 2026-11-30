# Discrete filter to continuous exponential trajectory: one-step error ledger

## Local reusable statement

Let \(0<z=\alpha h<1\), let \(x,u\in\Delta_d\), and form the Euler point
\(w=(1-z)x+zu\).  Suppose a grid point \(x^+\in\Delta_d\cap D^{-1}\mathbb Z_{\geq0}^d\)
satisfies \(\lVert x^+-w\rVert_1\le d/D\).  If a separately established prior error
bound is \(E\geq\lVert x-x^{\mathrm{ct}}\rVert_1\), where the continuous filter is
advanced for duration \(h\) with the same constant input \(u\), then

\[
 \lVert x^+-x^{\mathrm{ct},+}\rVert_1
 \le (1-z/2)E+z^2+d/D.
\]

The proof is only the source's one-step calculation: write the Euler--continuous
difference as
\[
 e^{-z}(x-x^{\mathrm{ct}})+\bigl(e^{-z}-(1-z)\bigr)(u-x).
\]
For \(0<z<1\), Lemma 2.1(a) gives \(e^{-z}\le1-z/2\) and
\(0\le e^{-z}-(1-z)\le z^2/2\); also \(\lVert u-x\rVert_1\le2\).
Adding the supplied grid-rounding bound proves the display.  This is a composable
finite ledger: it does not establish the prior bound, a multi-step induction, the
Volterra embedding, or the global approximate-Nash theorem.

## Exact checker

Run:

```sh
python3 scripts/filter_discretization_bridge.py examples/filter-discretization-bridge-positive.json
python3 scripts/filter_discretization_bridge.py examples/filter-discretization-bridge-invalid-rounding.json
```

The first command checks all rational simplex, grid, and rounding premises and emits
both the observed-rounding and uniform \(d/D\) one-step bounds.  The second has a
grid point whose \(\ell^1\) distance from the Euler point exceeds \(d/D\), and must
fail.  No floating-point exponential evaluation is used.

## Source, versions, and boundary

This is the finite recurrence used in the proof of the unconditional-halting
embedding, physical pp. 13--14, together with the exponential inequalities in
Lemma 2.1(a), physical pp. 5--6, of Google Cogentic's *An Exact Polynomial-Time
Algorithm for 1/5-Approximate Nash Equilibria in Bimatrix Games*.  The archived
original has SHA-256
`ed65664e8817e323a1613f95f4fc98689719c86fb2708974bb69cc1edc139485` (41 pages).
The public fixed revision at commit `3f540f420bfae7e6ce48365a68d0ae003feb2f87`
has SHA-256
`32196e6a64d13fbd216c7e7353a3b44a46e8389eb3d15bad48ffb3dd926cc337` (41 pages).
The extracted text of physical pp. 13--14 is identical in these two local files.

[Revision PDF](https://github.com/google-research/google-research/blob/3f540f420bfae7e6ce48365a68d0ae003feb2f87/cogentic_research_papers/bimatrix_nash_equilibrium/paper.pdf).
