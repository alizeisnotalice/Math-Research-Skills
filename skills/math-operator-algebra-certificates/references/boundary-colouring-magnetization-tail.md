# Boundary-colouring finite magnetization tail

OpenAI, *Spontaneous magnetization in the quantum Heisenberg ferromagnet*,
SHA-256 `8c9083e5eb7a9d6f877ef0695ec48ccbebb02c53d06b6e4af2719e24a3fdf70b`,
54 physical pages, especially pp. 46--47, Lemma 8.1 and its proof.
[Pinned source](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf).

For a finite \(d\)-dimensional box with \(B=|\partial\Lambda|\) boundary
sites and \(\ell\) slots per site, the proof bounds the expected number
\(n_0\) of boundary-meeting cycles by

\[
 \mathbb E n_0\leq(\ell+4d\beta\ell^2)B.
\]

If \(G\) colors every such cycle up, the source's conditional independent
fair-colour statement and Jensen's inequality give

\[
 \Pr(G)\geq2^{-(\ell+4d\beta\ell^2)B}.
\]

Write \(S=\ell/2\). Given the source's supplied uniform pin estimate and its
resulting conditional mean lower bound

\[
 \mathbb E[M/|\Lambda|\mid G]\geq S(1-p),\qquad 0\leq p<1/4,
\]

the elementary bound \(M/|\Lambda|\leq S\) yields
\(\Pr(M/|\Lambda|\geq S/2\mid G)\geq1-2p\). Thus the free Gibbs spectral
law has the finite tail lower bound

\[
 \mu([S|\Lambda|/2,\infty))\geq2^{-((\ell+4d\beta\ell^2)B+1)}.
\]

`scripts/check_boundary_magnetization_tail.py` checks only this exact
arithmetic ledger. It does not construct the loop representation, prove the
pin estimate, establish KMS limits, or prove spontaneous magnetization.
