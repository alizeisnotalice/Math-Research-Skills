# q-logarithm and geometric reciprocal tails

Use this card to create exact finite intervals for the q-logarithm or a
geometric-index reciprocal tail. It is a q-series tool, not an Euler-constant
integer-linear-form certificate.

## Source and range

Jonathan Sondow and Wadim Zudilin, *Euler's constant, q-logarithms, and
formulas of Ramanujan and Gosper*, local arXiv:math/0304021v1, 2003-04-02,
`P09_Euler_s_constant_q_logarithms_and_formulas_of_Ramanujan_and_Gosper.pdf`,
SHA-256 `80b8fdd56e422cb559f4e0dda4fb38e81eaa512f976ec7285a0918252fa04342`.
The published version is *The Ramanujan Journal* 12 (2006), 225--244,
DOI [10.1007/s11139-006-0075-1](https://doi.org/10.1007/s11139-006-0075-1).
Formula and page citations refer to the local preprint.

Physical p. 2 defines

\[
 \ln_q(1+z)=\sum_{\mu\ge1}\frac{(-1)^{\mu-1}z^\mu}{q^\mu-1}.
\]

The script admits only integer \(q\ge2\) and rational \(0\le z<q\); the
adjacent alternating partial sums are then exact rational bounds. Lemma 1 on
physical p. 4 gives, for \(n\ge0\) and \(0<k<q^{n+1}\),

\[
 \sum_{\nu=n+1}^\infty\frac1{q^\nu+k}
 =\frac1k\ln_q\!\left(1+\frac{k}{q^n}\right).
\]

For \(k=0\), the tail equals \(1/[q^n(q-1)]\) exactly. The script rejects
parameters outside the stated range.

```sh
python3 -B scripts/q_log_bounds.py q-log --q 2 --z 1/2 --terms 20
python3 -B scripts/q_log_bounds.py geometric-tail --q 2 --n 3 --k 1 --terms 20
```

The source's binary and ternary gamma routes have additional integral,
integer-scaling, and infinite-index hypotheses. A single certified q-log
interval is not a gamma irrationality result, and the q>3 obstruction noted
there does not limit this finite interval computation.
