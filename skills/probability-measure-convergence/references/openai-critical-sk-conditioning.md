# Critical-SK conditional-law references

For a square-summable Gaussian-coordinate variance profile with divergent trace and the draft's spectral representation, use the stated finite-deletion conditional densities for the centered square-series constraint. A caller must provide the finite nonzero tail density and its variance-tail/Fourier-integrability witnesses; the output is a compatible finite-coordinate law, not a universal conditional-law constructor.

Source: *Functional universality of critical SK autocorrelations*, SHA-256 `f38734b35e639f883e767d3fa2cfe34a4298d09a81b12df1e48bff465cc8c950`, physical pp. 8--9, Proposition 2.3.

Scoped reference. For the quench paper, use its stationary-conditioned measure and recovery package only when those inputs are explicitly supplied. Its finite-coordinate/cap statements do not on their own establish entrance, universality, or functional convergence.

Source: *Universality of critical quench autocorrelations in the Sherrington--Kirkpatrick model*, SHA-256 `12d511db42d09b8caeec0651174c81b13ec93d419422031a423344659347a757`, physical pp. 7--9, Proposition 2.1.

## Finite tail-conditioned angular slice

Proposition 2.1(1) (physical p. 7) gives, for its supplied edge sequence and
stationary conditioned measure, the following finite interface.  With
\(\ell_a=(g_a+b)^{-1}\), fix the tail through
\(T=\sum_{a>m}(x_a^2-\ell_a)\).  The remaining coordinates lie on the
quadratic slice

\[
 \sum_{a\le m}x_a^2 = \rho_m^2,
 \qquad \rho_m^2=D_g(b)+\sum_{a\le m}\ell_a-T.
\]

`scripts/check_sk_conditional_angular_constraint.py` is an exact-rational
compatibility check for a *supplied* finite point on that slice.  It verifies
positive finite variances, positive \(\rho_m^2\), and the displayed equality.
This is useful when a finite conditional state is handed to an argument; it
does not sample, normalize, or identify its conditional law.

The distinction from `math-l11-gaussian-projection-density` is material:
that skill treats an exact **linear** Gaussian observation and its affine
fiber.  Here the source's event is a tail-conditioned **quadratic** constraint.
The source's conditional angular law is obtained using its tail-density and
renormalized-square-series construction; it is not a uniform-sphere assertion
when the coordinate variances differ.  The checker establishes none of the
tail-density continuity/boundedness/positivity, the existence of the regular
conditional version, edge convergence, cube-integral transfer, Dirichlet-form
closure, recovery sequence, cap estimates, or quench universality.  Those
claims remain available only under the source's stated hypotheses and proof.

## 固定来源

- 物理页 8, 9。Proposition 2.3 SHA-256 `f38734b35e639f883e767d3fa2cfe34a4298d09a81b12df1e48bff465cc8c950`。[Functional universality of critical SK autocorrelations](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Functional-universality-of-critical-SK-autocorrelations-October-5-2026/critical-sk-autocorrelations.pdf)
- 物理页 7, 8, 9。Proposition 2.1 SHA-256 `12d511db42d09b8caeec0651174c81b13ec93d419422031a423344659347a757`。[Universality of critical quench autocorrelations in the Sherrington–Kirkpatrick model](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universality-of-critical-quench-autocorrelations-in-the-Sherrington-Kirkpatrick-model-October-5-2026/main.pdf)
