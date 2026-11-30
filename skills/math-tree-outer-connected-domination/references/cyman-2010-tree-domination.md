# Cyman's tree lower bound

Joanna Cyman, *Total outer-connected domination in trees*, Discussiones Mathematicae Graph Theory 30 (2010), 377–383, [DOI 10.7151/dmgt.1500](https://doi.org/10.7151/dmgt.1500). The publisher-hosted article is available through [DMGT](https://pldml.icm.edu.pl/pldml/element/bwmeta1.element.bwnjournal-article-doi-10_7151_dmgt_1500/c/dmgt.1500.pdf).

The local published PDF has SHA-256 `50de7d62a0921f7d534069a65de479e0e997c4dd43d355583b9975e79e1caf04`. Physical PDF page 2, printed page 378, defines a total outer-connected dominating set `D` by total domination and connectedness of the induced graph on `V(G)\D`. The same printed page explicitly says the whole vertex set is such a set for every graph without isolates. The checker therefore accepts the empty complement.

Theorem 1 on physical PDF page 2, printed page 378, states that every tree of order `n >= 2` has `gamma_tc(T) >= ceil(2n/3)`. The script independently verifies only its reported finite witness and this inequality. The paper's later construction and exact characterization of extremal trees use Lemmas 3–10 on printed pages 379–383 and are outside the program's interface.
