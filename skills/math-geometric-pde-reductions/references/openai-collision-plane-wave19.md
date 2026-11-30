# Exact hard-sphere collision kinematics

The two current manuscripts use the same diameter-sphere identity in
Lemma 3.1 and formula (3.1). The local originals are identified by
SHA-256.

| Manuscript | SHA-256 | Locators |
| --- | --- | --- |
| Nonuniqueness for the periodic hard-sphere Boltzmann equation | `9cf0253f6b105302000bb4fd09b7d579cab61b4f7e131b757a768d97b168fc4e` | Physical p. 9, Lemma 3.1 and (3.2) |
| Nonuniqueness with local conservation for the hard-sphere Boltzmann equation | `640850bc08703544037791cecd9d71f11d558b8333d7f990abbe3a604d805489` | Physical p. 8, Lemma 3.1, and p. 13, incoming-speed split in Lemma 3.7 |

Given incoming \(p,\xi\in\mathbb R^3\), set \(w=p+\xi-v\) for a supplied
outgoing \(v\). Write \(F(v)=(v-p)\cdot(\xi-v)\). Conservation of kinetic
energy is equivalent to \(F(v)=0\), by
\[
 |v|^2+|w|^2-|p|^2-|\xi|^2=-2F(v).
\]
The zero locus has center \((p+\xi)/2\) and squared radius
\(|p-\xi|^2/4\). On it, \(|\nabla F(v)|^2=|p-\xi|^2\).
At fixed \(p,v\) with \(p\ne v\), the equation is affine in \(\xi\)
with nonzero normal \(v-p\). With a nonzero supplied normal \(n\), the
script also reflects \(p-\xi\) across \(n^\perp\) before forming \(v\).

The normalized delta integral in the manuscripts additionally uses the
incoming angular measure and a coarea change of variables. Keep those
premises when moving from pointwise kinematics to collision integrals. Coincident
incoming velocities have zero collision rate. For the grazing case \(p=v\),
the displayed plane in \(\xi\) has zero normal. The speed split used in
Lemma 3.7 follows on the collision sphere from
\(|v|^2\le |p|^2+|\xi|^2\le 4\max(|p|^2,|\xi|^2)\).

```sh
python3 scripts/check_collision_plane_geometry.py examples/collision-plane-reflected.json
python3 scripts/check_collision_plane_geometry.py examples/collision-plane-rejected.json
```

The exact example gives \(v=(1,-1,-2)\), radius squared \(8\) and
incoming and outgoing energy \(20\). The second candidate has residual \(8\)
and exits 1. Use this check for a supplied rational collision or normal.
Use the kernel formula, integrability and velocity hypotheses separately
for any gain bound.

[周期稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf) · [局部守恒稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf)
