---
name: probability-markov-spectral-mixing
description: Analyze mixing, spectral gaps and update clocks for a specified finite reversible Markov chain, including heat-bath Glauber dynamics, graph geometry and ferromagnetic Ising correlation bounds.
---

# Markov spectral gaps and Ising Glauber dynamics

Use this skill for finite reversible-chain mixing or spectral-gap questions, including Ising heat-bath Glauber dynamics. State the state space, stationary law and fields, update rule, vertex rates, clock convention, generator/kernel, and Dirichlet form before comparing gaps. Read [formulas and correlation hypotheses](references/method.md) and [source scopes](references/sources.md).

For Ising edge-parameter claims, keep stationary correlation monotonicity, finite-time behaviour, and eigenvalue monotonicity distinct. The arbitrary-graph nonzero-field gap route remains unresolved in the recorded sources. A static correlation sign does not establish a spectral-gap sign.

For a differentiable reversible family with Gibbs law \(\pi_\theta\), account for both density factors in the symmetric conjugate. Along a simple normalised eigenbranch, evaluate the full scalar derivative. At a repeated eigenvalue use an isolated spectral subspace and a directional compressed derivative. Finite enumeration and floating-point spectra are search evidence.

- Use [exact residual sampling](references/exact-residual-sampling.md) only after a finite rational kernel has an explicit total-variation or pointwise certificate and denominator. It is an exact-sampling wrapper.
- Use the [finite Chernoff certificate](references/finite-markov-chernoff.md) for a supplied tilted-operator bound on a stationary rational chain.
- For a degree-stationary walk on a connected finite multigraph, use the [FK--Ising graph-energy interface](references/openai-fk-ising-graph-energy.md) to fix the stationary measure, accelerated generator, parallel-edge convention, and factor of two before transferring a Dirichlet-form statement.
- Use the [stationary increment audit](references/openai_critical_slowing_stationary_increment.md) for the stated discrete second moment and Dirichlet form.
- For bounded lazy clocks, retain the fixed-shift and uniformity requirements in [the shifted-Poisson interface](references/openai_shifted_poisson_clock.md).
- When a finite application supplies a fixed signed Poisson mixture and a bound for every listed Poisson average, use `scripts/certify_shifted_poisson_clock.py` to enclose its binomial transfer error with rational interval arithmetic.  This is a finite supplied-witness inequality, not a quantitative replacement for the source's local-limit argument.
- For a positive finite row-transfer operator, use the exact trace-tail gate before treating a small square-box defect as a transfer-gap statement; use the separate parity detector only when its reflection and cone hypotheses are actually present.  The finite contracts and their boundaries are in [positive transfer interfaces](references/openai-positive-transfer-spectral.md).

Further current finite interfaces are listed in [the OpenAI source cards](references/openai-wave4-pa3.md) and [SK interfaces](references/openai-sk-finite-interfaces.md). Historical material is located through [the central evidence guide](../math-research/references/evidence.md).

For a single finite reversible chain, use the [exact directed path-congestion certificate](references/reversible-path-congestion.md) with supplied route mixtures, uniform shortest-path splitting, or deterministic breadth-first routes. Identify whether the target is a right or absolute spectral gap.
