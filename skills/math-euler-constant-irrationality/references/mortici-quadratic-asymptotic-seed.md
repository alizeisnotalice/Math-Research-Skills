# Mortici quadratic logarithmic seed

Use this only when an inexpensive high-order **numerical seed** for
Euler's constant is useful before an independent, certified interval check.
It is deliberately separate from the Vacca, base-​\(B\) Addison, Gregory,
Bernoulli, and Brent--McMillan finite enclosure routes: it contains a
logarithm and the source gives an asymptotic result, not a finite remainder.

For \(n\geq1\), let

\[
 \mu_n=H_n-\log n+
 \log\!\left(
 \frac{n^2+\frac{33}{140}n+\frac{37}{1680}}
      {n^2+\frac{103}{140}n+\frac{61}{336}}
 \right).
\]

The exact input of the sole logarithm is rational.  The source's Theorem 3
proves only

\[
 \lim_{n\to\infty}n^5(\mu_n-\gamma)=\frac{3959}{806400}.
\]

Thus the script reports the exact \(H_n\), the exact logarithm argument, and
a decimal numerical seed.  Its decimal is **not** a certified digit string,
and the stated limit must not be converted into a finite-\(n\) error bound,
a rational approximation to \(\gamma\), or a denominator exclusion.  For
those conclusions, independently run one of the strict finite interval
tools, for example the Brent--McMillan or Bernoulli enclosure.

```sh
python3 -B scripts/mortici_quadratic_gamma_seed.py --n 1000 --precision 80
```

Source: Cristinel Mortici, *Fast convergences towards Euler--Mascheroni
constant*, *Computational and Applied Mathematics* 29(3) (2010), 479--491,
Theorem 3 on journal pp. 483--485, DOI
[10.1590/S1807-03022010000300009](https://doi.org/10.1590/S1807-03022010000300009).
The re-hashed local PDF is `EXT-0503_Fast_convergences_towards_Euler_Mascheroni_constant.pdf`,
SHA-256 `877790629d7d786016face917e2ec69476d032f74eeed6a066256982ec0b3985`.
