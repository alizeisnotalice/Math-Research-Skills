# Sra riem-xi v2/v3 version and replay boundary

Primary source: Suvrit Sra, *On some positivity properties of the Riemann \(\Xi\) function*.  The archived author-release PDFs checked for this card are v2 (29 October 2026, 27 physical pages, SHA-256 `44ff0a4107a410765d20ef99772c8d2c445813b618807fbc065c258cebf7007a`) and v3 / arXiv:2611.02944v1 (2 November 2026, 53 physical pages, SHA-256 `d3cd19f47a11051eb024ca7f81e9f7c799c1e407ad076a3f3854975873fdcab4`).

## What changed

The v2 abstract states a \(\operatorname{PF}_{256}\) conclusion for \(\Lambda\) only.  Its last physical page says that a source tree, exact selected-index array, component settings, record set, and launch script are in named `code/` and `runs/` directories.  The archived public v2 release checked here contains only `riem-xi-v2.pdf` and its timestamp sidecar, so those claimed files are not independently replayable from that release.

The v3 abstract instead states \(\operatorname{PF}_{k_*}\) for both \(\Theta\) and \(\Lambda\), where \(k_*=1\,810\,540\,931\,075\).  Physical pp. 50 and 53 describe one order-256 matrix component: 270 selected zeros, a 683-piece finite cover, outward ball arithmetic, and lower-triangular dyadic preconditioners.  They do **not** print the selected-index array, the preconditioner matrices, interval outputs, or the accepted cover records.  The checked public v3 directory likewise contains only the PDF and timestamp sidecar.

## Operational rule

Treat these as versioned source assertions, not as a locally replayed v2 or v3 certificate.  A caller wishing to transfer the p. 50 leading-minor step must separately provide the concrete lower-triangular matrix \(L\), its nonzero diagonal certificate, and the already-certified leading determinants of the enclosed derivative matrix.  A generic rational check of the congruence identity is not a replay of either version's numerical certificate.

The separately published v1 `code/` package remains the only Sra `riem-xi` artifact recorded in this skill as actually replayed; it proves only its stated finite \(\operatorname{PF}_{10}\) layer and cannot be promoted to either v2 or v3.
