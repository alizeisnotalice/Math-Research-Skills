# Rational digamma values and the Euler constant

M. Ram Murty and N. Saradha, *Transcendental values of the digamma
function*, *Journal of Number Theory* 125(2) (2007), 298--318,
[doi:10.1016/j.jnt.2006.09.017](https://doi.org/10.1016/j.jnt.2006.09.017).
The checked local published PDF has SHA-256
`648488550f5b1d82037741593d1287bbfac0d3fb4e1cb85193b6e22b753d46eb`
and 21 physical pages. Physical pp. 1--4 give the abstract, Gauss's formula,
Theorems 1, 3, 4, and the explicit small-denominator examples.

For the reduced rational \(a/q\), \(q>1\), the script emits the finite
Gauss identity

\[
\psi(a/q)+\gamma=-\log(2q)-\frac{\pi}{2}\cot(\pi a/q)
+2\sum_{1\le j\le(q-1)/2}\cos(2\pi aj/q)\log\sin(\pi j/q).
\]

It also records the paper's Theorem 1 admission fact that
\(\psi(a/q)+\gamma\) is transcendental. Theorem 3 separately says that at
most one member of the specified set containing \(\gamma\) and the reduced
rational digamma values can be algebraic. Neither statement determines the
algebraicity or irrationality of \(\gamma\).

Run:

~~~sh
python3 -B scripts/rational_digamma_gauss_gate.py --numerator 1 --denominator 4
~~~

The result gives the checked formula
\(\psi(1/4)+\gamma=-\pi/2-3\log2\). For a general denominator the output
retains the exact finite trigonometric-logarithmic expression. The script
rejects arguments outside \(0<a<q\), and reduces a non-coprime input before
applying the formula. Its self-test checks the seven small simplifications
and numerically compares the Gauss identity for reduced fractions with
denominator at most 12. The numerical comparison validates implementation
arithmetic only. The source theorem remains the basis for transcendence.
