# Elsner 的 \(\gamma+\log(a/b)\) 显式有理逼近

Carsten Elsner, *On Rational Approximations to Euler's Constant \(\gamma\)
and to \(\gamma+\log(q)\)*, **International Journal of Mathematics and
Mathematical Sciences** (2009), Article ID 626489, 22 pp., DOI
[10.1155/2009/626489](https://doi.org/10.1155/2009/626489)。本地正式期刊版
`G08-supp.pdf`（物理 PDF pp. 1--22）的 SHA-256 是
`c76817e3c589125a192bf291806fc55631a826eb2a972161defb3db59b12e679`。
此处采用 pp. 6--10 的 Theorem 2.4、Corollary 1.7 与 (3.10)--(3.15)；它们
全部印在该正式版本中，不依赖预印本证明。

令正整数 \(a,b,d,m\) 满足 \(d\ge42\)、\(m\ge2\)、
\(\max(a,b)\le dm\)，并写 \(r=dm\)。以 \(B_{2j}\) 表示 Bernoulli 数，定义

\[
S_n=H_{an-1}-H_{bn-1}+2H_{n-1}-H_{n^2-1}-\frac1{2n^2}
+\sum_{j=1}^{r}\frac{B_{2j}}{2j}
 \left[\frac{a^{-2j}-b^{-2j}+1}{n^{2j}}-\frac1{n^{4j}}\right],
\]
\[
T_{a,b,d,m}=\sum_{k=0}^{r}(-1)^{r+k}
 { (2d-1)m+k-1\choose r}{r\choose k}S_{r+k}.
\]

Every displayed quantity is rational.  The printed proof gives an executable,
though deliberately coarse, error certificate.  Put
\[
 \theta_d=\frac1{d^d(d-1)^{3d}},\qquad
 G_{d,m}=\sum_{k=0}^{r}{(2d-1)m+k-1\choose r}{r\choose k}.
\]
Then
\[
 \left|T_{a,b,d,m}-\gamma-\log\frac ab\right|
 <\frac{\theta_d^{m-2}}{144}
 +\frac{6G_{d,m}}{(2r)!\,6^{2r+1}r^{2r+1}}. \tag{EGL}
\]
Indeed, Corollary 1.7 has \(C_d\le1/(16\pi^2)\), while (3.10), (3.13)--(3.15)
bound each of the two Euler-summation integrals; replacing each denominator
\(\pi\) by the strict lower bound \(3\) yields (EGL).  This is distinct from
Theorem 2.4's asymptotic `c4`, which is not itself executable.

Run the exact `Fraction` replay:

~~~sh
python3 -B scripts/elsner_gamma_log_approximant.py --a 1 --b 1 --d 42 --m 2
python3 -B scripts/elsner_gamma_log_approximant.py --a 2 --b 1 --d 42 --m 2 --emit-fraction
~~~

The first invocation targets \(\gamma\), so its exact rational result can be
independently compared with a Brent--McMillan enclosure.  The second targets
\(\gamma+\log2\).  The certificate is a finite approximation statement only:
it supplies neither an integer linear form in \(1,\gamma\) nor the denominator
and nonvanishing conditions needed for irrationality.
