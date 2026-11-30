---
name: math-lattice-heat-asymptotics
description: Prove and safely use the first large-time correction for the continuous-time nearest-neighbor lattice heat kernel. Use for the exact dispersion 2(1-cos k), tensor-product dimensions, and clearly separated physical scaling.
---

# Nearest-neighbor lattice heat asymptotics

Use this reference method when the kernel is exactly
\[
 I(t)=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-2t(1-\cos k)}\,dk,\qquad t\ge1,
\]
or when a d-dimensional independent-coordinate kernel is its d-th power.  It proves
\[
 I(t)=(4\pi t)^{-1/2}\left(1+\frac1{16t}+O(t^{-2})\right),\qquad
 I(t)^d=(4\pi t)^{-d/2}\left(1+\frac d{16t}+O_d(t^{-2})\right).
\]

Read [the proof and boundaries](references/nearest-neighbor-heat-kernel.md) before transferring this calculation to a physical observable.  State the dispersion, kernel normalization, dimension, and any external time scaling (for example t=beta S).  The calculation proves only the ideal lattice heat-kernel expansion; it does not prove an interaction correction or identify a model-dependent remainder.

For a different finite-range dispersion, do not reuse the coefficient 1/16.  First derive the Taylor jet at its non-degenerate minima and separately control all other frequencies.

## Finite periodic torus versus the infinite lattice

Before treating a finite periodic Fourier sum as the infinite-lattice kernel, run:

~~~sh
python3 scripts/torus_vs_infinite_heat.py --time 1.25 --side 7 --dimension 3 --image-cutoff 6
~~~

For the same nearest-neighbour generator, the tool independently compares

\[
  L^{-d}\sum_{q\in(\mathbb Z/L\mathbb Z)^d}
  e^{-2t\sum_j(1-\cos(2\pi q_j/L))}
\]

against a truncated nonnegative Bessel image sum
\(\sum_{m\in[-M,M]^d}e^{-2dt}\prod_j I_{|m_j|L}(2t)\).  Their infinite
versions are equal by Fourier aliasing; a positive reported image_gap is the
omitted image mass at the working precision.  The calculation is numerical
evidence for a specified finite torus, not a uniform finite-volume error
bound.  In particular, the source itself uses free-boundary cubes and sends
volume to infinity before the zero-field limit; it does not license replacing
that argument by a periodic-torus calculation.  See
[finite/infinite conventions](references/finite-torus-vs-infinite.md).
