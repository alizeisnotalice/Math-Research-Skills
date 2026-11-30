# Affine-Bernstein finite energy gate

OpenAI, *The affine Bernstein theorem in dimensions three through nine*,
24 September 2026, local SHA-256
`f028b02be7ed31404334d03f5874bd368ad32b2a5b4d5820fc075bac0872efb3`,
23 physical pages. This component checks physical p. 14, Equation (4.16)
and the fixed choice \(\lambda=15/16\).

For each paired component of \(p,d\), the source uses the symmetric matrix

\[
 \begin{pmatrix}n+1-2\lambda&(n+2)/4\\(n+2)/4&\lambda\end{pmatrix}.
\]

For \(3\leq n\leq9\), \(2\leq k\leq n\), and \(\lambda=15/16\), its
determinant is positive. The source records the uniform lower estimate
\(\det\geq7/128\). The checker computes the exact determinant for the given
dimension and uses \(\det/\operatorname{tr}\) as a certified lower bound for
the least eigenvalue. It combines this with \(k-2\lambda\) and \(\lambda\)
to obtain a rational lower bound for the displayed finite quadratic form.

Run it after independently establishing the smooth affine-maximal tube,
compact cutoff and integration identities used in the paper:

```sh
python3 -B scripts/check_affine_bernstein_energy_gate.py \
  examples/affine-bernstein-energy-gate-valid.json
```

The gate does not establish affine-area stationarity, the tube geometry,
Equation (4.16), the logarithmic inequality, section balance, or the affine
Bernstein rigidity theorem.

[Pinned source PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/main.pdf)
