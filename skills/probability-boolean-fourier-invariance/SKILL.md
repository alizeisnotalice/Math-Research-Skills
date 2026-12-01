---
name: probability-boolean-fourier-invariance
description: Analyze Boolean-cube Fourier, coordinate influence, noise stability, low-influence invariance, and bounded-independence PTF questions. Use when the model is a Boolean function or product-space polynomial transfer; use the Gaussian approximation skill for sharp Hermite or Gaussian sign-approximation constants.
---

# Boolean Fourier, influence, noise, and invariance

Start by writing the domain, probability measure, Fourier basis, codomain, and normalization. For each hypothesis, distinguish coordinate influence, total influence, Fourier degree, support size, spectral norm, Fourier dimension, and exact dependence on every coordinate. Use [the method reference](references/method.md) for definitions and transfer checks.

For an invariance or PTF argument, verify bounded degree or an explicit smoothing/truncation step, low **individual** influences, moment-matching and hypercontractivity assumptions, and the anti-concentration needed near the threshold. For k-wise independence, state which marginals are matched and whether the coordinates are Boolean or Gaussian. Read [the source guide](references/sources.md) for the verified theorem boundaries and incomplete reading queue.

Treat open-problem statements as conjectures until a primary proof is found. The current coalition literature separates discrete-cube fixed-error tribes from continuous-cube coalitions; do not merge their conclusions. For Gaussian k-wise PTFs, use only the positive-kernel smoothed Taylor interface with an explicit zero-boundary and kernel-tail gate; do not infer the full Kane headline. For symmetry/self-duality, use only the stated Walsh parity filter and finite-group invariant projections, not a full irreducible decomposition. Follow [the positive examples](examples/positive.md) and [negative examples](examples/negative.md) for exact cases and common false implications.
For Boolean-square identities, keep the 0/1 convolution equation from \(f^2=f\) separate from the sign-valued equation from \(F^2=1\); see the method reference for both right-hand sides and their scope.

For disjoint composition of total Boolean functions, use only the local sensitivity and zero-input block-sensitivity statement in [the disjoint-composition reference](references/disjoint-sensitivity-composition.md). It applies to a block substitution \(f\circ g\), does not concern spectral sensitivity, and supplies no exponent separation on its own.

For a finite-cube threshold calculation that needs a weighted Fourier filtration, an edge-counting anticommutator, or the associated reflected binomial coupling, read [the threshold-anticommutator reference](references/threshold-anticommutator.md). It records checked local identities and an exact small-cube replay only; it does **not** establish or license a general Gotsman--Linial/total-influence bound.

For the Aaronson–Ambainis influence theorem interface, use the pinned [Main-module replay and normalization record](../math-research/references/aa-formal-replay.md) to match the sign cube, uniform measure, variance, Fourier degree, and one-coordinate influence. Use a separate comparison for another convention or model.

Use the [Walsh multilinear bridge](references/walsh-multilinear-bridge.md) to convert an explicit sign-cube truth table to a degree-minimal multilinear polynomial and verify its variance and forced-flip influences.

If the actual hypothesis is a Fourier \(\ell_1\) spectral-norm bound for a \(\{0,1\}\)-valued function on \(\mathbb F_2^n\), read [the Green--Sanders version and routing note](references/green-sanders-small-spectral-norm.md) before citing a subgroup decomposition. It is not an influence or invariance transfer.

For independent symmetric Rademacher signs and real scalar coefficients, use [sharp Szarek stability](references/rademacher-szarek-stability.md) to estimate the first absolute moment by distance to the same-radius two-coordinate extremizer orbit.

## Source-use boundary

Use the current, versioned source-use cards for any theorem-specific application. For a formally published result, verify the edition and the cited statement. For a claim supported only by a preprint, check the actual claim, relevant proof steps, assumptions and version before relying on it. Unavailable evidence and out-of-scope extensions remain research leads. Review and installation states in historical records refer to their own versions.

全文、附件与历史证据的定位见 [本机证据访问说明](../math-research/references/evidence.md)。

## 有限域线性码的边缘

若输入是均匀二元线性码行，使用[低阶均匀边缘](references/binary-code-marginals.md)按生成矩阵列关系认证 k-wise independence 或输出确定的异或见证。需要随机矩阵谱结论时，另核码行采样与谱定理假设。

For a finite r-uniform Fourier-support hypergraph, use [the hypergraph-support-capture reference](references/hypergraph-support-capture.md) when a uniformly chosen vertex block must capture between one and k support edges. Check the exact support-size and block inequality with its finite verifier; this combinatorial lemma does not by itself transfer to coordinate influence or a sharp threshold.

## OpenAI 原稿中的方法

- [Product-basis influence identities and multiscale threshold selection](references/openai-direct-wave-2.md)
- [Hellinger and binary-information contraction on the uniform cube](references/openai-family-119.md).  For a supplied finite truth table, run `scripts/check_binary_noise_contraction.py`; it is a high-precision *numerical* replay of the two stated inequalities, not a replacement for their dimension-induction or exact-arithmetic proofs.

## 文献复核采用的构件

- [Walsh-support product gate for conditional FEI](references/walsh-product-conditional-fei.md)

由代数正规形计算给定布尔函数的 Hamming 重量时，使用 [有限 ANF 权重证书](references/rm714-source.md) 的精确容斥与真值表回放。
