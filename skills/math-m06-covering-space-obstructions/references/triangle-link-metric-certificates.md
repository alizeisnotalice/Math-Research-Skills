# Finite triangle-link metric certificates

Source: OpenAI, *A torsion-free hyperbolic group that is not residually
finite*, SHA-256
`8c67817e29f63b66daf5697bb4bab7913ee7d65c5f656e6be54a6a2e856705f9`,
physical pp. 4--6, Theorem 2.1 and Lemma 2.3. [Pinned
PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/a-torsion-free-hyperbolic-group-that-is-not-residually-finite-September-23-2026/paper.pdf).

For an already specified connected finite Euclidean triangle complex, record each
angular vertex link as a finite weighted multigraph. Edge weights are supplied as
positive rational multiples of pi. A cyclically reduced closed link walk has
length greater than `2*pi` precisely when the shortest graph cycle has that
property. The shortest cycle can be checked by deleting each edge in turn and
adding its weight to the exact shortest path between its endpoints. A loop is
itself a cycle. Parallel edges are treated as distinct edges.

`scripts/check_triangle_link_certificate.py` implements that finite check and
also checks any supplied cyclic turns. A turn has the required hypothesis when
the exact link distance between its two germs is at least `pi`, including
infinite distance across different components.

```bash
python3 scripts/check_triangle_link_certificate.py \
  examples/triangle-link-certificate-positive.json
python3 scripts/check_triangle_link_certificate.py \
  examples/triangle-link-certificate-negative.json
```

The positive fixture has shortest link lengths `12/5*pi` and `3*pi`, with a
turn distance `pi`. The negative fixture has a `9/5*pi` link triangle and is
rejected. The script validates the finite metric data supplied to it. It does
not establish that those links arise from a Euclidean triangle complex, that the
complex is connected, or any rank, residual-finiteness, or group-presentation
claim. Given those independently verified geometric hypotheses, Theorem 2.1
gives torsion-freeness and word-hyperbolicity, while its turn clause proves only
the stated closed edge path is non-nullhomotopic.
