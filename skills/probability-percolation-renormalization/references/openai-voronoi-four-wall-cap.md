# Exact four-wall cap identity certificate

Use `scripts/check_voronoi_four_wall_cap.py` only after extracting a complete
four-switch wall trace from a site triangulation annulus.  The trace records
which of the four inner wall ends reach the outer cycle and, when all four do,
their cyclic outer order.  The checker verifies the finite combinatorial core
of Lemma 3.1: for alternating prescribed boundary runs,
`H_black_cap - H_white_cap = 1` exactly when all four walls transmit; otherwise
the cap choice has no visible effect, so the difference is zero.

```sh
python3 scripts/check_voronoi_four_wall_cap.py examples/voronoi-four-wall-cap-positive.json
python3 scripts/check_voronoi_four_wall_cap.py examples/voronoi-four-wall-cap-rejected.json
```

The trace is a certificate, not an exploration algorithm.  It does not infer
walls from Voronoi cells, certify that a proposed annulus is a triangulation,
or establish the four-interface event probability.  In particular, it supplies
neither screened-arm estimates, Cardy/SLE convergence, quasi-multiplicativity,
nor the message contraction that the paper uses after this deterministic
identity.

## Fixed local original

[A Pivotal Amplitude for Voronoi Percolation from Cardy's Formula](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Pivotal-Amplitude-for-Voronoi-Percolation-from-Cardys-Formula-October-5-2026/voronoi-pivotal-amplitude.pdf), SHA-256 `50c54704fe210d89ed392432d8b3e61c9d950c6a1d6dd171169362a41ce5d305`; physical pp. 7--8, Lemma 3.1 and its proof.  The local PDF was rehashed before extraction.  The source assumes a site triangulation, simple boundary cycles with four alternating prescribed runs, and independent fair colors only for the remaining annulus sites.  It permits winding and does not prescribe a numbered inner-to-outer pairing.
