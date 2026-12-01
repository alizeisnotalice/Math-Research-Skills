# Global separation optimizer for two equal atoms in R^3

This note refines the equal-mass branch of the exact two-atom lens calculation.  Its scope is deliberately narrow: two equal positive atoms in \(\mathbb R^3\), with the one-atom capture radius normalized to \(r=1\).  It is not a result for unequal masses, arbitrary atomic measures, arbitrary dimensions, or the general centred-ball weak-type problem.

Put \(c=2^{1/3}\), \(z=|x_1-x_2|/r\), and let \(L\) denote the three-dimensional lens volume from [the two-atom volume identity](two-atom-strict-superlevel-volume-3d.md).  The excess over the disjoint single-atom contribution is

\[
G(z)=\frac{L(c,c;z)-2L(1,c;z)}{\pi},\qquad
Q(z)=1+\frac{3G(z)}8.
\]

In the only interval where both relevant lens branches can change,
\(c-1<z<c+1\), direct substitution in the exact lens formula gives

\[
G(z)=-\frac43+z-\frac{z^3}{12}+\frac{(c^2-1)^2}{2z},\qquad
G'(z)=1-\frac{z^2}{4}-\frac{(c^2-1)^2}{2z^2}.
\]

The two critical values of \(z^2\) are

\[
2\mp\sqrt{4-2(c^2-1)^2}.
\]

The smaller root gives a local minimum and the larger one gives the sole interior maximum

\[
z_*=\sqrt{2+\sqrt{4-2(c^2-1)^2}}.
\]

For a sharper directed enclosure of the optimal quotient, the critical-point
equation eliminates the \(c\)-dependent term:

\[
(c^2-1)^2=2z_*^2-z_*^4/2,
\qquad Q(z_*)=\frac12+\frac{3z_*}{4}-\frac{z_*^3}{8}.
\]

The last expression is decreasing for \(z_*>\sqrt2\), so the script uses
the reversed endpoints of its certified \(z_*\)-interval.  This avoids
dependency widening in the displayed formula for \(G\).

The remaining branches close the global argument.  On \([0,c-1]\),
\(G=L(c,c)-8/3\) is nonincreasing and hence at most \(G(0)=0\).  On
\([c+1,2c]\), \(G=L(c,c)\) is decreasing, and beyond \(2c\), \(G=0\).
The middle-interval sign pattern and the boundary comparisons therefore make
\(z_*\) the global maximizer over every separation \(z\ge0\).  It is
strictly nontrivial already at the exact interior witness \(z=2\):

\[
G(2)=\frac{(c^2-1)^2}{4}>0.
\]

`scripts/optimize_equal_two_atom_separation_3d.py` uses no floating point arithmetic.  It encloses \(c\), both critical points, every boundary value, the optimizer value, and the normalized quotient with directed dyadic rational intervals.  Its output labels a value as certified only if the rational comparisons themselves prove it.

```sh
python3 -B scripts/optimize_equal_two_atom_separation_3d.py --input examples/equal-two-atom-separation-optimizer-3d.json
python3 -B scripts/optimize_equal_two_atom_separation_3d.py --self-test
```

For the underlying exact strict-superlevel set and an arbitrary rational two-atom R^3 enclosure, use `scripts/enclose_two_atom_superlevel_volume_3d.py`.  The optimizer script is a specialized equal-mass analytic refinement, not a replacement for that general two-atom enclosure.
