# Affine positive-codimension Gaussian scale transport

This card packages the R290--R291 geometry from the local
`euclidean-ball-maximal` project. It concerns the ordinary centered
Euclidean-ball maximal operator for a finite positive measure supported on one
affine \(k\)-plane in \(\mathbb R^d\). It does not apply to arbitrary
full-dimensional inputs.

## R290: static coupling below half dimension

R290 treats \(k/d\le b<1/2\). After choosing a source atom and a fixed
tangential Gaussian displacement, the logarithmic Gaussian sum has a scale
derivative bounded by a residual-square term and a displacement-square term.
Posterior resampling makes the residual a standard \(k\)-Gaussian in
expectation, leaving positive radial drift when \(b<1/2\).

Its all-scale step uses \(\lambda=2^{-8}\) and dyadic indices modulo \(12\):

\[
  (1+12/\lambda)^k(2\lambda)^d\le1
  \qquad (k\le d/2).
\]

The fixed-displacement crossing term is exactly the obstruction that prevents
this predecessor from reaching every fixed \(b<1\).

## R291: transport the Gaussian mixture

Write the support plane as \(\mathbb R^k\times\{0\}\), put
\(\sigma=e^\ell/\sqrt d\), and for a finite atomic measure define

\[
 f_\ell(x)=\sum_a w_a e^{-|x-a|^2/(2\sigma^2)},\qquad
 p_\ell(x)=\frac{f_\ell(x)}{W(2\pi\sigma^2)^{k/2}}.
\]

With posterior weights
\[
 \pi_a(x)=\frac{w_a e^{-|x-a|^2/(2\sigma^2)}}{f_\ell(x)},\qquad
 v_a=\frac{x-a}{\sigma},\qquad \mu=\sum_a\pi_a v_a,
\]
the scale transport velocity is
\[
 \dot X_\ell=-\sigma^2\nabla\log p_\ell(X_\ell)
 =X_\ell-\sum_a\pi_a(X_\ell)a=\sigma\mu.
\]

Because \(\partial_\ell p_\ell=\sigma^2\Delta p_\ell\), it satisfies
\(\partial_\ell p_\ell+\operatorname{div}(p_\ell\dot X_\ell)=0\). Thus
\(X_\ell\sim p_\ell\) is carried to the correct marginal at every scale, while
the independent normal-coordinate radius stays on the path.

For \(U_\ell=\log f_\ell(X_\ell)\), the crossing term cancels:
\[
 \frac{d}{d\ell}U_\ell
 =\sum_a\pi_a|v_a|^2-|\mu|^2
 =\sum_a\pi_a|v_a-\mu|^2
 =\operatorname{Var}_{\pi}(v_a).
\]
This is the posterior-variance derivative. At a fixed scale, sampling
\(X_\ell\sim p_\ell\), then \(a\sim\pi(X_\ell)\), makes \(v_a\) a standard
\(k\)-Gaussian. Hence, for \(k/d\le b<q<1\),
\[
 \mathbb E[(U'_\ell-qd)_+]
 \le\mathbb E[(\chi_k^2-qd)_+]\le C_b e^{-c_b d}.
\]

Tonelli and Markov on a logarithmic dyadic band yield a good-path increment
\(U_{\ell+1/\sqrt d}-U_\ell\le q\sqrt d+1\). The independent normal
codimension \(d-k\ge(1-b)d\), its chi-density, and radial change of variables
then sum the windows. This gives a one-band constant depending on \(b\);
approximation extends the result from finite atoms to finite positive Borel
measures on that same plane.

## Reusable dyadic all-scale gate

Choose \(p<d\), and optionally a fixed rational cap \(b\) with
\(p/d\le b<1\). Define
\[
 j=\left\lceil\frac{1+4b}{1-b}\right\rceil,\qquad
 \lambda=2^{-j},\qquad H=j+1.
\]
If no explicit cap is supplied, \(b=p/d\), so this is
\(j=\lceil(d+4p)/(d-p)\rceil\).

In one dyadic congruence class modulo \(H\), later radii are below
\(2^{1-H}R=\lambda R\). A \(\lambda R\)-net in the support plane covers old
sources by at most \((1+12/\lambda)^k\) balls. Their enlarged observer
volume has relative cost
\[
 (1+12/\lambda)^k(2\lambda)^d
 \le(1+12\,2^j)^p2^{(1-j)d}
 <2^{d+4p-j(d-p)}
 \le2^{d[1+4b-j(1-b)]}\le1.
\]
For \(p=0\), the strict middle inequality becomes equality at the coarse
term, which is still at most one. Equivalently,
\[
 2\lambda(1+12/\lambda)^b\le1.
\]

Old sources therefore cause no geometric growth within a congruence class;
new source mass is paid once. R291 supplies a schematic all-scale constant
\(H(C_b+1)\), where \(C_b\) contains the one-band transport and normal-radius
terms. `scripts/check_ball_affine_packing_scale.py` verifies the displayed
finite rational/integer geometry and, when rational atoms are present, their
affine rank by exact row reduction.

```sh
python3 -B scripts/check_ball_affine_packing_scale.py --input examples/ball-affine-packing-scale-positive.json
python3 -B scripts/check_ball_affine_packing_scale.py --input examples/ball-affine-packing-scale-rank-positive.json
python3 -B scripts/check_ball_affine_packing_scale.py --input examples/ball-affine-packing-scale-rank-rejected.json
python3 -B scripts/check_ball_affine_packing_scale.py --self-test
```

The first two commands exit zero; the rank-rejected fixture exits one. The
tool certifies geometry and the supplied finite-atomic rank gate, never a
level-set volume or numerical weak-type constant. The fixtures were verified
with CPython 3.13.18.

## Quantitative boundary loss

The method needs positive codimension. For the chosen cap \(b<1\),
\[
 \frac{1+4b}{1-b}<H\le\frac{1+4b}{1-b}+2.
\]
Thus the explicit scale-modulus loss is \(O((1-b)^{-1})\) as
\(b\uparrow1\). The normal dimension \((1-b)d\), radial density estimate,
and Gaussian-tail margin deteriorate at the same boundary. R291 therefore
claims a finite constant for every fixed \(b<1\), not one uniform as
\(b\uparrow1\); when \(b=1\), its independent normal-radius argument is
absent.

Source: local `euclidean-ball-maximal` R290 commit `b34ff28` and R291
commit `b7899e9` (2026-12-01).
