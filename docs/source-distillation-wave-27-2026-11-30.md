# 一维输运合并与有限结构证书

本批登记 10 份原件的可执行构件。OpenAI 原稿 5 份、历史文献 3 份、欧拉常数专题资料 1 份、Google 原稿 1 份。其余 13 份 OpenAI 原稿更新了限定范围。763 份 OpenAI 归档中，538 份已关联可用构件，149 份列为限定参考。 [OpenAI 原件索引](../skills/math-research/references/openai-sources/README.md) · [本批历史构件](../skills/math-research/references/historical-sources/verified-components-wave27.md)

## 一维 Wasserstein–1

Kantorovich 输运技能维护精确单调耦合与对偶势。测度收敛技能保留原命令，部分安装会同时安装它调用的输运技能。交叉分布函数示例的原始值与对偶值均为 1，非法边缘质量在两个入口均以退出码 2 拒绝。迁移前后对 480 组有理原子分布，逐一核对一般加权路径实现、两个边缘、势的两点 Lipschitz 不等式和耦合支撑上的饱和条件。其中 96 组另用全排列最小费用匹配复算。 [一维输运证书](../skills/math-d01-kantorovich-duality/references/finite-scalar-wasserstein.md)

## 归档与复核范围

重新检查了共享库 5,415 份和下载目录 90 份 PDF 的实际字节。共享库的 5,393 个去重身份与上次快照一致。此前未排入逐项复核的邻近文献、引用文献与版本条目现在各有后续处置，本机队列保留来源位置和适用条件。已发表版本按版本与引用核对，实际依赖的非 OpenAI 预印本按所用段落核对。 [来源规则](maintenance.md)

## 可执行构件
- Cyclic length and chromatic fixed-point loss。physical pp. 1, 4--5, and 29: finite p-group cyclic-quotient subnormal-chain length computed from a fully validated multiplication table and embedded subgroup, with explicit bounded enumeration only。 [构件说明](../skills/math-cohomological-transfer/references/cyclic-pgroup-subnormal-chain-wave27.md)
- A counterexample to Tachikawa's second conjecture。Physical p. 12, Lemma 3.1. Exact rational structure-constant certificate for the supplied finite unital algebra and its trivial extension R ⋉ D R, including the symmetric nondegenerate associative trace pairing. It excludes the total-acyclic transfer proposition.。 [构件说明](../skills/math-l17-filtered-linear-algebra-certificates/references/finite-trivial-extension-symmetry-wave27.md)
- The affine Bernstein theorem in dimensions three through nine。Equation (4.16) fixed-lambda finite coercivity gate。 [构件说明](../skills/math-geometric-pde-reductions/references/openai-affine-bernstein-energy-gate-wave27.md)
- Termination for projective log canonical fourfolds with rational boundary。Physical pp. 8--10, Lemmas 3.1--3.3: exact finite enumeration of the one-label smooth surface-center monomial valuations of strict log discrepancy below two, conditional on the stated terminal/SNC attestations.。 [构件说明](../skills/math-ag-divisor-intersection-ledger/references/terminal-surface-echo-enumeration-wave27.md)
- Near Inclusions of von Neumann Algebras Without Small Spatial Embeddings。physical pp. 7--8, Lemma 4.2: finite real-rational projection gap and polar common-corner transport only; excludes weak limits, commuting-algebra construction, compressed polar unitaries, and the near-inclusion theorem.。 [构件说明](../skills/math-operator-algebra-certificates/references/projection-polar-corner-transport.md)
- 552143febc99 · Facial Reduction and Partial Polyhedrality。Exact finite nonnegative coordinate-face reduction from supplied row multipliers. Each step checks annihilation of the affine right side, dual nonnegativity on the current face, strict reduction, and a feasible slack witness. It does not identify a general-cone minimal face or establish strong duality.。 [构件说明](../skills/probability-optimization-certificates/references/nonnegative-facial-chain.md)
- 2e07c2da9beb · Poset Probability in Two-Row Partition Posets。For a supplied finite two-row partition and one of the two specified incomparable cross-row orientations, evaluates the blocking-ideal sum and independently recounts the restricted linear extensions. It excludes higher-row shapes, arbitrary incomparable pairs, asymptotic limits, and sampling claims.。 [构件说明](../skills/probability-poset-counting-sampling/references/two-row-pair-order.md)
- 1569625f6e13 · Gaussian approximation for sums of region-stabilizing scores。Exact finite bounded counting-measure table checker for decreasing stabilization regions, score locality after restriction, one-point outside-region persistence available in the table, and interval consistency. It does not assert measurability, Poisson tails, A2 moments, positive variance, or Gaussian approximation.。 [构件说明](../skills/probability-stochastic-geometry-localization/references/finite-region-stabilization.md)
- 59 · Generalized Eta constants from Gumbel moments。Exact finite alternating-series enclosure for generalized Eta constants eta(r)=gamma(r)+delta(r)/e. For r=1 it retains delta/e and does not enclose gamma alone or imply gamma irrationality.。 [构件说明](../skills/math-euler-constant-irrationality/references/gumbel-eta-alternating-interval.md)
- Unconditional Edge Reconstruction of Simple Graphs of Linear Density。Lemma 2.2(3) degree-truncated child sum, restricted to an integer D2 dividing 2mD1 so exponentiation produces an exact integer product certificate. It excludes deck equality, non-reconstructibility, the entropy obstruction, and the linear-density reconstruction theorem.。 [构件说明](../skills/math-edge-deck-reconstruction-audit/references/degree-truncated-child-sum.md)

本批执行 25 项数学命令行回放，另执行一维输运独立复算、仓库单元测试和部分安装检查。

## 固定 Lean 附件

详细日志定位到首次 Mathlib 克隆中断。改用锁定提交浅取后，逐一核验 59 个依赖的 Git HEAD。Mathlib 缓存命令和固定 Solution 目标的构建各达到 180 秒时限，均未返回成功结果。锁定清单的哈希相同，目标声明、公理及 Comparator 仍待验收。 [固定目标](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json)
