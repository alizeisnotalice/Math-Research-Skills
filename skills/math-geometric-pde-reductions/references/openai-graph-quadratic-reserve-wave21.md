# Graph quadratic-reserve ledger

Source. OpenAI, *Spectral scalar curvature and uniform Urysohn width*,
SHA-256 `1b55879b1d10b0f5b31aa41b220a84f101f44bd01347626293f3fc70c85d917d`,
physical pp. 10--12, Lemma 3.5 and the proof of Proposition 3.2.

For a regular graph level, choose the graph relation
\(l^2+k_1^2=1\), \(s=k_1/l\), and a diagonal list of the \(n-1\)
principal curvatures.  The source sets \(p=10(u-w)\) and
\(M_1=p/k_1\).  After substituting these relations, the checker evaluates
the exact rational right side of (3.15):
\[
 k_1^2|J|^2+p^2+\frac{k_1^2K^2}{l^2}
+20k_1(s-H+M_1+K)-2\left(lp+\frac{k_1^3K}{l}\right)-k_1^2.
\]
It checks the three square-completion bound (3.16) and the final
\(100n+203\) reserve against the source's elementary envelope for
\((t^+)^2\).  Rational Pythagorean data make every displayed calculation
exact.

```sh
python3 -B scripts/check_graph_quadratic_reserve.py examples/graph-quadratic-reserve-steep.json
python3 -B scripts/check_graph_quadratic_reserve.py examples/graph-quadratic-reserve-shallow.json
python3 -B scripts/check_graph_quadratic_reserve.py examples/graph-quadratic-reserve-rejected.json
```

The first two inputs exercise \(s\geq1\) and \(s<1\).  The third asks for
a bound larger than the evaluated (3.15) expression and is rejected.

This accepts caller-supplied pointwise graph-level data.  It does not solve
the prescribed-mean-curvature equation, produce \(u,w,h\), verify the
scalar comparison before (3.15), establish completeness, construct
stretching, or prove a Urysohn-width conclusion.

## Fixed source

- Physical pp. 10, 11, 12. Lemma 3.5, equations (3.10)--(3.16), and Proposition 3.2. SHA-256 `1b55879b1d10b0f5b31aa41b220a84f101f44bd01347626293f3fc70c85d917d`. [Spectral scalar curvature and uniform Urysohn width](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-uniform-Urysohn-width-October-5-2026/main.pdf)
