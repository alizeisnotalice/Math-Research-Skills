# Historical decomposition sources: usable scope

This note records version identity and the narrow, callable distinction between generic chaining and the Bernoulli decomposition theorem.  It is background for routing, not a new active theorem row.

## Talagrand: generic chaining and decomposition

Michel Talagrand, *Upper and Lower Bounds for Stochastic Processes: Decomposition Theorems*, second edition, Ergebnisse der Mathematik 60.  The local object is a 727-page, second-edition-labelled author-hosted 2021 reprint (SHA-256 `2a0c8295e7358095c352ae036760fc9dbdb45e97d1458657de0242fe96ec2555`).  The publisher records the 2014 edition at [DOI 10.1007/978-3-642-54075-2](https://doi.org/10.1007/978-3-642-54075-2) and a 2021 listing at [DOI 10.1007/978-3-030-82595-9](https://doi.org/10.1007/978-3-030-82595-9); this audit does not assert that the local reprint is page-for-page either publisher object.

Use it to orient a proof that has already fixed its increment class and metric/decomposition data.  Generic chaining controls Gaussian/subgaussian increment suprema through the relevant metric functional.  A Bernoulli decomposition is a different statement: it separates an index set so that a coordinatewise $\ell_1$ part and a Gaussian/chaining part are controlled.  It does not turn an arbitrary process into a Gaussian one, identify the required decomposition, or give a deviation inequality without an additional tail theorem.

## Bednorz--Latała: Bernoulli boundedness

Witold Bednorz and Rafał Latała, “On the boundedness of Bernoulli processes,” *Annals of Mathematics* 180(3) (2014), 1167--1203, [DOI 10.4007/annals.2014.180.3.8](https://doi.org/10.4007/annals.2014.180.3.8); preprint route [arXiv:1305.4292](https://arxiv.org/abs/1305.4292).  The local 38-page object is the 2013 preprint, SHA-256 `d86793731168370cf066d4569c7180adf4ef11f5d788a261dd3ab326ee38fb3c`; publication metadata and the published abstract were checked, but theorem/page identity was not claimed from the preprint.

The relevant scope is a canonical Bernoulli process $X_t=\sum_i t_i\varepsilon_i$ on an $\ell_2(I)$ index set (with the source's separability/countability convention for a supremum).  Its boundedness/expected-supremum characterization uses a decomposition into an $\ell_1$-controlled part and a Gaussian-majorizing-measure part.  It is not a substitute for a generic subgaussian-increment theorem, does not certify an arbitrary empirical process, and does not provide finite-level concentration or high-probability tails.

## Vershynin: background only

Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science*.  The local 301-page object calls itself “First Edition, May 20, 2024” (SHA-256 `681b6f3d947f71c023f3d1090e7aa33fd7e302647a6dfb6e69bd272363b6f462`).  The current publisher record is the second edition, [DOI 10.1017/9781009490672](https://doi.org/10.1017/9781009490672), already tracked as P031 in [sources.md](sources.md).  Therefore the historical file supplies terminology/background only: cite and check the edition actually used for any numbered concentration, covering, or chaining statement.
