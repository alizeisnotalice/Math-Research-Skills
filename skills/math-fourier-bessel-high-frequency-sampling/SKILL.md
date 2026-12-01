---
name: math-fourier-bessel-high-frequency-sampling
description: Certify periodic observation-set density for the high-frequency Fourier–Bessel sampling theorem. Use only with an independently proved Fourier–Bessel unit-band support condition.
---

# Fourier–Bessel high-frequency sampling

For a periodic observation set on \(\mathbb R_+\), run
`scripts/certify_periodic_unit_density.py --input INPUT.json`. It proves the unit-window
Lebesgue-density condition by exact rational arithmetic and records the positive
weighted-density implication for the supplied rational \(\alpha>-1/2\).

The source theorem applies to \(f\in L^2_\alpha(\mathbb R_+)\) with independently
proved \(\operatorname{supp}\mathcal F_\alpha f\subset[R,R+1]\). The script checks
only the declared band shape. It cannot verify transform support from samples, compute
the theorem constant, or determine its sufficiently-large-frequency threshold.

For a finite union of unit bands, require additionally
\(\alpha-1/2\in\mathbb N_0\), retain the supplied number of bands, and use the
separate theorem gate in [the source note](references/jaye-sethi-high-frequency-sampling.md).
