# Finite Bernoulli enveloping interval for Euler's constant

Iaroslav V. Blagouchine, *Expansions of generalized Euler's constants into
the series of polynomials in* \(\pi^{-2}\) *and into the formal enveloping
series with rational coefficients only*, Journal of Number Theory 158 (2016),
365--396, [doi:10.1016/j.jnt.2015.06.012](https://doi.org/10.1016/j.jnt.2015.06.012).
The checked local source is arXiv:1501.00740v4, physical PDF pp. 16--17,
equations (46)--(47); its 34-page arXiv file identifies itself as a copy of
the journal version, with only minor post-publication corrections. The
2017 corrigendum points §3.4 to equation (46) and corrects the order of the
interval endpoints in (49). The tool orders the two endpoints by the sign
of the next Bernoulli term in (46)--(47).
[Corrigendum](https://doi.org/10.1016/j.jnt.2016.11.002)

For every finite integer \(N\geq0\), the \(m=0\) specialization says that
there is a \(\theta_N\in(0,1)\) such that

\[
 \gamma=\frac12+\sum_{k=1}^{N}\frac{B_{2k}}{2k}
       +\theta_N\frac{B_{2N+2}}{2(N+1)}.
\]

Thus the two exact rationals obtained by setting \(\theta_N=0\) and
\(\theta_N=1\) are strict endpoints enclosing \(\gamma\).  For example,
at \(N=2\),

\[
 \frac{23}{40}<\gamma<\frac{1459}{2520}.
\]

Run the exact rational replay with:

```sh
python3 -B scripts/bernoulli_enveloping_gamma_interval.py --terms 2 --self-test
```

This is a **finite** enveloping statement.  The displayed rational-term
series is divergent as \(N\to\infty\), as the source explicitly explains;
neither its partial sums nor the fact that their successive endpoints bracket
\(\gamma\) gives a common-denominator integer linear form, nonvanishing on
an infinite index set, or an irrationality proof.
