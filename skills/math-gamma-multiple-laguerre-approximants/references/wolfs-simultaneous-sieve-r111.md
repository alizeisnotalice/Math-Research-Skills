# Simultaneous local Laguerre sieve (R111)

For squarefree \(M\), write

\[
 X_M(n)=\frac1{\varphi(M)}\sum_{d\mid M}\mu(M/d)dR_{dn},
 \qquad n=M^h.
\]

The R111 local statement is

\[
 v_p(X_M(M^h))=2h+v_p(C_p)+v_p\!\left(\prod_{\ell\mid M}(\ell^2+\ell+1)\right)
\]

when the finite tail conditions are met.  The script
`scripts/check_wolfs_simultaneous_sieve.py` makes the condition effective
without materialising the enormous rational \(R_{M^h}\).  It evaluates only
the reversed finite modular head for each \(d\mid M\), plus an independently
accumulated factorial coefficient.

Use the bundled large certificate:

```sh
python3 -B scripts/check_wolfs_simultaneous_sieve.py \
  --input examples/wolfs-simultaneous-sieve-2310-h20.json
```

For \(M=2310\) and \(h=20\), its local valuations at
\(2,3,5,7,11\) are respectively `35, 40, 38, 41, 38`.  The modular tail has
three gates: the factorial cutoff lies inside the available \(p\)-power,
the far tail reaches the requested precision, and the two normalised finite
products have unit denominators at that precision.  The harmonic sieve has a
separate lower valuation bound and is checked before its residue is ignored.

This is a local theorem/certificate, not a denominator-factorisation tool:
the reported valuations say which specified prime powers survive in the
reduced numerator.  They provide no upper bound for the contribution of all
other primes and no irrationality conclusion.
