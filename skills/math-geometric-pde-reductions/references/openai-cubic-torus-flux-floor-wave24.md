# Cubic-torus flux floor at the cylinder--slab transition

OpenAI, *The Isoperimetric Conjecture for the Cubic Flat Three-Torus*,
current pinned manuscript, SHA-256
`ce66c455780d2efc19b18a9b767a7453d2e951d55f4b58d5167ec2716b3974c2`.
The local PDF has 30 pages. The checked material is physical pp. 8--9,
13--14, especially Lemmas 4.1, 4.2, and 6.1.

At the source cylinder--slab transition \(V=1/\pi\), Lemma 6.1 gives

\[
 A\geq \lambda h/\pi+\int_0^s\gamma(v)\,dv,
 \qquad \lambda=49/50.
\]

The fixed minorant in (6.1) has \(\gamma\geq\ell=7/25\). Combining it with
\(\pi<22/7\) gives the exact rational consequence

\[
 A\geq {49\over50}{7\over22}h+{7\over25}s.
\]

Run the finite ledger after independently certifying every geometric premise:

` ` `sh
python3 -B scripts/check_cubic_torus_flux_floor.py \
  examples/cubic-torus-flux-floor-valid.json
` ` `

The checker requires certificates for the smooth embedded CMC boundary,
cube-reflection/down-set position, strict coordinate monotonicity, empty top
slices, flux/coarea identities, and the regular-slice minorant. It merely
checks the stated rational consequence. It does not establish any regularity,
symmetry, profile classification, or the cubic-flat-torus isoperimetric theorem.
