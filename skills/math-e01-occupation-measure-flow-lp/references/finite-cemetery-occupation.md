# Finite cemetery occupation certificates

This add-on is deliberately narrow. It accepts a finite transient state set,
one absorbing cemetery, exact rational transition probabilities, an initial
probability law, and a supplied finite list of stationary policies. It
certifies a policy only when every state reachable through a positive
policy-transition edge has a finite positive-probability path to the cemetery.
For a finite chain, this rules out a reachable non-cemetery closed class and
therefore makes the pre-cemetery occupation finite.

For each accepted policy it forms the substochastic transient matrix
\(Q_\pi\), solves
\[
  (I-Q_\pi^\mathsf T)x=\mu,\qquad
  \eta(s,a)=x(s)\pi(a\mid s)
\]
using exact rational Gaussian elimination, and checks both per-state flow
balances and unit cemetery absorption. A requested mixture is checked as an
exact convex average of the occupations of the supplied, separately proper
policies. It is not silently identified with the occupation measure of a
stationary randomized policy.

Run the checker on a JSON input:

    python3 scripts/certify_finite_cemetery_occupation.py --input examples/finite-cemetery-proper.json

The deliberately improper fixture must return exit code 1 and report
improper-reachable-class:

    python3 scripts/certify_finite_cemetery_occupation.py --input examples/finite-cemetery-improper.json

## Source and non-transfer boundary

The local source is Alexey Piunovskiy and Yi Zhang, *Extreme occupation
measures in Markov decision processes with a cemetery*, arXiv:2307.03158v1
(submitted 2023-07-06), local archive entry E1999, SHA-256
31afba7e98fa0ddc1d068fc56dedf63a5b2d3dc9b8f873f2dc7eb67db281ac3f.
The primary record currently exposes only v1 and an arXiv-issued DataCite DOI
for this preprint: <https://arxiv.org/abs/2307.03158>. This component adopts
only the elementary finite-chain specialization above, whose algebra is
implemented and checked independently here.

The paper's Borel-space extreme-point result and its constrained optimization
statement have materially broader hypotheses, including finite occupation
measures in a Borel MDP and conditions concerning strategies with infinite
occupation. This finite checker does **not** assert Borel-space extremality,
deterministic-policy representation, optimization, or any \(J+1\) mixture
bound.
