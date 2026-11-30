# Lean 定理等价、调和分析与随机几何构件

本批采用 13 份原件的可执行构件。其中 OpenAI 原稿 9 份、历史文献 2 份、欧拉常数来源 1 份、Google 原稿 1 份。原件逐份复算 SHA-256。OpenAI 逐篇索引的 763 份本机原件中，519 份关联已安装构件，168 份为限定参考。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md) · [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave25.md)

## Lean 定理对照

原有声明审计继续比较定义相等的目标。论文和实现之间需要改写量词、表示或归一化时，可以提供一个明确方向的双向等价定理。新命令严格核对整个实际命题和独立转写的命题是否为桥接的两端，分别列出实际定理及桥接定理的传递公理。4 个本机 Lean 用例共检查 15 条诊断，包含 universe 多态桥接、桥接方向错误、额外公理与传递 sorryAx。 [定理审计](../skills/lean-theorem-audit/SKILL.md)

已从 OpenAI 固定源码检验 CM Hodge 的 Comparator 两个模块、共同声明、允许公理和 Mathlib 版本。该附件锁定 Lean 4.34.1。本机 Lean 4.36.0 的烟雾测试通过。CM 附件的构建、声明和 Comparator 重放尚未执行。 [固定上游及运行方式](../skills/lean-formal-proof/references/openai-cm-hodge-upstream.md) · [OpenAI 更新史](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md)

本机编译了 3 个独立模块，跨模块额外公理在空允许名单下被拒绝，在明确允许时通过。

含整个审计扩展的示例在 55 秒内未完成全新环境重放。

包含审计命令的示例通过了在既有导入环境中的模块内核重放。

仅导入 Init 的数学桥接证明已通过全新环境内核重放。

## OpenAI 有限构件

- Projective Hodge lines and ordinary Iitaka subadditivity。Adopted: physical pp. 25--26 exact rational convex-divisor relation and finite multiplication of listed E2-sections by a nonzero E1-section into nD; Hodge-line positivity and full linear-system embedding stay external。 [构件说明](../skills/math-ag-divisor-intersection-ledger/references/convex-divisor-section-transfer-wave25.md)
- Bochner–Riesz multipliers in three dimensions。Theorem 3.2, physical pp. 15–17. Exact rational weighted-incidence and projection-cover ledger, including every finite disk and slope interval at admissible scales by minimum-enclosing-circle and support-endpoint enumeration. The source small-scale thresholds, Ren–Wang theorem, and global multiplier conclusion remain external。 [构件说明](../skills/math-g02-outer-lp-size-and-tree-stopping/references/openai-direct-wave-25-bochner-projection.md)
- Baumslag-Solitar-free one-relator groups are hyperbolic。Physical pp. 8–10, Definition 2.6 and Lemma 3.3: an exact finite Stallings fibre-product ledger for a supplied pair E,S of free subgroups. A failing ledger is a certificate that E is not strongly inert. Passing is only for that S and does not establish the universal strong-inertia premise or any HNN/asymptotic conclusion。 [构件说明](../skills/math-m06-covering-space-obstructions/references/strong-inertia-stallings-obstruction.md)
- Continuous Phase Foliations Create Analytic Caustic Collars。adopted: exact finite fixed-endpoint stationary twist-chain ledger from physical pp. 8-9, Lemma 2.3; it checks supplied derivative/pass-map identities and keeps invariant-graph and rational-rotation inputs external。 [构件说明](../skills/math-m08-hamiltonian-fixed-locus-transfer/references/wave25-caustic-stationary-chain-ledger.md)
- Natural Occupation Measures for Critical Square-Lattice FK Interfaces。Finite two-through-band pairing postcondition for the source-conditioned segment/disk occupation comparison (physical pp. 40--47); collar construction, conditional redraw, and all limit assertions remain excluded。 [构件说明](../skills/probability-percolation-renormalization/references/openai-wave25-fk-occupation-two-through.md)
- Almost-everywhere Fourier convergence in L log L。physical pp. 64--68, 70--75; finite height/mass and bounded-density good-set cost ledger for one signed nonnegative Fourier layer sequence, explicitly not the global pointwise assembly。 [构件说明](../skills/math-f06-menshov-rademacher-maximal-partial-sums/references/openai-wave25-height-layer-ledger.md)
- Polynomial PEPS approximation of gapped square-grid ground states。Physical pp. 26–28, Lemma 5.1: exact finite pair-effect-elimination error ledger under its stated contraction, normalized-pair, and common-garbage premises; no density-compression, PEPS, gap, or area-law conclusion。 [构件说明](../skills/math-d02-gibbs-entropy-duality/references/openai-peps-pair-effect-elimination-2026.md)
- Universality of critical quench autocorrelations in the Sherrington–Kirkpatrick model。Proposition 2.1(1), physical p. 7 (with the recovery boundary on p. 8): exact finite compatibility of a supplied head point with the tail-conditioned quadratic angular slice; it neither constructs the regular conditional law nor transfers edge/cube laws, recovery, or quench universality。 [构件说明](../skills/probability-measure-convergence/references/openai-critical-sk-conditioning.md)
- Tensor saturation for even spin groups。Finite fixed-flag type-D certificate: doubled-coordinate dominant-integral weights, each Lemma 2.3 extremal step, and explicit Bruhat-chain witnesses for the fixed-flag restriction of Lemma 2.4 (physical pp. 3, 5--6). It is not a general saturation, moment-feasibility, tensor-rank, or root-subsystem theorem。 [构件说明](../skills/math-l06-tensor-rank-accounting/references/openai-spin-204.md)

## 其他来源与关键复核

- Bochner–Riesz 有限加权投影工具对任意圆心和区间端点作精确判定。新独立 SymPy 子集枚举核对 72 组有限实例。三点反例在对齐网格上通过，在半径平方为 \(7921/25600\) 的外接圆上失败。负质量、重复边与临界超界也均拒绝。 [加权投影](../skills/math-g02-outer-lp-size-and-tree-stopping/references/openai-direct-wave-25-bochner-projection.md)
- 两篇正式论文的方法已接入有限 dyadic \(A_2\) 与 Markov 谱隙工具，分别给出严格窗口见证 \(Q=9/8\) 和三状态路径拥塞 \(\kappa=2\)。 [Slavin](https://doi.org/10.1016/j.aim.2015.11.004) · [Diaconis–Stroock](https://doi.org/10.1214/aoap/1177005980)
- Sondow 的二进制 Vacca 工具用有理部分和和严格正尾界给出有限 \(\gamma\) 区间，样例排除了 \(1/2\)。无理性仍未解决。Google Log-Rank 工具对给定零矩形检查有限乘积律条件化的 KL 比特预算。 [Vacca 区间](../skills/math-euler-constant-irrationality/references/finite-rational-series.md) · [KL 比特预算](../skills/math-logrank-rectangle-rank-halving/references/product-conditioning-kl-budget.md)

本批通过 33 项数学命令行回放、4 项 Lean 回放以及仓库单元测试。各工具的有限输入条件、必要外部假设与正式引用可从技能入口和来源账本查得。
