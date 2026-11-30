# Finite sampling and common-parameter transfer certificates

Source: OpenAI, *Metric-measure limits of subcritical FK and spanning-tree planar maps*, SHA-256 `1dd659698d3a3fde21299449b3b293406538c97ccf711b334e74cb7dd138e9d0`, physical pp. 8--10, Lemmas 2.1--2.3.

For a finite parameter partition carrying exact rational weights, give two finite pseudometric distance arrays. The labeled correspondence has distortion at most the maximum entrywise difference `e`. Its pushforward coupling preserves the weights, so its Gromov--Hausdorff--Prokhorov bound is `e/2`. Identical labels at distance zero are allowed and represent repeated parameter values.

For a finite weighted pseudometric space, supplied auxiliary centers determine nearest-center cells with ties broken by the earliest center. The observed sample induces empirical cell masses. If the covering radius is `r` and the cell total-variation discrepancy is `T`, moving both measures to the centers and then coupling common mass certifies the route-specific Prokhorov upper bound `2r+T`.

~~~sh
python3 -B scripts/check_finite_measure_transfer.py examples/common-parameter-ghp-positive.json
python3 -B scripts/check_finite_measure_transfer.py examples/empirical-cover-positive.json
python3 -B scripts/check_finite_measure_transfer.py examples/common-parameter-ghp-rejected.json
python3 -B scripts/check_finite_measure_transfer.py examples/empirical-cover-rejected.json
~~~

The first two cases both give a bound of 1/2. The empirical case has radius 1/8 and cell discrepancy 1/4. Both rejection cases claim a bound of 1/3, below the corresponding certificate. A failed claimed bound only says that this particular certificate does not establish it. The checker never proves a limiting GHP statement, conditional iid laws, tightness, full support, or any FK or spanning-tree scaling limit.

## 固定来源

- 物理页 8, 9, 10。Lemmas 2.1--2.3, especially equations (2.2)--(2.4) and the common-parameter correspondence. SHA-256 `1dd659698d3a3fde21299449b3b293406538c97ccf711b334e74cb7dd138e9d0`。[Metric-measure limits of subcritical FK and spanning-tree planar maps](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/main.pdf)
