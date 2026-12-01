# Zero-set reduction for the Tomar square kernel

For the kernel \(K\) in Tejasvi Singh Tomar, *Bounds for the weak type
\((1,1)\) constant of the centred maximal operator over squares*, physical
pp. 6--7, write
\[
 Af(x)=\sum_{j=1}^2\int_{\mathbb R}
 [f(x+t e_j)+f(x-t e_j)-2f(x)]|t|^{-1-\alpha}\,dt.
\]
If the independently established C1 premise \(K\geq0\) holds and \(K(x)=0\),
then every numerator in this integral is
\(K(x+t e_j)+K(x-t e_j)\geq0\).  Thus C4 holds at that zero-set point
whenever the integral is defined.  The same proof uses no convexity claim and
does not cover points where \(K\ne0\).

For the fixed source tree at commit
`3af09fc359ce262f4a7f63d34b0d97e6d4d95d1a`, the paper and
`cert/README.md` state that square symmetries reduce C1, C2 and C4 to
\(0\le v\le u\).  The certificate's full C4 work remains necessary on cells
where the two summands \(cA\Psi\) and \(AS\) can cancel, especially around
\(|u|+|v|=R\).  The finite script below checks only the exact zero-set
evaluation and selected neighbour values.  It is a reproducible sanity check
for this reduction, not a replacement for C1 or the all-scale C4 certificate.

```sh
python3 scripts/verify_zero_set_c4.py /path/to/certificate.json
```

Pass `--self-test` to check that the finite helper accepts a nonnegative
zero-set stencil and rejects a negative C1 sample.

The source certificate has \(\alpha=47/40\), \(R=33/20\), \(h=1/32\),
and a cubic-spline part with finitely many rational coefficients.  The script
uses exact rational arithmetic only at a point outside the singular support.

Source use. Physical p. 7, C1--C4 and the zero-set paragraph.  See also the
[full kernel certificate route](tomar-square-kernel-upper.md) and its
[version binding](tomar-square-source-editions.md).
