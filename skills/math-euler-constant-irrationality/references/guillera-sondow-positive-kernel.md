# Guillera--Sondow positive kernel with a finite Hasse certificate

For a polynomial \(P(t)=\sum_{k=0}^d c_k t^k\) which is nonnegative on
\([0,1]\), consider the weighted Guillera--Sondow kernel

\[
 I(P)=\int_0^1\!\int_0^1
 \frac{P(xy)(1-x)}{(1-xy)(-\log(xy))}\,dx\,dy .
\]

The unweighted identity is the two-dimensional \(\gamma\) specialization in
Guillera and Sondow, *Double integrals and infinite products for some
classical constants via analytic continuations of Lerch's transcendent*,
[arXiv:math/0506319](https://arxiv.org/abs/math/0506319). The computation
below is independently elementary and fixes the exact scope of the script.

For the diagonal monomial, expand \((1-xy)^{-1}\), use
\(( -\log(xy))^{-1}=\int_0^\infty (xy)^u\,du\), and integrate in \(u\).
The resulting telescoping sum is

\[
 \int\!\int (xy)^k\frac{1-x}{(1-xy)(-\log(xy))}\,dx\,dy
 =\gamma+\log(k+1)-H_k .
\]

Consequently

\[
 I(P)=C\gamma+\sum_kc_k\bigl(\log(k+1)-H_k\bigr),
 \qquad C=P(1)=\sum_kc_k.
\]

The script accepts nonnegative power coefficients directly. It also accepts
nonnegative Bernstein coefficients, expands them exactly, and uses that basis
as the positivity certificate. The final Bernstein coefficient must be
positive so \(C>0\). Negative monomial coefficients produced by a Bernstein
expansion are permitted. They do not reverse the positivity conclusion.

After the triangular substitution \(t=xy\), the same integral is
\(\int_0^1P(t)w(t)\,dt\), where
\[
 w(t)=\frac1{1-t}-\frac1{-\log t}.
\]
The elementary inequalities
\(2(1-t)/(1+t)<-\log t<(1-t)/t\) give \(1/2<w(t)<1\). Therefore every
accepted nonzero input receives the independent strict bound
\[
 \frac12\int_0^1P(t)\,dt<I(P)<\int_0^1P(t)\,dt.
\]
The mass is calculated exactly. For Bernstein coefficients of degree \(d\),
it is their sum divided by \(d+1\). This is a bound for the integral itself,
not for a Hasse remainder.

For the directed finite remainder it inserts Hasse's positive series

\[
 \gamma=\sum_{n\ge1}\frac1{n+1}
 \sum_{j=1}^n(-1)^{j+1}\binom nj\log(j+1).
\]

Its \(n\)-th inner sum equals
\(\int_0^\infty e^{-u}(1-e^{-u})^n/u\,du\), hence is positive and at most
\(1/n\). After `hasse_terms=N`, the omitted contribution is strictly between
\(0\) and \(1/(N+1)\). Multiplying by \(C\) gives the reported strict
remainder interval. All logarithms, including those left by the finite Hasse
sum, are stored as exact prime exponent vectors. A log-cancellation claim is
emitted only when that displayed vector is empty.

The program separately records the original limiting logarithms in
\(I(P)=C\gamma+\sum c_k(\log(k+1)-H_k)\). If those logarithms cancel, it
reduces \(\gamma-p/q=I(P)/C\) and applies the integral interval after scaling
to provide strict bounds for \(q\gamma-p\). It retains the Hasse finite
logarithms as a separate object. Asking for their cancellation remains a
separate, stricter command-line gate.

```sh
python3 -B scripts/guillera_sondow_positive_kernel.py \
  --input examples/guillera-sondow-positive-kernel-power.json
```

This establishes a finite integral identity, positivity, and a directed tail.
It does not produce common denominators, integer linear forms whose size
shrinks along an infinite sequence, or an irrationality proof for \(\gamma\).
