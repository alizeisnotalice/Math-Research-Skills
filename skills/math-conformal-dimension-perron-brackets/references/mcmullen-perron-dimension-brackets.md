# Perron-root brackets for conformal-dimension calculations

## Verified source scope

Curtis T. McMullen, *Hausdorff Dimension and Conformal Dynamics III: Computation of Dimension*, American Journal of Mathematics 120(4) (1998), 691--721, DOI `10.1353/ajm.1998.0031`. The local Harvard repository copy has a cover sheet that records the 2003 revision. The manuscript has SHA-256 `4d171e6886871c1ba706f4af205e744c2b024f6cfc20ea66ab4dedc45d651991`.

Physical PDF pp. 7--10 define a finite expanding Markov partition, the inverse-derivative transition matrix, and locate the Perron-root enclosure in the proof of Theorem 2.2. The proof uses an invariant density of dimension `delta`, a finite Markov graph, and derivative extrema on every directed block. It does not construct those data for an arbitrary map.

## Certified finite interface

For each directed block `i -> j`, provide strictly positive certified bounds

\[
 S_{ij}\leq |f_i'(x)|^{-1}\leq U_{ij}\quad(x\in P_i\cap f_i^{-1}(P_j)),
\]

and put zero in both matrices on absent edges. If the partition is expanding in the metric used for these weights and supports an invariant density of dimension `delta`, the source proves

\[
 \rho(S^\delta)\leq 1\leq\rho(U^\delta).
\]

The positive roots of `rho(S^s)=1` and `rho(U^s)=1` therefore give rigorous lower and upper bounds for `delta` in the order determined by entrywise monotonicity. Bounds obtained from sample derivatives alone are not certified.

Under a `C^2` expanding partition, refinements shrink at an exponential rate and the source proves convergence of the bracket. The printed high-precision numerical tables are explicitly labelled empirical unless derivative extrema are bounded rigorously.

## Required caller evidence

Supply the finite Markov partition and transition graph; an expansion metric and constant; interval proofs for every derivative bound; and a verified Perron-root/root enclosure. Without all four, this is only a numerical estimate, not a dimension certificate.

## Exact finite Perron-direction helper

`scripts/perron_ratio_bounds.py` applies the elementary Collatz--Wielandt
inequality to a finite nonnegative rational matrix `A` and a strictly positive
rational vector `v`:

\[
 \min_i\frac{(Av)_i}{v_i}\leq\rho(A)\leq
 \max_i\frac{(Av)_i}{v_i}.
\]

Thus a lower ratio bound strictly above one certifies `rho(A)>1`, and an
upper ratio bound strictly below one certifies `rho(A)<1`, without floating
point eigenvalues. Only after the caller has supplied the preceding expanding
Markov and entrywise-powered-weight prerequisites may these strict signs be
combined with Perron-root monotonicity to compare a tested exponent with the
unknown dimension. The helper intentionally does not name or compute such a
dimension.

## Paired matrix intervals

At a fixed test exponent, supply exact rational matrices \(L\) and \(U\)
with \(0\le L\le U\) entrywise, and a positive rational vector \(v\). If
the underlying nonnegative matrix \(A\) satisfies \(L\le A\le U\), then
\(Lv\le Av\le Uv\). The ratio bound for \(A\) yields

\[
 \min_i (Lv)_i/v_i\le \rho(A)\le \max_i (Uv)_i/v_i.
\]

Run the paired calculation from this skill directory.

```sh
python3 scripts/perron_ratio_bounds.py --interval --input examples/powered-weight-interval.json
```

The example brackets the spectral radius between \(5/4\) and \(3/2\).
If the supplied interval encloses the powered lower matrix and the returned
lower bound is above one, the test exponent is below the dimension under
the stated hypotheses. If the interval encloses the powered upper matrix
and the returned upper bound is below one, the test exponent is above
the dimension. Supply derivative enclosures and the expanding Markov
hypotheses separately.

The publication metadata and the later author version can be located separately.
[Journal article](https://doi.org/10.1353/ajm.1998.0031) [Harvard repository copy](https://nrs.harvard.edu/urn-3:HUL.InstRepos:3445973)
