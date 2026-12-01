# Single-coordinate spherical cap probability

Let \(U\) be uniform on \(S^{d-1}\), \(d\ge2\), and \(v\) have Euclidean norm
one. Put \(Z=|U\cdot v|^2\). Normalize a vector of independent standard
Gaussians to obtain \(U\). Then \(Z\) is the ratio of a chi-square variable
with one degree of freedom to its sum with an independent chi-square
variable with \(d-1\) degrees of freedom. The beta moments give
\[
  \mathbb E Z^j=\prod_{i=0}^{j-1}\frac{2i+1}{d+2i}.
\]
Apply Markov at the squared threshold \(t\in(0,1)\). For a user-provided
moment budget \(L\), minimize \(\mathbb E Z^j/t^j\) over \(0\le j\le L\).
Successive ratios increase in \(j\), so comparisons stop at the first
ratio at least one. At \(t=0\) the bound is one. At \(t=1\) the cap
consists of two points and has probability zero.

Run the exact rational calculation with
~~~
python3 scripts/spherical_marginal_tail.py examples/spherical-marginal-tail-positive.json
~~~

Use the resulting rational cap probability upper bound with the same
ambient dimension and absolute angular threshold in the
[multiple-cap Chernoff tool](spherical-cap-chernoff.md). Its frame
hypothesis is separate. A coarse marginal bound can cause the Chernoff
comparison to be inconclusive. Increasing the moment budget can only
improve the marginal bound until the minimum is reached.
