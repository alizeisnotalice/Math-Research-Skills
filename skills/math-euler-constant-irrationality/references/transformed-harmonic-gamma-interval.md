# Transformed harmonic-logarithmic interval for Euler's constant

Khodabakhsh Hessami Pilehrood and Tatiana Hessami Pilehrood,
*Approximations to Euler's constant*, *Mathematical Inequalities &
Applications* 13(4) (2010), 761--773, Corollary 3 on published p. 764.
The archived source is arXiv:0708.2771v1, physical pp. 3--4, SHA-256
`46d219d527ee9f5cc82f332c80dab55d296bf62e3fd9b115f5a4c41e0d8f62d3`.
[Version of record](https://files.ele-math.com/articles/mia-13-55.pdf)

For a positive integer \(n\), write
\[
 S_j=H_j-\log(j+1)
\]
and
\[
 A_n=\frac{((4n)!)^2}{(8n)!}\sum_{k=0}^{8n}(-1)^k
 {8n\choose k}{k+6n\choose4n}^{\!2}S_{k+4n}.
\]
Corollary 3 gives the certified bound
\[
 |\gamma-A_n|<4n\left(\frac{2^4}{3^{12}}\right)^n.
\]

`transformed_harmonic_gamma_interval.py` evaluates the harmonic part with
`fractions.Fraction`.  It encloses each \(\log q\) through a normalized
atanh series.  If \(q=2^e x\) with \(1\leq x<2\), it uses
\[
 \log x=2\sum_{i=0}^{M-1}\frac{z^{2i+1}}{2i+1}+R_M,\qquad
 z=\frac{x-1}{x+1},\qquad
 0\leq R_M\leq\frac{2z^{2M+1}}{(2M+1)(1-z^2)}.
\]
The same formula with \(z=1/3\) encloses \(\log2\).  Combining these
rational endpoints with the displayed published error gives a strict
finite interval for \(\gamma\).

```sh
python3 -B scripts/transformed_harmonic_gamma_interval.py --n 1 --log-terms 64 --candidate 1/2
python3 -B scripts/transformed_harmonic_gamma_interval.py --n 2 --log-terms 96
```

The first call excludes \(1/2\).  The certificate retains the finite
linear form in logarithms and the source's explicit geometric error.  It
does not supply common-denominator control, nonvanishing of a
denominator-cleared form, or an irrationality proof.
