# Finite region-stabilization ledger

Bhattacharjee and Molchanov formulate the Poisson score method through a
configuration-dependent region \(R_s(x,\mu)\). The region decreases when the
configuration is enlarged and the score is determined by its restriction to
that region. These are Conditions (A1.2) and (A1.4) on physical page 4. The
same setup uses their interval-consistency condition (2.1) on physical page 4.

The checker in scripts/certify_finite_region_stabilization.py checks a bounded,
finite counting-measure table. The table is complete for every vector in
\(\{0,\ldots,m\}^n\). For each active marked point it verifies self-inclusion,
decreasing regions, equality with the score after restriction, the one-point
outside-region support check available in this bounded model, and (2.1).

The checker proves only those finite table identities. It does not establish
measurability, a Poisson intensity model, the exponential tail (2.4), the
\(L^{4+p}\) condition (A2), a variance lower bound, or either Gaussian
approximation bound in Theorem 2.1.

Source checked against the local published PDF with SHA-256
1569625f6e139c20f85151d22ad08dcffc778f458e4f8d33056efa4d5275577c,
physical pages 1 and 4--6. The paper is Electronic Journal of Probability 27
(2022), article 111, DOI
[10.1214/22-EJP832](https://doi.org/10.1214/22-EJP832).
