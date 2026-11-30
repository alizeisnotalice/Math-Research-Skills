# Supercritical Galton--Watson Lotka--Nagaev gate

Paul Doukhan, Xiequan Fan and Zhi-Qiang Gao, *Cramér moderate deviations for
a supercritical Galton--Watson process*, **Statistics & Probability Letters**
192 (2023), Article 109711,
[doi:10.1016/j.spl.2022.109711](https://doi.org/10.1016/j.spl.2022.109711).
The checked local text is arXiv:2109.12374v3, dated 17 September 2022,
SHA-256 `5ea2e2a11b113ce398ff74b66ac718e211aa516a6e5f93156732bfbd80662608`,
12 physical pages. Its publication identity and citation were checked against
the publisher record. The local v3 is the actual preprint used for the
component below.

The local PDF defines

\[
 Z_{k+1}=\sum_{i=1}^{Z_k}X_{k,i},\qquad
 R_k=\frac{\sqrt{Z_k}}{v}\left(\frac{Z_{k+1}}{Z_k}-m\right),
\]

with a supercritical offspring law, \(p_0=0\), mean \(m>1\), and
\(v^2=\operatorname{Var}X>0\). Physical pp. 2--3 show that, conditionally
on \(Z_k\), the centered numerator has variance \(Z_kv^2\). Thus
\(R_k\) has conditional mean zero and variance one. Physical p. 3 gives
the weighted estimator and Theorem 2.1. The theorem assumes

\[
 \mathbb E|X-m|^\ell\le \frac12\ell!(\ell-1)^{-\ell/2}
 c^{\ell-2}\operatorname{Var}(X),\qquad \ell\ge2.
\]

For finite support, let \(B=\max|x-m|\). Then
\(\mathbb E|X-m|^\ell\le B^{\ell-2}\operatorname{Var}(X)\).
The factorial factor on the right is at least one. It follows directly for
\(\ell=2,\ldots,7\), and for \(\ell\ge8\) from
\(\ell!\ge(\ell/e)^\ell\), since
\(\frac12(\ell/(e\sqrt{\ell-1}))^\ell>1\) at \(\ell=8\) and its base
increases thereafter. Therefore \(c=B\) verifies the theorem's moment
assumption.

Run the finite gate with:

```sh
python3 -B scripts/check_lotka_nagaev_model.py examples/lotka-nagaev-finite-support-positive.json
```

The checker enumerates the conditional law of a supplied finite population,
then checks the mean and variance identities exactly with rational arithmetic.
It does not evaluate Gaussian tails or turn the asymptotic \(n\to\infty\)
claims in Theorems 2.1--2.4 into a finite-sample bound. The source's
\(x=o(\sqrt n)\), \(x=o(n^{1/6})\), and other stated windows remain required
at every use.
