# Exact torus Voronoi-incidence substep

Source: *Triangular minimality for planar Coulomb renormalized energy*, OpenAI
preprint, 2026-09-23, PDF SHA-256
`6f640e977aed5d3b876e6a275a85c8549575051fb21181fb3159fba8596fcc4a`.
The local archived file was rehashed before this extraction.  [Fixed
PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf).

## Extracted finite exact statement

PDF pp. 14--15, Lemma 4.1: for the periodic lift of (n) separated distinct
points on the square torus, use maximal positive-length Voronoi edges.  The quotient
cell decomposition has (F=n) faces.  With (V) vertices and (E) edges, torus Euler
characteristic and the vertex-degree count give
\[
V-E+n=0,\qquad3V\le2E.
\]
Hence (E\le3n).  Every edge has two face incidences, so the number of sectors is
(M_0=2E\le6n).  The source expressly allows loops, a face on both sides of an edge,
recurrent neighbours, repeated boundary vertices, and nongeneric vertices of degree above
three; the ledger therefore contains incidence occurrences, rather than assuming a simple
embedded polygon graph.

`../scripts/check_voronoi_torus_count.py` verifies this finite integer implication for a
ledger supplied by some separate geometric construction.  All arithmetic in the checker is
integer arithmetic.

## Boundary of the extraction

The source first obtains the required periodic Voronoi geometry from a *separated
minimizer* (pp. 12--15), and later combines this count with a glued dual-potential identity
and certified scalar sector inequalities (pp. 17--20, 32--42).  The checker verifies none
of those analytical inputs.  In particular it neither produces a planar configuration nor
proves global triangular minimality, uniqueness, or defect exclusion.
