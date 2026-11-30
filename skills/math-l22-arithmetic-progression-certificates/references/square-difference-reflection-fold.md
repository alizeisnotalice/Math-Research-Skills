# Finite binary reflection fold

OpenAI, *A power saving for square-difference-free sets*, physical PDF
pp. 19--20, Proposition 4.1 and its finite folding proof. The checked
48-page local PDF has SHA-256
`5a8fe70cdef077a7a73e668e8248e60f8cf535daa53af80f5c9dedb355cb0369`.
[Fixed source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf)

For a reflection cut, the source proves that the cut matrix of its tuple law
is symmetric positive semidefinite. Cauchy--Schwarz compares an assignment
with its two folds. Repeating the finite folds sorts every permutation word,
so the maximum over a finite list of slot functions equals the largest
constant-assignment diagonal. The script instantiates the two-slot case:
an explicit rational Gram factor certifies the cut matrix, and enumeration
of all pairs of supplied functions checks that maximum identity exactly.

The script accepts only the supplied finite kernel. It does not construct the
paper's \(\mu_p\), verify its reflection positivity, recover its fold sequence
for \(V=\Pi^{161}\), establish Lemma 4.3 conductor decay, or prove a
square-difference-free density estimate.
