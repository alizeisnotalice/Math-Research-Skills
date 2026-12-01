# Gregory enclosure for a Guillera--Sondow positive kernel

For a polynomial \(P\) certified nonnegative on \([0,1]\), put
\[
 I(P)=\int_0^1\!\int_0^1
 \frac{P(xy)(1-x)}{(1-xy)(-\log(xy))}\,dx\,dy.
\]
Integrating first over the triangular fibres \(t=xy\) gives
\[
 I(P)=\int_0^1P(t)w(t)\,dt,
 \qquad w(t)=\frac1{1-t}-\frac1{-\log t}.
\]
The Gregory coefficients from \(z/\log(1+z)\) give the positive expansion
\[
 w(t)=\sum_{j\geq0}|G_{j+1}|(1-t)^j,
 \qquad \sum_{j\geq0}|G_{j+1}|=1.
\]
For \(M_j=\int_0^1P(t)(1-t)^jdt\), positivity makes
\(M_{j+1}<M_j\). Thus, after `N` listed weights,
\[
 \sum_{j=0}^{N-1}|G_{j+1}|M_j
 < I(P) <
 \sum_{j=0}^{N-1}|G_{j+1}|M_j+
 \left(1-\sum_{j=0}^{N-1}|G_{j+1}|\right)M_N.
\]
Every moment is an exact beta integral. Nonnegative power coefficients use
\(\int_0^1t^k(1-t)^jdt=k!j!/(k+j+1)!\). A nonnegative Bernstein polynomial
uses its individual nonnegative beta terms. This avoids a numerical integral.

The companion positive-kernel identity is
\[
 I(P)=P(1)\gamma+\sum_kc_k(\log(k+1)-H_k).
\]
The tool records the prime-exponent vector of the original logarithms. When
it is empty, it scales the strict interval to the reduced integer form
\(q\gamma-p\). It does not prove that such forms have useful denominators or
shrink along infinitely many indices.

```sh
python3 -B scripts/guillera_sondow_gregory_enclosure.py \
  --input examples/guillera-sondow-gregory-enclosure-cancelled.json
```
