# Base-B Addison positive-series enclosure for Euler's constant

## Source, version and formal status

The source is Khodabakhsh Hessami Pilehrood and Tatiana Hessami Pilehrood,
“Vacca-Type Series for Values of the Generalized Euler Constant Function and
its Derivative,” *Journal of Integer Sequences* **13** (2010), Article
10.7.3. The journal page identifies the publication and links its LaTeX source. [Journal of Integer Sequences](https://cs.uwaterloo.ca/journals/JIS/VOL13/Pilehrood/pilehrood2.html)

The locally archived
preprint is arXiv:0808.0410v1 (2008-08-04), local locator
`07_Irrationality_Transcendence_Compendium/PDF/EXT-0018_Vacca_type_series_for_values_of_the_generalized_Euler_constant_function_and_its_deriv.pdf`,
SHA-256 `998c9e2d85231a69dc229337a837cd4ab0bf2d69237f9548792d00c2508c344f`.
Its pp. 1--2 give the specialised identity used below; the published source
labels it equation (10).

For an integer $B>1$, set $L_B(n)=\lfloor\log_B(Bn)\rfloor$, the number
of base-$B$ digits of $n$.  Equation (10), after cancelling the polynomial

\[
P_B(n)=\prod_{r=1}^{B-1}(Bn+r)
\sum_{m=1}^{B-1}\frac{m(B-m)}{Bn+m},
\]

states the positive rational series

\[
 \gamma=\frac12+\sum_{n\ge1}L_B(n)
 \sum_{m=1}^{B-1}\frac{m(B-m)}{Bn(Bn+m)(Bn+B)}. \tag{A}
\]

Thus a finite truncation through $n=B^K-1$ is rational.  The installed
script uses only `fractions.Fraction` to evaluate it.

## Strict tail certificate

Let $S_{B,K}$ be the right-hand side of (A) through $B^K-1$.  Positivity
gives $S_{B,K}<\gamma$.  For $B^j\le n<B^{j+1}$, $L_B(n)=j+1$, and

\[
 \sum_{m=1}^{B-1}\frac{m(B-m)}{Bn(Bn+m)(Bn+B)}
 <\frac{B^2-1}{6B^2n^3}.
\]

There are $(B-1)B^j$ terms in that block.  With $x=B^{-2}$, summing the
geometric-arithmetic majorant gives the fully rational bound

\[
 0<\gamma-S_{B,K}<
 \frac{(B^2-1)(B-1)}{6B^2}
 \frac{x^K\bigl(K+1-Kx\bigr)}{(1-x)^2}. \tag{T}
\]

This proof is deliberately independent of floating-point evaluation and is
implemented verbatim in `scripts/base_b_addison_gamma_interval.py`.

## Existing-overlap check

At $B=2$, (A) is exactly the classical binary Addison form

\[
\gamma=\frac12+\sum_{n\ge1}
 \frac{L_2(n)}{2n(2n+1)(2n+2)}.
\]

The binary Vacca series uses $L_2(n)/(2n(2n+1))$ and a separate rational tail bound. [Binary Vacca/Glaisher enclosure](finite-rational-series.md)

For a reproducible exact enclosure, run:

~~~sh
python3 -B scripts/base_b_addison_gamma_interval.py --base 3 --blocks 4
~~~

## Arithmetic boundary

To use these truncations in an irrationality argument, establish denominator control, nonvanishing, and a smallness estimate for a common-denominator-scaled integer form on one infinite index set.
