# Fixed-centre Bessel separation: a conditional quantitative gate

This note records the exact scope of the R92 fixed-centre argument.  It is a
pointwise result at a **fixed** dyadic centre; it does not furnish a bound
uniform in the centre and is not an irrationality criterion for Euler's
constant.

## Primary source and the consumed theorem slice

The quantitative input is S. Fischler and T. Rivoal, [*Values of
\(E\)-functions are not Liouville numbers*](https://arxiv.org/abs/2301.01158),
arXiv:2301.01158v3 (7 December 2023), published in *Journal de l'École
polytechnique -- Mathématiques* **11** (2024), 1--18.  The formal version and
journal citation identify the source.  The proof slice actually used here is
Theorem 1 on the preprint's physical pp. 2--3 (also stated as Theorem 1 in
the HTML version): if an \(N\)-coordinate vector of \(E\)-functions with
coefficients in a number field \(\mathbb K\), satisfying a first-order system
over \(\mathbb K(z)\), is evaluated at \(z_0\in\mathbb K\), then every
*nonzero* integral linear form in its values has a lower bound of exponent
\(dN^d-1+\varepsilon\), where \(d=[\mathbb K:\mathbb Q]\).

Here \(\mathbb K=\mathbb Q\), \(z_0=1\), and \(N=8\), so the theorem gives
\[
 |\Lambda|>c_{h,\varepsilon}H^{-7-\varepsilon}.
\tag{1}
\]
The theorem does **not** require the eight functions to be linearly
independent in order to give (1), provided the particular \(\Lambda\) is
nonzero.  Thus a cyclic-rank calculation is useful structural evidence, but
is not a replacement for, or a hypothesis of, the quoted theorem.

## The fixed-centre system

Put \(m=2^h\) with \(h\geq1\), and
\[
 Y(x)=I_0(2x),\qquad
 U(x)=\sum_{k\geq0}\frac{H_kx^{2k}}{(k!)^2},\qquad R(x)=U(x)/Y(x),
\]
so that
\[
 L_h=(h+1)R(m)-hR(2m).
\]
At relative scales \(c=1,2\), use columns \(a_c=(y,p)^t\) and
\(b_c=(u,v-y)^t\), with
\[
 \theta a_c=M_ca_c,\qquad \theta b_c=M_cb_c+a_c,
 \qquad M_c=\begin{pmatrix}0&1\\4c^2x^2&0\end{pmatrix}.
\]
For
\[
 A=a_1\otimes a_2,\qquad
 B=(h+1)b_1\otimes a_2-h a_1\otimes b_2,
 \qquad C=M_1\otimes I+I\otimes M_2,
\]
one has \(\theta A=CA\), \(\theta B=CB+A\), and
\(L_h=B_{00}(m)/A_{00}(m)\) with \(A_{00}(m)>0\).  After the harmless
change of variable \(t=x^2\), these are eight \(E\)-functions with rational
coefficients in a rational first-order system.  Evaluating at \(x=m\) is
equivalently evaluating the rescaled system at \(1\); this is the
\(\mathbb Q\), \(N=8\) instance of (1).

For \(a\in\mathbb Z\), \(q\geq1\), apply (1) to
\(qB_{00}(m)-aA_{00}(m)\).  If \(|a/q-L_h|\leq1\), then
\(\max(|a|,q)=O_h(q)\); division by \(qA_{00}(m)\) yields
\[
 \left|L_h-\frac aq\right|\geq c'_{h,\varepsilon}q^{-8-\varepsilon}.
\tag{2}
\]
After decreasing the positive constant to cover fractions outside that unit
neighbourhood, (2) holds for every rational \(a/q\).

The essential nonzero condition is not supplied by the finite calculation.
It is supplied in R92 by the earlier assertion \(L_h\notin\mathbb Q\).  The
R91 route to that assertion uses a multiscale differential-Galois direct
product lemma.  Its displayed finite coefficient checks and ordinary-point
identities do not by themselves prove that lemma.  Therefore (2), and every
denominator conclusion below, remain conditional on that R91 functional
independence/special-value premise until it is fully proved.

## Consequence for rational truncations

Let \(V_K\) be the log-free rational Bessel truncation at the same fixed
centre, and write it in lowest terms as \(V_K=p_K/q_K\).  The positive-tail
estimate used by R92 gives
\[
 \log|V_K-L_h|\leq-2K\log K+O_h(K).
\]
Combining this with (2) gives, for each fixed \(h\),
\[
 \liminf_{K\to\infty}\frac{\log q_K}{K\log K}\geq\frac14.
\tag{3}
\]
Equivalently, for every fixed \(h\) and \(\eta>0\), all sufficiently large
\(Q\) have \(q_K>Q\) once
\[
 K\geq(4+\eta)\frac{\log Q}{\log\log Q}.
\]
The onset and all constants may depend on \(h\), \(\eta\), and
\(\varepsilon\).  Neither (2) nor (3) controls \(|bL_h-a|\) as \(h\to\infty\),
and neither compares that quantity with \(b(L_h-\gamma)\).  They therefore
do not exclude a fixed rational value of \(\gamma\).

## Replayed finite certificate

The pinned R92 script was run with CPython 3.13.18 and SymPy 1.14.0, with
bytecode disabled, and its JSON was byte-identical to the committed fixture.
It exactly reports the two determinants
\[
 -48,\qquad 5\,771\,630\,739\,456,
\]
for the four-coordinate tensor block and the eight-coordinate extended
system at \(t=1\), respectively.  It also exactly recomputes the listed
truncation bounds and reduced-denominator bit lengths for
\((m,K)\in\{2,8,32\}\times\{256,512,1024\}\).

This replay validates those finite integer/rational and symbolic-determinant
outputs.  It does not establish the Fischler--Rivoal theorem, the R91
differential-Galois direct-product lemma, nonrationality of \(L_h\), or any
uniform-in-\(h\) lower bound.
