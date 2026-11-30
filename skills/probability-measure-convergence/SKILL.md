---
name: probability-measure-convergence
description: Analyze weak convergence, tightness, conditional laws, changing integrands, and martingale-problem limits. Use when a proof passes from stochastic models to limits of probability measures or needs a precise convergence mode.
---

# Probability measures and convergence

Fix the state space, topology, source and target laws, test class, and conclusion before choosing a theorem. For subsequence arguments, establish tightness, identify each subsequential limit with a determining class, then use uniqueness to pass to the full sequence. Record any moment or tail hypothesis separately.

| Task | Method |
| --- | --- |
| Weak-law transfer for an expectation or a probability | Use [weak convergence and varying integrands](references/source-specific-limits.md#weak-convergence-and-varying-integrands). For moving tests use the joint lower envelope and check negative tails. For set probabilities check zero boundary mass. |
| Compare two finitely supported real laws | Use the canonical [exact scalar Wasserstein certificate](../math-d01-kantorovich-duality/references/finite-scalar-wasserstein.md). The legacy local command remains a forwarding entry point. |
| Transfer a finite metric-measure approximation | Use the [finite sampling and common-parameter certificate](references/finite-sampling-and-common-parameter-transfer.md). It checks a labeled common-parameter GHP bound or a realized center-and-empirical-measure budget. |
| Turn supplied finite branch sets and disjoint connectors into a cubic graph subdivision | Use the [finite cubic-skeleton lifting certificate](references/finite-cubic-skeleton-lifting.md). It checks the combinatorial pruning step in a supplied finite lifting witness and does not infer the source's local joining hypotheses. |
| Canonically normalize a finite planar relative two-point measure | Use the [finite planar two-point normalization certificate](references/finite-planar-two-point-normalization.md). It verifies the exact susceptibility and second-moment normalization factors in dimension two; it neither supplies a limiting field nor proves positivity for an infinite measure. |
| Conditional laws or kernels | Use the [disintegration and conditional LDP conditions](references/source-specific-limits.md#conditional-laws-disintegration-and-conditional-ldp). Specify a version, distinguish support from almost-everywhere assertions, and match topologies. |
| Check a supplied finite stationary-SK tail-conditioned angular slice | Run `scripts/check_sk_conditional_angular_constraint.py` on exact rational data, then read [the critical-SK conditional-law scope](references/openai-critical-sk-conditioning.md#finite-tail-conditioned-angular-slice). It checks only the quadratic constraint left after the tail is fixed. |
| Process limits | Use the [tightness, path and representation conditions](references/source-specific-limits.md#tightness-paths-and-representations). Fix the path topology and justify the continuity of evaluation or of the relevant functional. |
| Martingale-problem or adapted-law limits | Use the [adapted-law conditions](references/source-specific-limits.md#martingale-problem-and-adapted-law-limits). Preserve the filtration, determining family and integrability needed to pass the conditional identities. |
| A standardized law under a supplied joint perturbation | Use the [finite standardization certificate](references/standardization-perturbation.md). Pass to an asymptotic statement only after proving the required relative perturbation tends to zero. |

For stochastic optimization objectives with changing decision sets and laws, use [probability variational limits](../probability-variational-limits/SKILL.md) alongside the exact weak-law result. Consult the [source-specific applications](references/source-specific-limits.md) for versions, adverse examples and evidence.

## OpenAI 原稿中的方法

- [Wave 4 PA3: canonical normalization with varying tests](references/openai-wave4-pa3.md)
- [Scoped FK metric and conformal convergence interfaces](references/wave4-pa2-fk-metric-convergence.md)
- [Finite sampling and common-parameter transfer certificates](references/finite-sampling-and-common-parameter-transfer.md)
- [Finite cubic-skeleton lifting certificate](references/finite-cubic-skeleton-lifting.md)
- [Finite planar two-point normalization certificate](references/finite-planar-two-point-normalization.md)

- [Critical-SK conditional-law references and finite angular-slice certificate](references/openai-critical-sk-conditioning.md)

## 补充来源中的方法

- [Continued-fraction limit laws: two scoped references](references/wave5-c07-11-continued-fraction-laws.md)
