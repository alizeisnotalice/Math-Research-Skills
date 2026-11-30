# Finite pair-effect elimination ledger

Scoped reference. *Polynomial PEPS approximation of gapped square-grid ground
states* (OpenAI, 24 Sep 2026), SHA-256
`0b55ba0b87ad04680d7ec5be5873deb20b20060dfd84193edc10dfa939a7e756`,
physical pp. 26–28, Lemma 5.1 and its proof. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf).

For a fixed finite contraction gate
\(G=\sum_\xi c_\xi M_\xi\), if every monomial has at most \(r\)
normalized pair effects, the lemma constructs \(\widetilde G_m\) and a common
normalized garbage vector \(\Gamma_m\), subject to the stated contraction and
normalized-pair premises, with
\[
 \lVert\widetilde G_m-G\otimes|\Gamma_m\rangle\rVert
 \le {r\over\sqrt m}\sum_\xi |c_\xi|.
\]
Its expansion has at most \(K m^r\) monomials and the same coefficient
\(\ell^1\)-sum. The accompanying script requires \(m\) to be a square so this
bound is an exact rational ledger.

This is not a construction of the required contractions or pair states, and
does not prove the distributed density-compression theorem, a PEPS
approximation, a spectral gap, or an area law.
