# Receiver blocks for axial orbit mixtures

Let a source be a finite sum of uniform orbit measures on
\(\mathbb R^k\oplus\mathbb R^m\), with orbit point \((y,\rho U)\), where
\(U\) is uniform on \(S^{m-1}\). A receiver block has axial box
\(x_i\in[a_i,b_i]\), transverse radius \(r\in[\ell,u]\), and one fixed
open-ball witness with squared radius \(R^2\). Its volume is
\[
 \omega_m\prod_i(b_i-a_i)(u^m-\ell^m).
\]

The checker uses the maximum axial squared distance from the box to each
source. For \(r\rho>0\), the cap threshold is
\[
 t(r)=\frac{r+C/r}{2\rho},\qquad C=|x-y|^2+\rho^2-R^2.
\]
On \(0<\ell\le r\le u\), its maximum occurs at an endpoint. If \(\ell=0\)
and \(C\ge0\), the closed receiver block contains an axis point whose orbit
is on or outside the open-ball boundary; the uniform lower mass is therefore
zero. (The equality case is essential because the ball is open.) Otherwise
the endpoint \(u\) suffices. The implementation handles \(\rho=0\) as a
fixed-distance source, and in \(m=1\) evaluates the two-point orbit exactly.

With \(d=k+m\) and \(\tau=\alpha\omega_d\), every receiver block must pass
\[
 \mu(B((x,re_1),R))^2>\tau^2(R^2)^d.
\]
The output sums \(V/\omega_m\), then reports
\[
 \frac{\alpha V}{\mu(\mathbb R^d)}=
 \frac{\tau(V/\omega_m)}{\mu(\mathbb R^d)}\frac{\omega_m}{\omega_d}.
\]
It writes the last factor as a rational coefficient times an integral power
of \(\pi\), and supplies an outward rational bracket. More explicitly,
\(\omega_n=c_n\pi^{\lfloor n/2\rfloor}\), where \(c_0=1\), \(c_1=2\), and
\(c_n=2c_{n-2}/n\); this includes \(c_3=4/3\) and \(c_5=8/15\).
Inputs with zero axial dimension or a shell beginning at radius zero are
supported. The certificate only covers the listed finite blocks and witnesses.
