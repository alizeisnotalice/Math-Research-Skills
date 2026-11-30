# Projection-polar common-corner transport

**Source.** OpenAI, *Near Inclusions of von Neumann Algebras Without Small
Spatial Embeddings*, Lemma 4.2, physical PDF pp. 7--8, fixed preprint
SHA-256
`0e3e4d1bbe2ef13bd40ab9972a1361c3a8da9bd65eaf4f485db18618141bc4a9`,
[official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf).

For supplied orthogonal projections \(E,P\), form

\[
 S=PE+(I-P)(I-E).
\]

The checker accepts finite real-rational inputs only when a supplied rational
\(q<1\) satisfies

\[
qI-(P-E)^2\succeq0.
\]

It verifies the projection identities and the exact finite identities
\(S^*S=I-(P-E)^2\) and \(SE=PS\). The inequality makes \(S^*S\) positive
definite. Its polar unitary \(J=S(S^*S)^{-1/2}\) consequently satisfies
\(JEJ^*=P\). This identifies the two finite corners before the source
compresses its two commuting algebras.

```sh
python3 scripts/certify_projection_polar_transport.py \
  examples/projection-polar-transport-positive.json
python3 scripts/certify_projection_polar_transport.py \
  examples/projection-polar-transport-rejected.json
```

The contract does not construct the source's weak limits, spectral
projections, commuting algebras, compressed operators, or polar unitaries of
those operators. It proves no near-inclusion, spatial-embedding, winding, or
classification conclusion.
