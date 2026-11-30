# Finite clipping in a Daugavet L1 subspace

**Status:** finite component installed. The full asymptotic-modulus theorem
remains conditional on its Banach-space hypotheses.

**Pinned original:** *Exact asymptotic moduli in a Daugavet subspace of L1*, SHA-256 `92b3cc3a790bb7fe171866f3e185a5416409cdb56689c890cc53f1fa9b27a903`, [official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-asymptotic-moduli-in-a-Daugavet-subspace-of-L1-September-27-2026/manuscript.pdf), physical pp. 2–4, 6–7, Theorem 1.1 and its clipping construction.

Required hypotheses are a subspace `E` of `L1`, precompactness in measure of its unit ball as used in the source, and its Daugavet slice property. For an epsilon-net `b_i` of the compact set, put `sigma_i=sgn(b_i)` and take the intersection `F` of the associated kernels. The source's finite gate gives, for `y` in the unit sphere of `F`, `||C(y)||_1 <= 1/2+epsilon`, yielding `H_E(x,t)>=t/2`. Each net, sign functional, and compactness claim must be supplied explicitly.

`scripts/check_daugavet_finite_clip.py` replays one atomic, rational instance
of this gate. It checks the norm-one centre and direction, the exact
pointwise clip, strict epsilon proximity to a supplied net point, and the
associated sign-functional kernel. It reports the source lower bound and the
actual averaged `L1` increment for that direction.

```sh
python3 -B scripts/check_daugavet_finite_clip.py \
  --input examples/daugavet-finite-clip-positive.json
```

This script does not establish that the supplied point comes from a finite
net of `C(B_E)`. It therefore cannot establish measure precompactness, a
common finite-codimensional subspace for all directions, the Daugavet
property, or the theorem's global formulas.
