# A counterexample for rearrangement at a fixed spherical shift

When a comparison replaces a source set by its symmetric decreasing
rearrangement, first identify the shift measure. A fixed spherical shell
can reverse the comparison even for a bounded union of two equal balls.

In \(\mathbb R^n\), \(n\ge2\), let
\[
 S=B(0,1)\cup B(4e_1,1),
 \qquad S^*=B(0,2^{1/n}).
\]
The volumes agree. Fix the shift length \(s=4\), and write
\[
 J_s(E)=\int_{\mathbb S^{n-1}}|E\cap(E+s\theta)|\,d\sigma(\theta),
\]
with normalized spherical measure. Since \(4>2\cdot2^{1/n}\),
the translated and untranslated \(S^*\) are disjoint in every direction,
so \(J_4(S^*)=0\).

For each \(\theta\) with \(\theta_1>7/8\), the two unit balls centered at
\(4\theta\) and \(4e_1\) intersect in a set of positive volume. Indeed
\(\lVert4\theta-4e_1\rVert^2=32(1-\theta_1)<4\).
The cap is open and has positive spherical measure, and this intersection
lies in \(S\cap(S+4\theta)\). Hence \(J_4(S)>J_4(S^*)\).

Use the example to test a claim about averaging intersections at a
prescribed shift length. The usual cumulative radial rearrangement
comparison uses a radial nonincreasing weight. If the actual input is
integrated in the shift length with such a weight, apply the corresponding
rearrangement hypothesis to that input. For a maximal-operator witness
argument, also track the fixed threshold and the volume of the full
observation union.
