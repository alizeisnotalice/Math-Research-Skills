# Supported affine-branch merge certificate

This certificate checks one algebraic step in a finite atomic uncertainty
quantification calculation.  It is applicable when two positive-mass atoms
have the same active affine objective branch, the same active affine scalar
constraint branch, and belong to a common closed rational polyhedron.  The
input lists all affine branches to check the endpoint maximum and minimum.

For atoms \((q_1,x_1)\), \((q_2,x_2)\), the script forms
\[
 q=q_1+q_2,\qquad x=\frac{q_1x_1+q_2x_2}{q}.
\]
It verifies \(Ax_1\le b\), \(Ax_2\le b\), and \(Ax\le b\), then uses
exact rational arithmetic to compare the full upper envelope at the two
sources and the merged point, the full lower envelope for the constraint,
and every supplied affine equality.  For affine branches, the selected-branch
Jensen inequalities are equalities.  Other envelope branches can only improve
the objective or lower the constraint at the barycenter.

Run it with a positive witness or a boundary rejection.

```sh
python3 -B scripts/certify_ouq_supported_branch_merge.py --input examples/ouq-supported-affine-merge.json
python3 -B scripts/certify_ouq_supported_branch_merge.py --input examples/ouq-discrete-support-rejected.json
```

## Source and support gate

Han, Tao, Topcu, Owhadi, and Murray, *Convex Optimal Uncertainty
Quantification*, SIAM Journal on Optimization 25 (2015), 1368–1387,
DOI [10.1137/13094712X](https://doi.org/10.1137/13094712X), show the branch
merge on pp. 1375–1376.  The archived local artifact is
arXiv:1311.7130v2, 22 physical pages, SHA-256
`408d52b16125bf50fc22ba33550c3004de76988eff4420912a773961fda21d52`.
The publisher-authorized version is a separate 20-page object and has not been
identified with the local bytes.

The bare theorem display does not carry a barycenter-membership hypothesis for
an arbitrary support \(\Theta\).  Its later support extension, pp. 1376–1377,
handles \(\Theta=\bigcup_s C^{(s)}\) for convex cells by treating support as a
piecewise-convex constraint.  If every \(C^{(s)}\) is a polytope
\(A^{(s)}x\le b^{(s)}\), the source gives the perspective condition
\(A^{(s)}\gamma\le p b^{(s)}\).  This checker uses the more elementary
positive-weight, same-cell form of that condition.

The discrete support \(\Theta=\{-1,1\}\) exposes why the gate is needed.
With \(h(x)=x\), \(f(x)=1-x^2\), and the law
\(\tfrac12\delta_{-1}+\tfrac12\delta_1\), the original objective is zero.
The unconstrained barycenter is \(0\), where \(f(0)=1\), but it is outside
the support.  The rejected fixture has exactly these two singleton polyhedra
and verifies that the atoms have no common selected support cell.

This is a local merge certificate.  It does not establish a finite-support
reduction, existence of an optimizer, equality of an infinite and finite
optimum, strong duality, a zero-weight perspective closure, a vector-constraint
extension, or a maximal-operator construction.
