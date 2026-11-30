# Periodic finite tori and the infinite lattice

## Exact identity

For the continuous-time nearest-neighbour generator with Fourier symbol
\[
  \omega(k)=2\sum_{j=1}^d(1-\cos k_j),
\]
the return probability on the periodic torus \((\mathbb Z/L\mathbb Z)^d\)
is
\[
 p_{t,L}^{\rm per}(0,0)
 =L^{-d}\sum_{q\in(\mathbb Z/L\mathbb Z)^d}
   e^{-t\omega(2\pi q/L)}.
\]
Fourier-series aliasing (equivalently, periodising the infinite-lattice
kernel) gives the exact nonnegative image expansion
\[
 p_{t,L}^{\rm per}(0,0)
 =\sum_{m\in\mathbb Z^d}p_t^{\mathbb Z^d}(Lm),
 \qquad
 p_t^{\mathbb Z^d}(x)=e^{-2dt}\prod_{j=1}^d I_{|x_j|}(2t).
\]
Thus the difference between the torus return probability and the infinite
one is the sum over \(m\ne0\), rather than an identity between the two.
The script records a floating-point/high-precision numerical image tail; it
is not an interval certificate.

## Why this is a component, not a transfer of the paper

OpenAI Math, *The first lattice correction to Bloch's law*, physical p. 1,
defines the infinite-volume ideal density using the Brillouin-zone integral;
physical pp. 34--35 take the free-boundary thermodynamic limit before the
zero-field limit; physical p. 36 expands the infinite kernel
\[
 I(t)=(2\pi)^{-1}\int_{-\pi}^{\pi}e^{-2t(1-\cos k)}\,dk.
\]
Its local copy was rehashed as
4c19762cfd46fbb074ee35290bfd6200bc9827def6fa58c08f471dad7b2f5456.
The finite periodic identity above is an elementary, independently supplied
Fourier calculation for checking discretisations of that same exact symbol.
It is deliberately not asserted to model the source's free-boundary
interacting system, its volume-limit order, or its magnetization theorem.

## Operational boundary

Use this component only when all of the following are fixed: positive time,
an integer side length at least two, a positive fixed dimension, periodic
boundary conditions, and the symbol displayed above.  Changing the
dispersion, using a free-boundary cube, allowing the dimension to scale, or
claiming a rigorous tail bound requires a separate analysis.
