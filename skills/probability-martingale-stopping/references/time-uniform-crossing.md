# Martingale crossing and maximal-tail ledger

Use this ledger for a martingale, supermartingale, stopping, or process-wide crossing event. It is the canonical contract for the time-uniform rows formerly duplicated in `probability-concentration-chaining`. For fixed terminal independent sums, use [H05](../../math-h05-chernoff-hoeffding-bernstein/SKILL.md). For terminal conditional Bernstein bounds use [I01](../../math-i01-ordered-increment-conditional-bernstein/SKILL.md). For a relative normal-tail expansion in the martingale setting use [H03](../../math-h03-fan-grama-liu-martingale-expansion/SKILL.md). For model-specific or uniform Cramér expansions see [H01](../../math-h01-uniform-cramer-moderate-deviations/SKILL.md).

## First identify the event

Write the one-sided or two-sided event, the time set, the stopping rule if any, and the exact clock appearing in the source. Record a filtration and adaptedness. Predictable brackets, realized squared increments, and unconditional variances have different roles.

## Freedman variance-budget crossing

For the one-sided anytime event, use W02-S005, Freedman (1975), Theorem (1.6). Require centered square-integrable increments, the deterministic absolute bound \(\lvert X_i\rvert\le c\) with \(c>0\), and the predictable conditional variance

\[
V_n=\sum_{i\le n}\mathbb E[X_i^2\mid\mathcal F_{i-1}].
\]

For \(a,b>0\), its specified crossing bound is

\[
\mathbb P\{\exists n:S_n\ge a,\ V_n\le b\}
\le \exp[-(b/c^2)h(ca/b)]
\le \exp[-a^2/(2(b+ca))],
\]

where \(h(u)=(1+u)\log(1+u)-u\). The source card states the unit-bound form, and this is its rescaling. A left-tail use requires the reflected process to meet the corresponding assumptions. A realized-square or unconditional-variance substitution is invalid. [Freedman’s published paper](https://doi.org/10.1214/aop/1176996452)

## Fan--Grama--Liu crossing interfaces

W02-S007 Theorem 2.1 needs its stated conditional exponential normalizer
\(\exp\{\lambda\xi_i-g(\lambda)\xi_i^2\}\) and separate realized-square and adapted \(V\)-sum caps. Its Theorem 2.6 requires strictly positive predictable \(V_{i-1}\). Corollary 2.7 instead uses a one-sided upper-increment condition and its own nonnegative predictable \(U_{i-1}\) with a piecewise \(C^2\) proxy. W02-S010 has a positive-tail truncation and conditional-second-moment budget. These clocks and jump conditions cannot be exchanged.

## Sub-\(\psi\) line crossing

For W02-S006, Howard--Ramdas--McAuliffe--Sekhon, keep the real adapted pair \((S,V)\), \(S_0=V_0=0\), nonnegative nondecreasing intrinsic time \(V\), \(\psi\)-domain, and initial factor \(l_0\). For every admissible \(\lambda\), the exponential \(\exp\{\lambda S_t-\psi(\lambda)V_t\}\) need only be dominated by a nonnegative supermartingale started at at most \(l_0\). The line event is one-sided. In continuous time retain the usual-filtration and càdlàg hypotheses. The sub-Gaussian specialization with \(\psi(\lambda)=\lambda^2/2\) gives the stated line-crossing bound \(l_0e^{-2ab}\) only after its own variance-proxy condition is established.

## Source location

The primary current records are W02-S005, W02-S006, W02-S007, and W02-S010 in [sources.md](sources.md). Earlier concentration cards P004, P034, and FREEDMAN-1975 remain searchable historical copies in [its source register](../../probability-concentration-chaining/references/sources.md). They add no second active contract.
