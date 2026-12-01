# Affine-mass window slices

Use this card for a finite positive atomic probability measure supported on a
fixed (d)-dimensional affine plane in (mathbb R^n), with (1\le d<n).
It distinguishes three facts which have different scopes:

1. a pair of mass windows can have genuinely new volume;
2. a finite list of windows at one source has an exact normal-section cost;
3. summing those costs over arbitrary positive weights gives a Shannon-entropy
   upper bound.

The last item is an analytic theorem, not a numerical entropy calculation.

## Why a sum of windows is not automatic

R300 supplies two contrasting two-window examples.  For three equal atoms on
a planar equilateral triangle and a fixed small observation ball, one-atom
witness windows are nested: the true union is the largest window, rather than
the sum of the two window volumes.  In its displayed local ball both window
contributions have superexponentially small weak-type normalization, so this
does not furnish a global lower bound.

R301 changes the scale so that the complete level-set contribution is visible.
For (m) equal atoms at ((u_i/\sqrt n,0)\in\mathbb R^2\times
\mathbb R^{n-2}), threshold (1/(m\omega_n)), and
(r_k=k^{1/n}), write (d_k(y)) for the (k)-th nearest planar distance.
The exact normal-section kernels are

\[
 H_k(y)=\left(r_k^2-\frac{d_k(y)^2}{n}\right)_+^{(n-2)/2},
 \qquad G_k(y)=k e^{-d_k(y)^2/2}.
\]

With (d\rho(y)=dy/(2\pi m)), the first window, intersection, union, and
new second-window contribution are obtained by integrating respectively
(H_1,\min(H_1,H_2),\max(H_1,H_2),(H_2-H_1)_+).  For the two specified
windows, replacing (H_k) by (G_k) has a position- and atom-count-uniform
(O(n^{-1})) error.  The positive second-window contribution in regular
polygon examples is real.  This approximation cannot be summed over an
unbounded number of windows: its stated coefficient grows with (k).

## Exact all-window affine envelope

Let (P=\sum_i p_i\delta_{a_i}), \(p_i>0\), \(\sum_i p_i=1\), and
normalize the threshold by \(\lambda\omega_n=1\).  A source subset
(S) of mass (p=\sum_{i\in S}p_i) has radius (r=p^{1/n}).  At an
in-plane observation coordinate (u), put
\(D=\max_{i\in S}|u-a_i|\).  The normal section, divided by
\(\omega_n\), is

\[
 p K_r(D),\qquad
 K_r(t)=\frac{\omega_{n-d}}{\omega_n}r^{-d}
       \left(1-\frac{t^2}{r^2}\right)_+^{(n-d)/2}. \tag{1}
\]

Here (K_r) integrates to one on the affine plane.  If (L_i) is the
deduplicated list of radii of all geometrically nonempty subset windows
containing source (i), then pointwise

\[
 pK_r(D)\le\sum_{i\in S}p_iK_r(|u-a_i|)
 \le\sum_i p_i\max_{s\in L_i}K_s(|u-a_i|). \tag{2}
\]

Taking the union over subset windows and integrating proves an upper bound by
the mass-weighted single-source envelopes.  This deliberately forgets that
different sources must select the same radius, so it is an upper bound and
need not be sharp.

For a fixed source, (K_r(t)), as a function of \(\log r\), rises and then
falls; its maximum is at (t/r=\sqrt{d/n}).  Therefore, for
(s_1<\cdots<s_h),

\[
 \int\max_{s\in\{s_1,\ldots,s_h\}}K_s
 =1+\sum_{j<h}V(s_j,s_{j+1}),\qquad
 V(s,t)=\int (K_t-K_s)_+. \tag{3}
\]

Writing

\[
 B(n,d)=\frac dn\frac{\omega_d\omega_{n-d}}{\omega_n}
 \left(\frac dn\right)^{d/2}
 \left(1-\frac dn\right)^{(n-d)/2},\qquad A=nB(n,d),
\]

direct differentiation gives

\[
 V(s,t)\le\min\{1,A\log(t/s)\}. \tag{4}
\]

The positive derivative is supported on
\(r\sqrt{d/n}<|z|<r\); its integral is exactly (A).  This is the
all-scales step absent from the R301 Gaussian comparison.

Every feasible (L_i) begins at (p_i^{1/n}) and ends at most at one.  Thus
the weighted version of (3)--(4) gives the analytic statement

\[
 \lambda\,|\{M_B^cP>\lambda\}|
 \le 1+B(n,d)\sum_i p_i\log\frac1{p_i}. \tag{5}
\]

It accepts arbitrary positive weights and arbitrarily many feasible windows.
It is only for measures actually supported on the stated affine plane; it is
not a dimension-free bound for general inputs.  It also does not claim that
the right side stays bounded when the entropy or the dimension ratio grows.

## Exact rational (d=2) slice audit

For (d=2), even (n\ge4), and adjacent rational radii (s<t), set
\(b=t/s\) and (q=(n-2)/2\).  If (b^{1/q}) is rational, the crossing
coordinate and fee in (3) are rational:

\[
 z=\frac{1-b^{-2/q}}{1-b^{-2-2/q}},\qquad
 V(s,t)=\left(1-\frac z{b^2}\right)^{n/2}-(1-z)^{n/2}. \tag{6}
\]

`scripts/check_affine_mass_window_slices.py` checks (3) and (6) with
`Fraction`, without floating point.  Its input includes rational in-plane
centres solely to identify the same-centre normal sections; it does not test
which subset windows are geometrically feasible, calculate a maximal level
set, or numerically evaluate Shannon entropy.  The positive fixture uses
sixteen atoms of mass (1/16), so each list starts exactly at
((1/16)^{1/4}=1/2); its adjacent (1/2\to1) fee is exactly (3/5).

```sh
python3 -B scripts/check_affine_mass_window_slices.py --input examples/affine-mass-window-slices-positive.json
python3 -B scripts/check_affine_mass_window_slices.py --input examples/affine-mass-window-slices-rejected.json
python3 -B scripts/check_affine_mass_window_slices.py --self-test
```

## Frozen source record

| Round | Commit | Report SHA-256 | Verifier SHA-256 |
| --- | --- | --- | --- |
| 300 | `8ac9005d79a677a759adf6893be696a3b8d44edd` | `e614ff725086cb8c7d55de0945ee6e56d2066833f78886d3cc630cfb29932b30` | `7ab82c9be64c61be509b248c9550e3b76cd6f5c24b7d4dc2b4a69e6c00ccb245` |
| 301 | `f0aa5ef8509ce0c3ea2092e7a0acf2e8b1a32ac5` | `f5ba15c511ba37ed3e0f6a4eed56193388503797ea733a6e165722bc207a3e0c` | `464202d4947e0f09932e0d8e8187a480a251c84bce59dd560dbebd1f7bac3aa0` |
| 302 | `2d8cb08b253b44c73d42e8c86016cd05f12332e7` | `f5b4ec04f3d30a0385a4c8f1df19983132b93c2267870d0115abd22ebd62b3e1` | `412dcb428e8f147f11d4e6395bfc603b9faa7c1333debf70e5c3ca81240de3ca` |

All three original verifiers were replayed under CPython with `-B`.  R300 and
R301 include numerical quadrature as diagnostics; the exact envelope identity
and entropy theorem recorded here are the analytic R302 statements.
