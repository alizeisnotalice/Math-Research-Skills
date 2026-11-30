# Certified inverse integral means at a fixed radius

The two Family 072 manuscripts address different exponents. In *A strict inverse-first-power bound for univalent functions*, physical p. 2, Theorem 1.1 treats \(M_{-1}\). In *Brennan’s conjecture and sharp inverse-square integral means*, physical pp. 2 and 26, Theorem 1.1 and (7.1) give the inverse-square estimate through the separate transfer-operator and saddle argument. The latter paper uses the Koebe map on p. 26 for sharpness and the inverse-map change of variables on p. 2 for area exponents. [Fixed inverse-first-power paper](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf) · [Fixed inverse-square paper](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf)

## Exact certificate for factored derivatives

For \(e=1,2\) and \(0\le r<R\), supply a normalized derivative
\[
D(z)=f'(z)=\prod_j(1-a_j z)^{m_j},
\quad a_j\in\mathbb Q,\quad m_j\in\mathbb Z,\quad |a_j| R<1.
\]
Combine equal slopes before testing the outer radius. The factors admit analytic logarithms on a neighbourhood of the closed disk of radius \(R\). The branch \(h=D^{-e/2}\) has \(h(0)=1\). In the Taylor expansion \(h(z)=\sum_{n\ge0}c_n z^n\), logarithmic differentiation gives
\[
n c_n=\sum_{k=1}^{n}\left(\frac e2\sum_j m_j a_j^k\right)c_{n-k}.
\]
Then \(M_{-e}[f'](r)=\sum_{n\ge0}|c_n|^2 r^{2n}\) by Parseval, with the circle measure normalized to mass one. Write \(L_N\) for the sum through \(N\). On the circle of radius \(R\), for positive \(m_j\) bound \(|1-a_j z|\) below by \(1-|a_j|R\); for negative \(m_j\) use the upper bound \(1+|a_j|R\). This yields a rational product bound \(U\) for \(|h|^2\), and therefore
\[
 L_N\ \le\ M_{-e}[f'](r)\ \le\ L_N+(r/R)^{2(N+1)}U .
\]
The upper bound uses the full Parseval sum at \(R\) to control the omitted terms together.

## Replay

~~~sh
python3 -B scripts/check_inverse_integral_means.py examples/inverse-first-half-plane.json
python3 -B scripts/check_inverse_integral_means.py examples/inverse-square-koebe.json
~~~

The reciprocal square root for \(D=(1-z)^{-2}\) is \(1-z\), with exact mean \(1+r^2\). For \(D=(1+z)/(1-z)^3\) the reciprocal is \((1-z)^3/(1+z)\). Its coefficients begin \(1,-4,7\), followed by \(8(-1)^n\) for \(n\ge3\). Its exact inverse-square mean is \(1+16r^2+49r^4+64r^6/(1-r^2)\). Both formula values lie in the program's rational intervals. Use this certificate for an individual factored derivative at an input radius. Applying results to a class of maps requires the relevant univalence and uniform growth estimates.
