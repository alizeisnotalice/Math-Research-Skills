# Jacobi-Lagrangian graph determinant certificate

OpenAI, *The metric Blaschke theorem*, local SHA-256
`c631e2d36940a81e3c5f5476a13bdfbf12d77b9debd6ce2f3852357627256257`,
41 physical pages. This component uses physical pp. 6--7, Proposition 3.1
and Equation (3.6)--(3.8), at the pinned current OpenAI Math source.

For supplied symmetric graph matrices \(A(x),A(y)\), and supplied positive
definite matrices representing \(A'(x),A'(y)\), the source formula is

\[
 f(x,y)^2=\frac{\det(A(y)-A(x))^2}{\det A'(x)\det A'(y)}.
\]

After splitting off the exceptional \(k\) coordinates, each derivative
matrix has block form \(\begin{pmatrix}V&C\\C^T&H\end{pmatrix}\). The
checker certifies \(H>0\), its Schur complement
\(S=V-CH^{-1}C^T>0\), and \(\det A'=\det H\det S\), entirely with rational
arithmetic and Sylvester's criterion.

Run it only after the normal Jacobi Lagrangian spaces, their periodicity and
the graph-chart hypotheses have already been supplied and independently
checked:

```sh
python3 -B scripts/check_jacobi_lagrangian_graph.py \
  examples/jacobi-lagrangian-graph-valid.json
```

The accepted example returns pairing determinant \(7\) and normalized square
\(49/114\). The rejected fixture makes the stronger claim \(1/5\). The
certificate does not construct Jacobi fields, prove the cut-incidence
hypotheses, identify a polar volume density, or establish the metric Blaschke
theorem.

[Pinned source PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf)
