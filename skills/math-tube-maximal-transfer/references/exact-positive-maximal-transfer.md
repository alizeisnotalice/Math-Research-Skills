# Finite positive maximal operators and level-set transfers

## Positive averaging on a specified discretization

For positive atom masses \(\mu_i\), nonnegative direction masses \(\sigma_\nu\), and probability rows \(A_{\nu,t,i}\) at each direction, put \(K_\nu f=\max_t \sum_i A_{\nu,t,i}|f_i|\). A direction with no row contributes zero. The certificate computes the atom and direction \(L^3\) norms cubed. Jensen's inequality and the entrywise envelope give
\[
\sum_\nu \sigma_\nu(K_\nu f)^3
\le \sum_i \bigg(\sum_\nu \sigma_\nu\max_t A_{\nu,t,i}\bigg)|f_i|^3
\le B\sum_i\mu_i|f_i|^3,\qquad
B=\max_i \frac{1}{\mu_i}\sum_\nu \sigma_\nu\max_t A_{\nu,t,i}.
\]
It independently recovers the output cube by the layer-cake integral, integrating exactly over the finitely many jumps of the direction level sets. Deriving rows, tube coverage, mesh constants and scale estimates from geometric inputs remains part of the caller's proof. Here the positive averaging step corresponds to the switch to \(|f|\), cell averages and level sets in physical pp. 92–93 of the three-dimensional Kakeya paper, and the positive \(|g|\) step in physical p. 10 of the diagonal extension paper. [Kakeya source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf) · [Diagonal extension source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf)

## Low-level logarithmic integral

Given a supplied distribution estimate \(|A_\mu|\le \mu^{-a}\sum_j c_j(\log(1/\mu))^j\) with \(c_j\ge0\), put \(d=p-a\). For \(d>0\), integrating the bound over \(0<\mu\le1\) gives
\[
p\sum_j c_j\int_0^1\mu^{d-1}(\log(1/\mu))^j\,d\mu
 =p\sum_j \frac{c_j j!}{d^{j+1}}.
\]
For a bound available only up to \(\mu_0\le1\), this controls that smaller interval. Keep the separate high-level estimate and prefactors. Physical p. 20 of the diagonal extension paper uses \(d=\tau/2\) and \(c=(1,3,3,1)\) in (6.11)–(6.12). The script reports both the raw integral and the factor \(p\) for layer cake.

## Strict mixed-norm exponents

Physical p. 100 of the sphere paper starts from the supplied diagonal bounds and the elementary \(L^1\to L^\infty\) bound. For \(b>3\) and \(b>2a'\), finite \(1<a<b\) gives \(r=1+b/a'>3\) and \(\theta=r/b\). Check \(\theta/r=1/b\) and \(1-\theta+\theta/r=1/a\). For \(a\ge b\), including infinity, a diagonal bound at \(b\) and finite measure on the source suffice. Application requires the relevant diagonal estimates and operator normalization. [Sphere source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf)

Run the exact interpreter from the skill directory.

~~~sh
python3 -B scripts/check_finite_maximal_and_tail.py examples/finite-positive-averaging.json
python3 -B scripts/check_finite_maximal_and_tail.py examples/extension-log-tail.json
python3 -B scripts/check_finite_maximal_and_tail.py examples/extension-mixed-exponents.json
~~~
