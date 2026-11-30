# Inserted Gram costs and common-support averaging

Source. *Annular variation of the triangular Hilbert transform at the symmetric
point* (OpenAI, 5 October 2026), SHA-256
`f5857c58037fa5289f2f9fe1fe4421af11df8d9fa9b2914ba041469f1195ea31`,
physical pp. 7--9, Lemmas 3.1--3.4. Pinned source:
<https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf>.

For a finite-dimensional complex Hilbert-space map \(R:E\to F\) and a
Hermitian output-side map \(L\), the source uses the positive Gram
\(P=R^*R\) and the inserted Hermitian direction \(K=R^*LR\). Lemma 3.3
states that \(K\) is supported on \(P\) and
\[
 b_{R^*R}(R^*LR)\le\tfrac34\lVert L\rVert_{op}^2
 \operatorname{tr}((R^*R)^{3/2}).
\]
The finite checker tests a noncommuting two-singular-value instance exactly.

Lemma 3.4 gives the common-support probability-average inequality for
\(T_\omega\) and supported \(K_\omega\). It requires every positive
semidefinite \(T_\omega\) to have exactly the same support. The source uses
this condition to average Gaussian windows. The present skill accepts only a
caller-supplied finite family or a separately established integral reduction.
The triangular Hilbert-transform variation theorem, its heat-flow estimates,
and its limiting argument remain source-level results.
