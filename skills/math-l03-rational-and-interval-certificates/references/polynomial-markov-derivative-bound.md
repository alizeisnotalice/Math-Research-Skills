# Markov brothers' polynomial derivative certificate

Use `scripts/check_polynomial_markov_derivative.py` only for an algebraic
polynomial with an **external, global** certificate that
\(\sup_{x\in[a,b]}|p(x)|\le M\).  It performs all arithmetic in exact rational
arithmetic, differentiates the supplied polynomial exactly, and calculates the
conditional bound

\[
 \sup_{x\in[a,b]}|p^{(k)}(x)|\le
 \left(\frac{2}{b-a}\right)^k
 \frac{n^2(n^2-1^2)\cdots(n^2-(k-1)^2)}{1\cdot3\cdots(2k-1)}M,
\]

for \(p\in\mathcal P_n\) and \(0\le k\le n\); the empty product gives the
constant \(1\) for \(k=0\).  The checker does **not** establish the supplied
uniform-norm premise.  Its required `uniform_norm_certificate` is deliberately
an external contract, rather than a finite sampling claim.

This is the Markov brothers' polynomial derivative inequality, not the
probabilistic Markov inequality \(\Pr(X\ge t)\le \mathbb E[X]/t\).  Moments,
probability-tail certificates, Markov-chain properties, arbitrary sample grids,
and non-polynomial functions are outside scope.  The checker rejects a declared
probability certificate and rejects a polynomial whose exact degree exceeds `n`.

## Inputs and output

Provide exact integer or rational-string coefficients in descending order,
positive integer `degree_bound`, `derivative_order` between zero and that
bound, a finite ordered rational interval, and a nonnegative rational uniform
bound.  The certificate object must have `kind: "external"`, a nonempty
assertion, and a nonempty source reference.  An optional exact
`evaluation_point` is differentiated and evaluated exactly; an inconsistent
external premise is rejected, but a passing run remains conditional on the
external norm certificate.

```sh
python3 scripts/check_polynomial_markov_derivative.py \
  examples/polynomial-markov-derivative-t3.json
python3 scripts/check_polynomial_markov_derivative.py \
  examples/polynomial-markov-derivative-affine-t3.json
```

The first fixture has \(p=T_3\), `n=3`, `k=1`, and returns the sharp bound
\(9\) with \(T_3'(1)=9\).  The second puts \(T_3((x-4)/2)\) on `[2,6]` and
returns the sharp scaled value \(9/2\) at `6`.

As a constant guard, do not replace the first-derivative factor \(n^2\) by
\(n\): \(T_2'(1)=4\), whereas \(n=2\).  The two rejected fixtures separately
test an understated degree and an attempted substitution of a probability
Markov certificate for the required deterministic uniform-norm premise.

## Source and verification

Aleksei Shadrin, *Twelve Proofs of the Markov Inequality*, in *Approximation
Theory: A Volume Dedicated to Borislav Bojanov*, Marin Drinov, Sofia, 2004,
pp. 233--298, states the normalized result on its opening pages: for
\(p\in\mathcal P_n\), \(\|p^{(k)}\|_{[-1,1]}\le
\|T_n^{(k)}\|\|p\|_{[-1,1]}\), with the displayed sharp constant.  The
author's [published-paper listing](https://www.damtp.cam.ac.uk/user/na/people/Alexei/list1.html)
and its [author-hosted PDF](https://www.damtp.cam.ac.uk/user/na/people/Alexei/papers/markov.pdf)
were checked.  The local 63-page copy used for this distillation has SHA-256
`b2826f8fd831e1f9981f69825b49df1c47b314df28ef1841b46238c2103da478`.

The source is a published chapter, not an arXiv dependency.  Its introductory
survey discusses proof attempts of differing status, so this component ports
only the stated classical theorem and its affine rescaling, not every proof
route or any weighted/majorant extension.
