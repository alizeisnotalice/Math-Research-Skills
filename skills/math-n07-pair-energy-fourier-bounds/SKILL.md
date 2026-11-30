---
name: math-n07-pair-energy-fourier-bounds
description: Derive lower bounds for planar pair energies from Fourier-positive Schwartz minorants and transfer all Gaussian bounds to nonnegative completely monotone potentials. Use for locally finite configurations with centered disk density, including singular potentials and extended energies.
---

# N07 · Fourier pair-energy lower bounds

Use this skill when a planar locally finite configuration has centered disk density one and the task is to turn a Fourier-positive minorant into an ordered-pair energy lower bound. It also transfers a family of Gaussian bounds to every nonnegative completely monotone potential of squared distance.

1. Fix the Fourier convention \(\widehat f(\xi)=\int_{\mathbb R^2}f(x)e^{-2\pi i x\cdot\xi}\,dx\). Let \(C_R=C\cap B_R\), \(N_R=\#C_R\), and verify \(N_R/(\pi R^2)\to1\).
2. For the Fourier step, require a real even Schwartz function \(f\) with \(\widehat f\ge0\). Read [the density-only Fourier bound](references/density-and-mixtures.md#density-only-fourier-bound) before applying it. The result is an off-diagonal lower bound \(\widehat f(0)-f(0)\).
3. To compare with an interaction \(\Phi\), establish \(\Phi(x)\ge f(x)\) for every \(x\ne0\). A pointwise minorant is needed. Fourier nonnegativity alone supplies no pair-energy comparison.
4. To pass from Gaussian bounds to a smooth nonnegative completely monotone \(g\), read [the shifted mixture transfer](references/density-and-mixtures.md#shifted-positive-mixtures). Keep every finite-radius energy sum nonnegative, shift first by \(\varepsilon>0\), and only then use Fatou and Tonelli.

The density hypothesis concerns the centered disks used in the energy definition. It gives no estimate in translated disks or in smaller disks. This skill proves an inequality for the lower energy per particle and does not characterize equality cases, construct the Fourier minorant, or establish a Coulomb, Riesz, or jellium theorem.

The lattice-specific constructions in the cited OpenAI preprints are evidence for particular Gaussian minorants. Their interval certificates, atomic columns, and full interpolation systems require their own source data and are outside this generic entry.

## Finite torus Voronoi-incidence ledger (OpenAI source)

Before using a sector lower bound in a periodic Coulomb comparison, separately certify
the finite combinatorial input.  For a periodic Voronoi cell decomposition with (F=n)
faces, (V) vertices, and (E) maximal positive-length edges, Lemma 4.1 of the cited
preprint uses
\[
 V-E+n=0,\qquad 3V\leq 2E,\qquad M_0=2E,
\]
to obtain (M_0\leq6n).  `scripts/check_voronoi_torus_count.py` checks this integer
ledger, including an optional supplied list of vertex degrees and a supplied face--edge
incidence total.  It is useful after the quotient geometry has already been constructed:

```sh
python3 scripts/check_voronoi_torus_count.py examples/torus-count-positive.json
```

The program does **not** construct a Voronoi diagram, prove that its edges have positive
length, establish separation, verify any scalar sector inequality, build the glued dual
potential, or compare renormalized Coulomb energies.  In particular, a passing finite
ledger is not evidence by itself for planar triangular minimality.

Read [the source record and hypothesis boundary](references/openai-coulomb-voronoi-count.md)
before using this substep.
