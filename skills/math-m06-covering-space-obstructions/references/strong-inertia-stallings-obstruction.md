# Finite strong-inertia obstruction from Stallings core graphs

Source: OpenAI, *Baumslag--Solitar-free one-relator groups are hyperbolic*,
SHA-256 `b57883368214111506c2a050d54f486630c66b36ec467fe9cf746ed133557b93`,
physical pp. 8--10, Definition 2.6, Corollary 2.7, Theorem 3.1, and Lemma
3.3. The checked local source is fixed to OpenAI `math` commit
`3344da59991ed94f9ba711217b29c1d760badfa6`.

For a finite-rank free ambient group `P=F(alphabet)`, encode finitely generated
subgroups `E,S <= P` by connected, folded, core Stallings graphs over the rose
on `alphabet`. The connected components of their fibre product are the finite
double-coset ledger. A component with `v` vertices and `e` unoriented labelled
edges has intersection rank `e-v+1`; its contribution is
`max(e-v,0)`. Consequently

\[
  \sum_{SpE\in S\backslash P/E}\bar r(E\cap p^{-1}Sp)
  \leq \bar r(S)
\]

is an exact finite comparison for this particular `S`. The script computes that
comparison using integer graph counts. A failure is therefore a certificate that
`E` is not strongly inert and cannot satisfy premise (3.1) of the source
restricted HNN theorem. Passing is not a proof of strong inertia, whose
quantifier ranges over every finitely generated `S`.

```bash
python3 scripts/check_strong_inertia_witness.py examples/strong-inertia-positive.json
python3 scripts/check_strong_inertia_witness.py examples/strong-inertia-negative.json
```

The positive example has `E=S=F(a,b)` and gives `1 <= 1`. The negative one
uses the index-two parity cover for both graphs. Its fibre product has two
rank-three components, so its ledger is `4 > 2`; it decisively rejects strong
inertia.

This checks the free-group premise only. It neither establishes the source
HNN presentation, the embeddings of `A,B` in a torsion-free hyperbolic `H`,
the required quasiconvexity and intersection hypotheses, absence of
`BS(m,n)`, nor the annular-flaring/asymptotic conclusion. Those are separate
group-theoretic and asymptotic premises.
