# Finite two-through-band occupation gate

`scripts/fk_two_through_band_certificate.py` checks the deterministic
postcondition used after the source's successful outward conditional coupling.
Supply a complete matching of ports on the two rims of a finite annular band,
and one or more complete matchings for the interior rim.  The checker accepts
only when the band has exactly two inner-to-outer arcs, every listed interior
completion pairs the same two outer ends, and both the microscopic segment and
disk starts contact the same two transmitted (one primal and one dual) regions.

```bash
python3 scripts/fk_two_through_band_certificate.py examples/fk_two_through_band.json
python3 scripts/fk_two_through_band_certificate.py examples/fk_two_through_band_rejected.json
```

The first input checks two distinct interior completions and returns the forced
outer pair.  The second has four through arcs and is rejected.  This is useful
as a finite gate before asserting that an *already constructed* common
exterior gives the same distinguished-strand hit verdict for a segment and a
disk.  It is an exact pairing calculation, not a simulation or a test of an
asymptotic estimate.

## Source fit and limits

In *Natural Occupation Measures for Critical Square-Lattice FK Interfaces*:

- Physical p. 2 distinguishes full medial-edge traversals (which do not
  recur) from medial vertices (which may be visited twice); physical p. 52
  turns that fact into the exact edge indicator used for occupation.
- Physical pp. 40--41 define the three starts and Proposition 6.2.  Its input
  is a **single** ambient critical FK law on the full tile lattice through the
  target cut and a fixed-ratio bulk collar; imposed wires/identifications and
  any common nonnegative integrable reweighting lie beyond that collar.  Both
  conditioned starts must lie in a disk of radius `s <= R/C`.
- Physical pp. 45--47 build predictable geometric trials, dominate a common
  central-band submeasure only after averaged conditional goodness, and then
  couple the conditional kernels.  The common band has exactly two through
  arcs, so its outer pairing is independent of the earlier interior; only then
  do they redraw the two interiors separately and sample one common exterior.
  The stated failure probability is `C (s/R)^c`.
- Physical pp. 52--57 use that source coupling inside a second-moment
  replacement and take limits in the order `n -> infinity`, then `epsilon ->
  0`; trace convergence alone is not occupation-measure convergence.

Consequently a passing finite matching certificate does **not** construct a
reference band, prove its scale-uniform positive probability, establish FK
localization or arm separation, justify conditioning on either two-arm event,
prove the common-part domination or redraw, bound coupling failure, or imply a
discrete or SLE occupation law.  In particular, a generic finite stopping time
is not a source trial unless it has the paper's predictable filtration and all
of the displayed collar hypotheses.

## Fixed local original

- [Natural Occupation Measures for Critical Square-Lattice FK Interfaces](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Natural-Occupation-Measures-for-Critical-Square-Lattice-FK-Interfaces-October-5-2026/natural-occupation-measures-critical-square-lattice-fk-interfaces.pdf), SHA-256 `d0fd0c30ada6a1f0d1548054d84aa89cda9cfab54672020e2675302ba548c376`; physical pp. 2, 40--47, 52--57.
