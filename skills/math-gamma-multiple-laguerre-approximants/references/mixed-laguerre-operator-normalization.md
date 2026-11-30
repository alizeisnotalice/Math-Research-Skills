# Mixed-Laguerre derivative and rational evaluation certificate

For a positive rational input \(x=a/b\) and an integer \(n\geq1\),
`scripts/certify_mixed_laguerre_operator.py` verifies the finite coefficient
identity behind Wolfs--Van Assche's improved type-I construction.  It starts
from Proposition 2.2 and applies the exact operator

\[
 \frac1{n!}\frac{d^n}{dx^n}\left[x^n\bigl(L_{n;1}^{(I)}(x)
 -L_{n;2}^{(I)}(x)(\gamma+\log x)\bigr)\right].
\]

Proposition 2.5 gives the resulting pair \(F_{n;1}^{(I)},F_{n;2}^{(I)}\).
For every coefficient \(x^k\), the checker verifies the binomial derivative
factor and the finite logarithmic correction.  It then checks the direct
rational-evaluation consequence of Proposition 2.6,

\[
n!\operatorname{lcm}(1,\ldots,n)b^n F_{n;1}^{(I)}(a/b),\qquad
n!\operatorname{lcm}(1,\ldots,n)b^n F_{n;2}^{(I)}(a/b)\in\mathbb Z.
\]

The output gives the corresponding integer form in
\(\gamma+\log(a/b)\), including its computed common divisor.  It checks a
finite algebraic identity and a denominator normalization.  It does not give
an error bound, a nonvanishing statement, or an irrationality result.

Run, for example:

```sh
python3 -B scripts/certify_mixed_laguerre_operator.py --n 2 --x 3/2
```

## Source scope

Walter Van Assche and Thomas Wolfs, *Rational approximation of Euler's
constant using multiple orthogonal polynomials*, arXiv:2404.09799v3,
physical pp. 6 and 9--10, Propositions 2.2, 2.5, and 2.6.  The paper appeared
as *Combinatorial and Number Theory* 14 (2025), 141--162,
DOI [10.2140/cnt.2025.14.141](https://doi.org/10.2140/cnt.2025.14.141).
The local source checked here is v3.  Its SHA-256 is
`d56423c36c73e318ae6850d1c8a36a309766db668041d9c3161500c54adf9459`.
