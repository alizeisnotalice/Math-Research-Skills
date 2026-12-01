# Adaptive orbit-superlevel volume enclosure

Use `scripts/enclose_axial_orbit_superlevel_volume.py` for a finite mixture of rotational source orbits in \(\mathbb R^k\times\mathbb R^m\). It partitions an axial box times a radial interval into blocks, and labels each block only after calling the existing receiver certificates:

- **inside**: the Wave 35 lower certificate supplies a fixed witness and proves the strict condition \(L^2>\tau^2s^d\) on the entire block;
- **outside**: the Wave 36 all-radius upper certificate proves the closed block has height at most the level, with equality allowed;
- **unresolved**: neither proof has succeeded before `max_leaf_blocks` is reached.

The reported lower and upper volumes therefore remain valid with a finite budget. Shared block faces have zero receiver volume; interiors are the disjoint partition units.

## Input and scope

Use JSON integers for dimensions and budgets. Use integers or rational strings for exact geometric data. In addition to dimensions, `atoms`, `tau`, witness squared radii, an all-radius cutoff, upper mesh parameters, and `max_leaf_blocks`, choose exactly one scope:

- `whole_space_radius_bound`: a positive rational \(R\) satisfying \(\tau R^d\geq\mu(\mathbb R^d)\). The script constructs the closed box
  \[
  [\min_j y_j-R,\max_j y_j+R]\times[0,\max_i\rho_i+R].
  \]
  A strict superlevel witness has radius less than \(R\) and contains a source point. The receiver therefore lies in this box, which suffices to certify a whole-space interval.
- `domain`: an explicit block. The output concerns only its intersection with the superlevel set, even if the partition happens to be complete.

The separate `radius_squared_cutoff` must obey \(\mu(\mathbb R^d)^2\leq\tau^2S^d\), as required by the upper checker tail. The outer radius bound and the upper cutoff are intentionally independent.

## Reading the receipt

`superlevel_volume_interval_divided_by_omega_m` is \([V_{\rm in},V_{\rm in}+V_{\rm unresolved}]\), in polar receiver coordinates. Multiply by \(\omega_m\) for Euclidean volume. `normalized_weak_quotient_bounds` presents
\[
 \frac{\tau}{\omega_d}\frac{|E|}{\mu(\mathbb R^d)}
\]
as a rational factor times a nonpositive power of \(\pi\), together with a directed rational bracket. This is a finite-mixture result, not a uniform weak-type theorem.

Only `whole_space_superlevel_volume_certified: true` authorizes calling the interval a whole-space volume. This flag is true as soon as the rational outer-containment proof is present, including a finite-width interval at an unresolved budget. `whole_space_superlevel_volume_exact: true` additionally requires zero unresolved volume. The tool puts blocks for which neither classification succeeds in `unresolved_receipts`.

The included `one-point` example is a point mass in \(\mathbb R^3\): at \(\tau=1\) its strict superlevel ball has scaled volume one. The `one-point-tau-eighth` variant has \(\tau=1/8\), radius two, and scaled volume eight. Finite adaptive outputs are honest enclosures containing those exact values; they do not force an equality claim. The `mixture` example exercises a nontrivial two-orbit input and receipt arrays.

`boundary` is a domain-only strict-level check: for a one-dimensional point mass at \(\tau=1\), the closed radial block \([1,2]\) is outside. Its left endpoint has equality, and is correctly handled by the non-strict upper certificate rather than the strict inside certificate.

From the skill directory, run the tighter three-dimensional point-mass example.

```sh
python3 -B scripts/enclose_axial_orbit_superlevel_volume.py --input examples/axial-orbit-superlevel-volume-one-point-tight.json
```

At unit mass and \(\tau=1\), it certifies the scaled-volume interval \([35078178665375/35184372088832,1]\).
