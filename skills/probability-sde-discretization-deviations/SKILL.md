---
name: probability-sde-discretization-deviations
description: Audit exact finite fixed-step Milstein updates, the Euler increments at the same coefficient jets, and empirical-measure martingale scale. Use for SDE-discretization deviation arguments with a stated numerical scheme, not for generic diffusion well-posedness or a global CLT.
---

# SDE discretization deviation ledgers

Use this skill when an argument concerns an invariant empirical statistic of a fixed-step
SDE discretization and its moderate-deviation normalization. State the SDE dimension,
the scheme, the step size, the number of observations, the observable, and whether the
claim uses the Euler--Maruyama or the Milstein update.

For a scalar finite trajectory, use
[the exact trajectory checker](scripts/check_scalar_milstein_ledger.py). It checks the
source scale \(m=\eta^{-2}\), the one-step Milstein correction

\[
  \tfrac{\eta}{2}\sigma'(x)\sigma(x)(\xi^2-1),
\]

the Euler sum with the same supplied coefficient values, and the finite martingale
increment and bracket ledger. The Euler sum freezes coefficients along the Milstein
trajectory. Once the states differ, a separate Euler--Maruyama trajectory for the same
SDE would need its own coefficient evaluations.

An equality claim for two paths requires agreement at every step.
The checker verifies that agreement even when two final states alone would hide
cancelling corrections. A nonzero derivative at a finite list of states does not prove the
global coefficient, dissipativity, ellipticity, invariant-measure, Poisson-equation
regularity, or tail hypotheses required by an asymptotic theorem.

For Chen--Jiang--Wang's fixed-step model, read
[the source boundary](references/milstein-empirical-moderate-deviation.md). It records
the \(\eta\)-dependent empirical horizon and the separate normalized and
self-normalized statistics. Route generic martingale crossings to
[probability-martingale-stopping](../probability-martingale-stopping/SKILL.md), and
route reflected-boundary models to
[probability-reflected-diffusion-coupling](../probability-reflected-diffusion-coupling/SKILL.md).
