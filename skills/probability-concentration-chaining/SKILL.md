---
name: probability-concentration-chaining
description: Select scoped concentration, deviation, chaining, anti-concentration, and certificate methods after matching the probability model, tail regime, and exact parameters.
---

# Concentration, large deviations, and chaining

Use this skill to bound a random variable or process only after fixing its law, event, target scale, and permitted source interface. It does not turn a tail estimate into a small-ball estimate, a finite calculation into a uniform theorem, or a source card into blanket approval of its paper.

## Start with five gates

1. **Object and regime.** State a scalar/sum, matrix, martingale, process supremum, empirical statistic, finite law, or Poisson process; then say upper, lower, two-sided, interval/small-ball, fixed-time, time-uniform, finite-sample, moderate-deviation, or asymptotic.
2. **Dependence.** Record independent coordinates, sampling without replacement/exchangeability, an actual filtration and conditional law, Markov dependence, arbitrary joint law, or a specified Gaussian process. Never replace one model by another.
3. **Parameters and constants.** Keep the deviation level, confidence, variance/bracket proxy, range/envelope, dimension factor, time horizon, and (for a process) semimetric, gamma/entropy functional, diameter, basepoint, and any approximation error visible.
4. **Transfer mechanism.** Prove how the target produces the theorem's summands, replacements, increments, coupling, or supermartingale. The cited theorem does not furnish this reduction.
5. **Scope.** Select a theorem row in [accepted theorem scopes](references/accepted-theorem-scopes.md); use its exact hypotheses, normalization, constants, exceptions, and exclusions.

For a sum, martingale, saddlepoint, moderate-deviation, or process-supremum question, first use the [deviation-regime routing table](references/deviation-regime-routing.md). It chooses a proof object; it does not enlarge any source card.

## Route by problem type

- **Independent scalar, matrix, or permutation statistic:** choose a row that matches boundedness, weights, replacement structure, and finite-array/sampling convention. Do not use iid formulas for merely exchangeable or dependent inputs.
- **Function of product inputs:** use the stated coordinate-replacement or certificate interface. For adaptive positive certificates, read [adaptive positive certificates](references/adaptive-positive-certificates.md); every successful transaction needs its own newly queried positive certificate and the remaining conditional product law.
- **Martingale crossing, stopping, or time-uniform claim:** use [martingale stopping](../probability-martingale-stopping/SKILL.md). It owns the line-crossing and maximal-tail interfaces, including the premise ledger for Freedman, Fan--Grama--Liu, and sub-\(\psi\) methods. This skill retains the regime decision and routes fixed terminal, relative-tail, and model-specific moderate-deviation requests separately.
- **Process supremum or generic chaining:** state the increment tail class and semimetric(s); retain gamma/entropy and diameter terms and add a separate bound at the basepoint. A bound for $X_t-X_{t_0}$ is not automatically a bound for $\sup_t X_t$.
- **Canonical Rademacher process:** do not replace it by the Gaussian generic-chaining row. The Bernoulli decomposition route concerns $\mathbb E\sup_{t\in T}\sum_i t_i\varepsilon_i$ and needs an exhibited (or separately proved) $\ell_1$-plus-Gaussian decomposition of its index set; it supplies neither that decomposition nor a tail bound. See [historical decomposition scope](references/historical-decomposition-scope.md).
- **Gaussian coupling, maxima, or short bands:** keep coupling and anti-concentration distinct. An interval/CDF conclusion needs a separately matched concentration-function or Gaussian anti-concentration row.
- **LDP, MDP, or high excursion:** state speed, topology, threshold regime, and every scale restriction. Concentration by itself is not an LDP; a local high-threshold asymptotic is not a finite-threshold bound.

## Specialized reusable components

- For a fixed finite family of labelled Poisson witnesses, with a finite nonatomic intensity space and injective slot assignments, read [Poisson witness lower tail](references/poisson-witness-lower-tail.md). Keep repeated labels and all partial-matching diagrams.
- For an all-cut expansion hypothesis on a finite graph, read [edge-splitting](references/edge-splitting.md). Its sufficient union-bound condition certifies existence only; failure of that condition is not nonexistence.
- For an arbitrary correlated finite binary law and a fixed-coordinate upper-tail witness, read [upper-tail conditional sampling](references/upper-tail-sampling.md). It neither assumes independence nor proves a repetition theorem.
- For a stationary spin-flip-symmetric path with a reference selected independently of future updates, use [delayed-mixing sign passage](references/delayed-mixing-sign-passage.md). Its exact arithmetic helper only combines a supplied mixing-and-selection lower bound with a clock-overrun upper bound; it is not a general slow-mixing result.

## Non-negotiable distinctions

- Upper/lower/two-sided tails, interval probabilities, and small-ball estimates have different interfaces.
- Predictable conditional variance, realized quadratic variation, and unconditional variance are not interchangeable.
- A coupling controls joint-space distance; distributional transfer also needs a modulus/anti-concentration estimate.
- Exact finite profiles, enumeration, and numerical checks are instance evidence only.
- Near equality, stability, bootstrap, full empirical-process, and optimizer claims require their own admitted row; do not promote an exact or finite-vector statement.

## Evidence and source status

The detailed ledger preserves the historical 30 scoped concentration uses, including held and excluded routes, plus their limits. Its old martingale rows now act as source locators. Their active conditions are in the [canonical crossing ledger](../probability-martingale-stopping/references/time-uniform-crossing.md). The four specialized components have their own linked interfaces. The supplementary historical books and published Bernoulli-process result are version-checked background and do not add an admitted finite-sample or tail row; see [historical decomposition scope](references/historical-decomposition-scope.md). Local evidence pointers can be unavailable in portable copies; see [evidence access](../math-research/references/evidence.md).
