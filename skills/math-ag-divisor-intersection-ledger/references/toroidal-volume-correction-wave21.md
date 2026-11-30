# Toroidal volume-metric correction coefficient

Source. OpenAI, *Metric descent and rank-preserving contractions*, SHA-256
`35f14f53ac82dc8a58373ec70b2a5b17625b541dc2db8226e7bb60245d6dc4d3`,
physical pp. 3--7, Theorem 2.1 and equation (2.2). [Pinned
PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-descent-and-rank-preserving-contractions-September-26-2026/main.pdf)

On a caller-attested normal integral equidimensional toroidal model, the
coefficient at a base prime `Q` is

\[
a_Q=\max\left\{0,\min_{f(E)=Q}\left(\frac{1+a_E}{e_E}-1\right)\right\}.
\]

Here `e_E` is the pullback multiplicity and `a_E` is the Jacobian order. The
finite checker recomputes every rational coefficient and requires each listed
prime in the positive pullback support to be declared exceptional over the
source model.

```bash
python3 scripts/check_toroidal_volume_correction.py examples/toroidal-volume-correction-positive.json
python3 scripts/check_toroidal_volume_correction.py examples/toroidal-volume-correction-rejected.json
```

The first input has corrections 1 and 0. The second rejects a positive
correction whose supplied pullback prime is not declared exceptional. The
checker does not construct toroidalizations, calculate Jacobian orders, verify
the generic adjoint rank, produce a metric, or prove curvature and integrability
claims.
