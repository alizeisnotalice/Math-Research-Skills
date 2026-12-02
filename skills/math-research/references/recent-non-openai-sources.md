# 近期非 OpenAI 数学文献逐篇核对

本页按八类主题收录实际归档的 100 份 PDF。来源属性分别为 Anthropic 官方 6 份、关联作者 4 份、其他 GitHub 作者 88 份和黎曼假设导读 2 份。每份标出固定的本机 SHA、页码、局部方法及依据。

来源的 Lean 声称、人工复核与本机精确回放分别判定。需要采用一条断言时，从条目的原文定位和依赖出发。正式来源保留版本或题录，外部仓库链接用于定位发布入口。

## 形式化、证书与计算表示

### Prove2Me

- 来源与本机版本。Anthropic 关联。External methodology paper, cited by Anthropic's FLT release; manuscript first posted Aug 28, v2 Aug 31。15 页。SHA-256 为 `87aaad288301d9c124cabf456d425b9e334232faed498323f54f7493a7f8423b`。 [发布入口](https://arxiv.org/abs/2608.28433)
- 原文位置。local PDF sha256=87aaad288301d9c124cabf456d425b9e334232faed498323f54f7493a7f8423b; pp. 1, 3–5, 8–10, 12
- 局部构件。Anthropic-related methodology/platform paper, not an Anthropic mathematical theorem. It documents Lean theorem cards, a sensitivity-conjecture example, and an audit workflow.
- 依赖。Lean acceptance is scoped to the pinned toolchain/Mathlib environment, but pp. 3 and 12 explicitly say statement faithfulness still requires human audit. No platform mission, source checkout, or kernel build was independently run here.
- 审阅状态。exclude from theorem-skill evidence; retain only as a formalization-workflow reference.

### Formalizing Fermat’s Last Theorem in Lean

- 来源与本机版本。Anthropic 官方。Anthropic technical report; formalization of a known theorem。17 页。SHA-256 为 `0e469ae87a0318cef9aa9fc653aabaeead0d5ebd3e31f3f1fa9b077be746a118`。 [发布入口](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
- 原文位置。local PDF sha256=0e469ae87a0318cef9aa9fc653aabaeead0d5ebd3e31f3f1fa9b077be746a118; pp. 1–2, 17; linked repository anthropics/fermats-last-theorem
- 局部构件。Official Anthropic technical narrative/selected agent-reasoning excerpts about formalizing the already known FLT, not a new mathematical theorem. It reports 29,511 theorem dependencies and a Wiles–Taylor–Wiles route.
- 依赖。It builds on Mathlib, Imperial College’s FLT project, and flt-regular (p. 2). The document explicitly says the quoted mathematical claims were not independently verified; no repository revision, full dependency audit, or replay was run here.
- 审阅状态。exclude as new-theorem evidence; keep only as a formalization-engineering case study.

### A Whole Table Row in One Natural Number: Kernel-Checked Dynamic Programming with a Proved Width Bound

- 来源与本机版本。其他 GitHub 作者。作者公开稿。16 页。SHA-256 为 `4d6280e746446fdd750538dc4bb456c3aa7ebe16856669f1f48f55b124852f72`。 [发布入口](https://github.com/Amey-Thakur/SAIR-FOUNDATION-FOR-SCIENCE-AND-AI-RESEARCH/blob/main/papers/V-lean-kernel.pdf)
- 原文位置。local PDF p. 1 (locked partition-counting specification and measured claim); local PDF implementation/provenance section
- 局部构件。Packed-natural-number encoding of an entire dynamic-programming row, intended to make Lean reduction of partition-number recursion substantially cheaper than list or direct evaluation.
- 依赖。The numerical step counts and universal correctness claim depend on the exact Lean 4 implementation, evaluator and checked proof objects, rather than on a mathematical derivation recoverable from the PDF text alone.
- 有限齐次整数位宽证明与 Python 精确回放已复核。Lean 性能主张留待独立重放。 [定宽打包的非负递推](../../math-l23-packed-nonnegative-recurrences/SKILL.md)

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l23-packed-nonnegative-recurrences@aa51e14e604cb6f7712b760781c54b80913fdecb8366f0804eef91a4ae8e3056。
- 处置依据。The recovered 16-page author PDF was SHA-256 rehashed exactly. Physical pp. 4–6 were read for equations (8)–(9), the no-carry condition, and Proposition 2/Corollary 3. Exact Python replay of the installed checker gave n=5: 7, n=36: 17977, n=100: 190569292, with 11,462 exact field comparisons; its insufficient-width fixture caused corruption as required. This is a finite arithmetic replay, not a Lean replay.

### Exact rational certificates and a Lean formalization of the eleven-variable Vasc inequality

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `0f2724a10778fbb1472cd9633914297a841ffe96a290fd8c0892517841c3444a`。 [发布入口](https://mechmath.github.io/publication/vasc-n11/)
- 原文位置。local PDF pp. 1–3 Theorem 1 and reduction; pp. 4–10 rational Gram/certificate format, construction and Lean replay design
- 局部构件。Exact SOS/Gram certificate pipeline: denominator clearing, translate by the minimum coordinate, certify derivative and boundary polynomials with rational Gram matrices, and check identities in Lean.
- 依赖。The theorem depends on six external JSON proof-object arrays and a Lean project/native_decide replay; the PDF describes their semantics and sizes but does not embed all certificate payloads.
- 审阅状态。held—method is reusable, but the 11-variable inequality is not locally replayable from the PDF alone; require hashes/data and Lean replay.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。Lemma 4 gives a narrow, fully printed exact certificate: an integer congruence transform with strict diagonal dominance certifies a supplied rational Gram matrix as positive definite. It extends math-c03's rational Gram workflow without asserting the source's unreplayed eleven-variable SOS identities or Lean result.。定位。Physical p. 4: Lemma 4 and equations (11)--(12); pp. 5--6 show its use in Propositions 5--6。全卷 11 页。后续条件。For a polynomial SOS claim, additionally supply and exactly check the Gram-to-polynomial coefficient identity, the domain multipliers, and all certificate arrays; the source's six JSON arrays were not present in the PDF.。
- 已采用构件。物理页 4。Exact check: for supplied positive c, symmetric integer A=cQ, and square integer R, strict diagonal dominance of R A R^T certifies Q positive definite. It does not verify polynomial identities, SOS-domain multipliers, or the source's Vasc certificate arrays. [方法说明](../../math-c03-moment-sos-certificates/references/recent01-congruence-diagonal-dominance.md)。

### Length as Priority, Not Constraint: Search Geometry of the Andrews-Curtis Challenge Pool

- 来源与本机版本。其他 GitHub 作者。作者公开稿。18 页。SHA-256 为 `f3d6dfde39e6e5a214c8f98a59a16e7f0061b27a6f1e4cbb27677364ff9bafd9`。 [发布入口](https://github.com/Amey-Thakur/SAIR-FOUNDATION-FOR-SCIENCE-AND-AI-RESEARCH/blob/main/papers/III-andrews-curtis.pdf)
- 原文位置。Author-hosted experimental manuscript, 11 Nov 2026, PDF pp. 1–16, Propositions 1–4 and conclusion; no formal publication identifier stated.
- 局部构件。Best-first search ordered by relator length plus weighted depth, with bounded-search exclusion diagnostics.
- 依赖。The formal propositions use the specified Andrews–Curtis move semantics; all empirical scope is the SAIR pool, reference verifier, snapshots, tie rule, machine budget, and stated weights. Negative experimental results are not general impossibility theorems.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The stated best-first priority L(P)+w d(P) and the bounded-search conclusion are concrete finite-search patterns, but all reported effectiveness and even the Andrews--Curtis pool scope depend on external presentations, move normalisation, verifier, snapshots, tie rule and machine budget. No installed skill supplies that group-presentation contract.。定位。Physical pp. 1--3: abstract, equation (1), move semantics and scope; p. 12: Proposition 5 bounded decision statement。全卷 18 页。后续条件。Provide a fixed finite state graph, exact move generator/canonicalisation, target, priority/tie rule, admission boundary and independently replayable search trace before extracting a generic search procedure or any non-existence conclusion.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The printed bounded-search propositions are valid finite-state statements once the presentation, move generator, length, admission rule and termination trace are fixed, but the manuscript supplies no portable instance of that contract.。定位。Physical pp. 1--3 define the move and priority setting; pp. 6--7 give Propositions 1--2; p. 12 gives the bounded decision formulation.。全卷 18 页。后续条件。A fixed finite state graph with exact Andrews--Curtis moves, canonicalisation, target, priority and tie rule, plus an independently replayable exhaustion trace.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The experimental Andrews--Curtis search claims have no portable presentation, canonical move generator, tie rule, verifier snapshot, or exhaustive trace from which an independent finite statement can be reconstructed。定位。physical pp. 1--3 (move and priority setting), pp. 6--7 (Propositions 1--2), p. 12 (bounded decision formulation)。全卷 18 页。后续条件。Provide a fixed finite state graph, exact move/canonicalization semantics, target, priority/tie/admission rule, and independently replayable exhaustion trace before extracting a search tool or any negative conclusion。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。The author manuscript supplies a priority L(P)+w d(P) and bounded-search propositions, but no fixed challenge-pool snapshot, presentation encoding, canonical Andrews--Curtis move generator, tie rule, or replayable exhaustion trace was recovered。定位。Physical pp. 1--3 (search and move semantics), pp. 6--7 (priority propositions), and p. 12 (bounded decision formulation)。全卷 18 页。后续条件。A fixed finite state graph with exact moves/canonicalization, target, admission and tie rules, machine budget, and an independently replayable trace。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。The manuscript gives precise rank-two freely reduced, ordered Andrews--Curtis move semantics. An exact finite trace checker now verifies every move and the reverse trace, with fixed positive traces and a swapped-target rejection replayed。定位。physical pp. 1--5 (ordered target, free reduction, move set, verification discipline, and bounded/priority distinction)。全卷 18 页。后续条件。The paper's pool measurements, records, state counts, and bounded non-existence statement still require a pinned pool snapshot, reference verifier, move trace/frontier data, and complete search log. The finite checker certifies none of those claims。
- 已采用构件。物理页 1, 2, 3, 4, 5。Exact finite replay of a caller-supplied rank-two Andrews--Curtis trace using free reduction, right multiplication, and single-generator conjugation, including reverse replay and ordered target. It is not a pool search, a reference-verifier replacement, or a proof of any unbounded/non-existence claim. [方法说明](../../math-free-group-presentation-traces/references/thakur-ac-trace-contract.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-free-group-presentation-traces@24679a81a508c8688b22921bf66bcb23d5442203ab6d0d50cade39a8cfeeafcb。
- 处置依据。The recovered 18-page author PDF was SHA-256 rehashed exactly and pp. 1–5 were read for the ordered move setting and bounded-search distinction. The installed exact trace checker certified the supplied right-multiplication trace from [x,xy] to [x,y] in 3 moves and rejected the swapped ordered target. The pool data, search measurements, verifier snapshots, and all bounded-search claims were not replayed.

### The Verdict Is Free: A Saturated Benchmark for Equational Implication, and What It Leaves to Prove

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `fb6e073a70ca63d3a9feb5d13b6e841f2623465610d80ec0e9dc672a990d4fb7`。 [发布入口](https://github.com/Amey-Thakur/SAIR-FOUNDATION-FOR-SCIENCE-AND-AI-RESEARCH/blob/main/papers/IV-equational-distillation.pdf)
- 原文位置。IV-equational-distillation.pdf, pp.1-9
- 局部构件。Benchmark audit separating total verdict lookup from accepted Lean certificates.
- 依赖。Author empirical audit; counts depend on dataset, ETP snapshot, custom harness; none rerun.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。Proposition 1 is a printed, elementary constancy rewrite for a variable occurring on only one side of an equation, but the benchmark saturation/coverage claims need the external Equational Theories Project lattice, dataset, harness and Lean judge. There is no installed equational-implication proof-object route to receive it.。定位。Physical pp. 1--5: benchmark boundary, Proposition 1, and certificate-stage scope。全卷 11 页。后续条件。Fix a typed equational syntax and a kernel-checked target proof language, then implement and test the one-occurrence rewrite against positive and non-applicable equations; independently pin the dataset/lattice before making any coverage claim.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Proposition 1 has a self-contained two-substitution proof. The finite checker first verifies the supplied universal magma identity and then verifies the resulting constancy for every assignment.。定位。Physical pp. 3--5 define accepted certificates and state and prove Proposition 1.。全卷 11 页。后续条件。The source's benchmark counts and Lean-certificate coverage still require the pinned ETP dataset, harness and judge.。
- 已采用构件。物理页 4, 5。A finite magma checker for the constancy consequence of an already verified universally quantified identity. It does not prove Lean certificate acceptance or benchmark coverage. [方法说明](../../math-l05-csp-sat-smt-encoding/references/one-occurrence-constancy-rewrite.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l05-csp-sat-smt-encoding@e4169eb9be912a44cdf7433fbabc9eed1165731a790fd765ab3355f790c56578。
- 处置依据。The recovered 11-page author PDF was SHA-256 rehashed exactly and physical pp. 3–5 were read for Proposition 1 and the certificate-stage boundary. The exact finite checker accepted its positive 2-element magma fixture with two fixed-other-variable assignments and rejected the invalid one-occurrence premise. No ETP dataset, custom harness, or Lean judge was run.

## 数论、特殊函数与丢番图逼近

### Z is Diophantine in Q, Version 22

- 来源与本机版本。Elliot Glazer and attributed contributors，Version 22。856 页。SHA-256 为 11b5217654f5f1f9476b19fcb387fc90498509ca62ad637a1b8bdf85274ef264。 [固定发布](https://github.com/elliotglazer/diophantine-z-q/releases/tag/quartic-175-version-22)
- 原文位置。物理页 12 为 V22 起点，物理页 13–14 给出 Lemma V22.2.1。物理页 20 应用该引理，物理页 32 给出 Theorem V22.9.1。
- 依赖。整数到有理解方向使用 Bhargava–Burungale Theorem 2.3 的两条曲线点结论。已核对本机稿物理页 13 的假设和显式换元，并保留作者的全局高度、接触和标量输入。 [固定依赖](https://arxiv.org/abs/2611.16130v2)
- 可核局部方法。采用三条有理方程的单向赋值障碍及给定曲线点的换元。输入 \(d\) 的平方类检查按原文使用 \(\mathbb Q_2\)，每个按原式缩放后的横坐标除以 \(d\) 仍须为有理平方。 [赋值障碍](../../math-l21-local-to-global-lattice-certificates/references/zq-v22-local-valuation-obstruction.md) · [点到极点](../../math-l21-local-to-global-lattice-certificates/references/zq-v22-native-pole-transfer.md)
- 前向依赖的有限构件。固定 Bhargava–Burungale v2 第 6–8 页的两星输入，精确枚举二元核和 Rédei 子式以核对 genus 和的奇偶。原稿的素数供应、genus 点到曲线秩及有理点供应仍分别核查。 [两星检查](../../math-l21-local-to-global-lattice-certificates/references/two-star-redei-genus.md)
- 有限式子。对固定提交中 147 条二次残差独立求平方和，逐项核对 3,196 项、175 个坐标及首坐标规范。 独立解析固定 TeX 的 147 个标记行，核对行号、行名和每个系数与机器输入一致。 [稀疏证书](../../math-l21-local-to-global-lattice-certificates/references/sparse-quartic-sum-of-squares.md)
- 形式化范围。上游固定合同是较早的大多项式条件存在命题。175 变量显式式子需要自己的定理声明和回放对象。 [发布证据与本机 Lean 局部验收](../../math-l21-local-to-global-lattice-certificates/references/zq-v22-release-evidence.md)
- 已验收构件。147 条二次残差的有限平方和、给定局部输入的点到极点换元、投影接触、共同赋值槽、缩放 Lucas 同余及常数比较。
- 原件与发布数据复验。已从本机文献库重算 856 页 PDF 的完整哈希，并对固定发布的两个独立数据文件重放 175 变量、147 条残差和 3,196 项的精确展开。输出为零项不一致，首坐标规范和原始内容检查通过。完整整数刻画与该恒等式的使用仍依赖下列全局条件。
- 全局链的局部接口。已核对投影接触形式、共同赋值槽、缩放 Lucas 同余和 32 组常数比较。高度、正规模性以及素数和点的存在输入分列在依赖复核。 [依赖复核](../../math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)
- 本轮依赖复核。已核对实际素数供应器的固定数据应用，以及已发表 Tao–Ziegler Theorem 15 在平方自由转移中的假设。H4 所引用的两个私有原版只可见精选摘录，Brox v17 的模高度结论要求实际子群包含 \(-1\) 且正亏格。 [复核记录](../../math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)
- 审阅状态。candidate。完整整数刻画的全局证明与显式 175 变量目标的端到端 Lean 证明保留待核。

### A Diophantine definition of Z in Q

- 来源与本机版本。Manjul Bhargava and Ashay Burungale，arXiv:2611.16130v2，2026-11-19，17 个物理页。SHA-256 为 11ab4dc80292a06dffedf5b3afadf5c11b5d56a0d916afb1910d1a04d62cf38f。 [原文](https://arxiv.org/abs/2611.16130v2)
- 局部工具。[math-l21-local-to-global-lattice-certificates](../../math-l21-local-to-global-lattice-certificates/references/bhargava-burungale-2026-monsky-source-ledger.md) 核对源码约定的有限二元系统和给定有理点。
- 两星输入。v2 第 6–8 页的固定两星构造可用[精确组合证书](../../math-l21-local-to-global-lattice-certificates/references/two-star-redei-genus.md)验算。式 (2.4) 及 Gross–Zagier–Kolyvagin 的曲线点供应是另外的输入。
- 点供应接口。定位了式 (2.4) 实际调用的已发表定理 3.5(2) 的第二括号及逆否方向，独立检查负判别式扭曲的等式与两个输入点。保留 genus 点非挠条件、同源及全局存在论证的各自前提。 [模 8 与换元](../../math-l21-local-to-global-lattice-certificates/references/v22-genus-twist-bridge.md)
- 独立六次曲线。v2 第 3 节的显式分歧交叉检查已登记，保留 fine-level 曲线的分歧、良约化和高度比较条件。 [分歧对照](../../math-l21-local-to-global-lattice-certificates/references/bhargava-burungale-ramification-crosswalk.md)
- 提升与高度入口。v2 §3 使用二次基域、有限 étale 纤维和判别式传递获得素数支持。已单独匹配 von Känel–Kret v1 定理 7.1(i) 的平方自由根基、GL2 特征和维数二的指数 24。原稿的整数模型与 theta 高度比较保留独立条件。 [有限算术工具](../../math-l21-local-to-global-lattice-certificates/references/bhargava-burungale-lift-radical.md)
- 复核记录。2026-12-01T12:45:10+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T12:45:10+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@803d599e18e73eecfaf97afbd8b81523d7f70a13d8c757bf41c0cbe26fa76f46。
- 处置依据。读物理页 5–8 的 Theorem 2.3、Lemma 2.4、双星图及 genus parity 论证，核对 V22 的实际输入和用到的点结论。已复算原文的两个给定有理点与四个有限双星图扭曲。Tian–Yuan–Zhang 的已发表输入保留版本和引用范围。全篇丢番图定义与高度估计另有论证。 [主来源](https://arxiv.org/abs/2611.16130v2)

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T13:28:51+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@30ed2e0996bb5dac2a71ac7a3c09691f933f43e57b2ec55aed4f02854d4341fc。
- 处置依据。局部平方类按 V22 原文使用二进域条件，原 Monsky 点证书的适用范围保持一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T13:49:26+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@b1e8424207f92f4aaec7a9c9959dd4b9634ed68e39401f95392e8830e3dff94d。
- 处置依据。新增投影、共同槽和 Lucas 局部组件，原 Monsky 点证书范围保持一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T14:23:47+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@b346b124ef10b0200e482643b490f5b0a6f3f0fea6f55f1573fb8073e2c13425。
- 处置依据。保持 V22 有限工具及 Monsky 点证书范围，补充已发表的素数转移依赖和现有材料边界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T14:55:42+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@924885b8efe9dfdaf87acf21e96a31186ce2b870d4447f3a0c79206effdb7bac。
- 处置依据。保持 V22 有限工具及 Monsky 点证书范围，补充已发表的素数转移依赖和现有材料边界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:28:53+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@f167fcf56b337a25cd3d2b80feb372e4f96810ec46c9834a46b295edb0cd8311。
- 处置依据。区分 Tao–Ziegler 的同 DOI 稿本，按正式第 15 定理核对已用模数和参数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T16:05:31+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@aa5437cf478da24cbeb3e4998acb97b867558eab5774fd2912195d31baf2d621。
- 处置依据。补入正式同源度界的实际对象和不等式方向。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T16:29:23+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@3027de218128ca753a6b6733284b3f455679109afff1b3269d4154e57ddcb680。
- 处置依据。补入稳定 Faltings 高度的正式引用、归一化及条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T17:09:43+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@2e74d76760ff2167983b926b45607704fab96f14ed90387c478cc943c9fe7a1a。
- 处置依据。补入稳定 Faltings 高度的正式引用、归一化及条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T17:55:33+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@92a1fb225840cb53ad7feb76f0ea7125cdc99a9403fd010fd4a668f14fb297c8。
- 处置依据。整理有限有理四次流程，保持 V22 全局依赖的原有范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T18:53:03+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@5f5a3351397e66d9c887b30b565a21f20838da43fcb70d1ed78b7cd9415a31d8。
- 处置依据。复验 V22 原件标识及整套固定稀疏展开，既有局部方法和全局依赖范围一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T19:25:04+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@059db34d72f78269353b1535cb72e9ccc964095d4facaff22f9f435102d7c1e1。
- 处置依据。补入固定两星输入的 Rédei 组合检查，原有局部方法与全局点供应前提保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T19:45:39+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@89e5ad2ab48fa86c9c633bcaf9a595a56891e1079c2d28c4fd296e37799c2075。
- 处置依据。拆清 V22 前向候选链的算术桥接前提，原有两星与有限证书接口保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T20:02:50+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@b5547b1bd4911002e82c2b02d7087068956c7a1f3d999cdca545f122c4e47d6c。
- 处置依据。加入预印本独立六次曲线的有限分歧接口，保留 V22 私有依赖与原有局部工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T13:53:41+08:00。dependency-rechecked。math-l21-local-to-global-lattice-certificates@ca6165cbda31498b44e718e4be6a00c95d2d511b480523ebe981a9ab96e8a3aa。
- 处置依据。补充六次曲线判别式素数支持和高度定理调用，V22 的私有输入保留候选。此条沿用该来源既有版本、定位及数学用途。

### A Finite-Exceptional Fourier Bound for Four-Cycles of Rank-Three Kloosterman Correlations

- 来源与本机版本。Sahibzada Allahyar。Zenodo v1。27 页。SHA-256 为 `293d28a3c6be4c42ace6060d0d43ca1b43d7f3be24525b00a99787ddcae03fa1`。 [登记版本](https://doi.org/10.5281/zenodo.24430590) · [固定源码 PDF](https://github.com/sahibzada-allahyar/math/blob/98dd9c9b95b22913916f6be0934da25e0c1773df/preprint/kloosterman-fourier/finite_exceptional_fourier_bound.pdf)
- 复核记录。2026-11-30T16:51:00+08:00。adopted-local。component。
- 本次依据。物理页 2–5 的 (1.1)–(1.4) 固定秩三归一化、复共轭、环面外零延拓及未归一化的正号 Fourier 变换。为小素数的指定参数实现分圆域精确系数回放。Theorem 1.1 的一致常数和异常集控制需要核实 Proposition 5.7 及 Lemmas 6.2、6.4 等证明依赖。
- 已采用构件。对给定小素数和指定频点核对四环 Fourier 值的精确系数。 [有限分圆域回放](../../math-l16-prime-sieve-certified-transfers/scripts/replay_rank_three_kloosterman.py)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l16-prime-sieve-certified-transfers@24beff985e5434704a0664bb047c228f83acc79f08b4257d8d902f16ed0352b3。
- 处置依据。Zenodo v1（27 页；DOI 10.5281/zenodo.24430590）与索引固定来源一致。物理页 2--5 的 (1.1)--(1.4) 规定 Kl3 归一化、共轭、零延拓及正号 Fourier 和；实跑 p=5 指定参数精确系数并与 50 位直接复和交叉比对，误差 4.85e-50，且零延拓与共轭检查通过。未采用 Theorem 1.1、异常集或 Proposition 5.7/Lemmas 6.2、6.4。

### Infinitely Many Small Prime Gaps of 180 or Less

- 来源与本机版本。Sahibzada Allahyar、Theodoros Yianni。Zenodo v1。34 页。SHA-256 为 `742dca88192aaf7d59506e8e2eb4e314074a14f7febcdeac420e35ae49837f7b`。 [登记版本](https://doi.org/10.5281/zenodo.24430219) · [固定源码 PDF](https://github.com/sahibzada-allahyar/math/blob/98dd9c9b95b22913916f6be0934da25e0c1773df/preprint/prime-gaps-180/prime_gaps_at_most_180.pdf)
- 复核记录。2026-11-30T16:44:00+08:00。adopted-local。component。
- 本次依据。物理页 4–5 的 Lemma 2.1 使用 39 个位移，阈值 180 下唯一超距对是两个跨度 182 的端点。逐点核对超距对与费用，并运行正余量、端点等号和额外超距对三个输入。主定理的结论还依赖 A1–A4 及数值条件。
- 已采用构件。固定有限位移集合的唯一超距对与点态费用检测。 [有限端点费用](../../math-l16-prime-sieve-certified-transfers/references/allahyar-endpoint-cost-detection.md)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l16-prime-sieve-certified-transfers@24beff985e5434704a0664bb047c228f83acc79f08b4257d8d902f16ed0352b3。
- 处置依据。Zenodo v1（34 页；DOI 10.5281/zenodo.24430219）与索引固定来源一致。物理页 4--5 的 Lemma 2.1 给出 39 位移在阈值 180 下唯一超距端点对 {0,182}；实跑正例得到 N=3、端点费用 1、裕量 1 和见证 (0,6)，仅端点例裕量为 0，额外长对输入被拒绝。未采用 A1--A4、Numerical、Lean 或无穷 prime-gap 结论。

### Riemann Hypothesis and Dirichlet GRH: author’s note

- 来源与本机版本。Anthropic 关联。Personal note by Anthropic researcher; not a conventional paper or official Anthropic release。4 页。SHA-256 为 `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`。 [发布入口](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- 原文位置。local PDF sha256=3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d; pp. 1–4
- 局部构件。Personal announcement/narrative by an Anthropic researcher, not an official Anthropic paper and not a proof exposition. It asserts a Lean formalization and sketches the intended theta-lift/Stepanov route.
- 依赖。The claimed RH/Dirichlet-GRH conclusion depends on the external multi-part Lean archive named on p. 1; the note supplies no theorem statement, derivation, source revision pin, or independently checked build.
- 审阅状态。hold; do not promote RH/GRH or create a mathematics tool from this note.
- 复核记录。2026-11-26T18:11:16+08:00。adjacent。context。
- 本次依据。This personal narrative asserts a formalization but gives no precise theorem statement, derivation, archive revision pin, or build record. It is not an independently usable RH/GRH proof source and creates no mathematics tool.。定位。Physical pp. 1--4: announcement, archive-part URLs and informal theta-lift timeline。全卷 4 页。后续条件。A future audit would need the complete version-pinned Lean archive, stated formal theorem(s), dependency manifest and an independent build; this note alone cannot support a mathematical conclusion.。

### A proof of the Applegate–Lagarias Conjecture A and the 3x+1 growth exponent conjecture

- 来源与本机版本。其他 GitHub 作者。作者公开稿。15 页。SHA-256 为 `5f1e5513421c68e2b2ccc9ae6485636499a07d4dd7086b157645d278a2f556f9`。 [发布入口](https://github.com/neljaouh/ConjectureA/blob/main/paper/applegate-lagarias-conjecture-a-proof.pdf)
- 原文位置。local PDF pp. 1, 3–5, 7–11, 13 (dependency diagram, imported theorem, 3x-1 estimates, conclusion and caveat)
- 局部构件。Claims a positive-density predecessor construction for every target prime to 3, reducing positive targets to an imported 3x+1 theorem and negative targets to a parallel 3x-1 weighted inverse-history argument.
- 依赖。The paper explicitly identifies Theorem 2.2 as its only imported input and says its human-readable proofs in references \[5,6\] are unrefereed; its own Section 9 stresses that kernel checking is not independent mathematical review. The claimed growth result is consequently downstream of that unaudited input.
- 审阅状态。held — do not use either claimed resolution as a mathematical tool; the primary inverse-history proof and its Lean sources require separate, independent audit.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The claimed Applegate--Lagarias and 3x+1 conclusions are downstream of the paper's imported Theorem 2.2 and unrefereed human-readable sources. The PDF itself notes that kernel checking is not independent mathematical review, so no inverse-history result is adopted.。定位。Physical pp. 1, 3--5, 7--11, 13: dependency diagram, imported theorem, inverse-history estimates and stated caveat。全卷 15 页。后续条件。Independently audit the imported theorem and all inverse-history/Lean dependencies, then verify the positive- and negative-target reductions before treating either conjecture claim as reusable.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The claimed Applegate–Lagarias and growth-exponent conclusions are downstream of an imported positive-target theorem and a new 3x-1 predecessor argument. The author records that the human-readable upstream proofs and the new account have not been independently refereed.。定位。Physical pp. 1 and 3–5 give the dependency diagram and imported theorem; pp. 7–11 give the 3x-1 and reduction arguments; p. 13 states the independent-review caveat.。全卷 15 页。后续条件。Independently audit the imported theorem, every inverse-history estimate and the positive/negative target reductions before adopting either conjectural conclusion.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The finite 3x-1 exact-word decoder is a printed elementary lemma with an exact integer recurrence replay. It is kept strictly separate from the paper's density and 3x+1 claims。定位。Physical p. 4 (S_- notation, A(w), B_w, affine identity) and p. 6 (Lemma 3.1 decoding proof)。全卷 15 页。后续条件。None for a supplied finite root and word; predecessor-density, Conjecture A, and growth-exponent assertions still require the imported weighted inverse-path and formalization chain。
- 已采用构件。物理页 4, 6。Verify a supplied finite positive-odd 3x-1 word, not any density or 3x+1 theorem. [方法说明](../../math-syracuse-exact-words/references/syracuse-decoding.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-syracuse-exact-words@7427ce5b076b41fe8f5d888eb6d905e6bc5d35a4521fe23e5b079b4da5ef7b14。
- 处置依据。The recovered 15-page author PDF was SHA-256 rehashed exactly and physical p. 4 plus Lemma 3.1 on p. 6 were read. Exact integer replay with root 1 and word [3,1] returned source 3, orbit [3,1,1], and affine offset 11 while checking each valuation. The manuscript's imported theorem, inverse-history bounds, density claim, Lean claim, and 3x+1 consequence remain outside this receipt.

### An irrationality measure for Catalan’s constant

- 来源与本机版本。其他 GitHub 作者。作者公开稿。64 页。SHA-256 为 `b283e8c7f3b5ca61695e40c8a0ca7862765959d25502c3d0ea4d1645de1df97a`。 [发布入口](https://github.com/slitsey/catalan-irrationality-measure/tree/main/paper)
- 原文位置。local PDF p. 2 Theorem 1.1; pp. 52–53 §8 proof; pp. 17–26 modular-corank inputs; p. 54 §10 formalization
- 局部构件。Determinant irrationality-measure pipeline: integerize linear forms, prove modular corank gains, combine a local determinant upper bound with a prime-selection criterion.
- 依赖。Explicitly uses the prime number theorem and a prior OpenAI Catalan proof; the claimed kernel check is an external Lean 4 formalization, while the PDF supplies the mathematical outline and parameter bounds.
- 采用给定合格缩放和秩证书后的局部行列式估值。全文无理性测度留作来源主张。 [模素数余秩估值](../../math-openai-arithmetic-determinants/references/litsey-catalan-corank.md)

### Chebotarev Fingerprints: Identifying Degree-24 Galois Groups Without Computer Algebra

- 来源与本机版本。其他 GitHub 作者。作者公开稿。16 页。SHA-256 为 `8ab9be29e6190279d6cc7dbfcea2229308fc514afa44aa5b4535dae902844b36`。 [发布入口](https://github.com/Amey-Thakur/SAIR-FOUNDATION-FOR-SCIENCE-AND-AI-RESEARCH/blob/main/papers/II-inverse-galois.pdf)
- 原文位置。local PDF pp. 1, 9–10: abstract, asymptotic caveat, and 600-case evaluation table
- 局部构件。Abstaining statistical classifier: factor at fixed primes, score cycle-type fingerprints against sampled group profiles, and threshold the likelihood margin.
- 依赖。Chebotarev only licenses asymptotic equidistribution; labels/profiles/576,682-server corpus and Magma computations are external, and the paper expressly says no effective theorem validates 60 small primes.
- 审阅状态。held—empirical method, not a proof-producing Galois-group identification tool or a universal accuracy theorem.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The factor-at-small-primes classifier is explicitly empirical: group profiles, labels, 600-case evaluation and the 60-prime independence approximation are external. Chebotarev supplies asymptotic equidistribution, not a certified finite-prime degree-24 Galois-group identification method.。定位。Physical pp. 1--2: abstract and classifier scope; pp. 9--10: external corpus/evaluation and Table 4; pp. 15--16: stated non-effective Chebotarev limitation。全卷 16 页。后续条件。Provide exact group profiles, a source of independently verified labels, a finite-prime error theorem or a clearly bounded empirical protocol, and a rejection/abstention certificate before using the classifier beyond diagnostics.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Physical pp. 5–8 give a self-contained finite iid product-law calculation: exact supplied cycle-type laws determine the Hellinger affinity and two Bayes-error bounds. The adopted tool exposes that calculation only and never turns finite selected-prime factorizations into certified iid samples or Galois-group labels.。定位。Physical pp. 5–8, Definition 1, Definition 2, Proposition 1 and Corollary 2; p. 9 states the finite-prime iid/profile limitations.。全卷 16 页。后续条件。For a finite-prime Galois-group conclusion, independently provide exact profiles, a justified sampling model for the chosen primes, and a separate identification certificate.。
- 已采用构件。物理页 5, 6, 7, 8, 9。Exact Hellinger affinity and Bayes-error bounds for two caller-supplied finite iid cycle-type laws. The tool does not certify finite-prime Chebotarev sampling, group profiles, or Galois-group identification. [方法说明](../../math-cycle-type-likelihood-bounds/references/chebotarev-cycle-likelihood-scope.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-cycle-type-likelihood-bounds@7494556bea6144fc6a7fc54a224cf6e20bcebc9791bfc72d7e19a35999118a4e。
- 处置依据。The recovered 16-page author PDF was SHA-256 rehashed exactly and physical pp. 5–9 were read for Definitions 1–2, Proposition 1, Corollary 2, and the finite-prime caveat. The exact profile checker returned affinity 1 and both error bounds 1/2 for identical supplied laws, and affinity (sqrt(2)+sqrt(6))/4 with lower 1/2−sqrt(38−15sqrt(3))/16 and upper (sqrt(2)+sqrt(6))^3/128 for its different-law fixture. No factorization corpus, group profile, or selected-prime iid assertion was used.

### Exact Zero Detection and Compact Arithmetic Realizations for the Riemann Xi Function

- 来源与本机版本。其他 GitHub 作者。作者公开稿。208 页。SHA-256 为 `5c6d8d3e070a56576ef938c2dcfe47a7e2a8a1c6ed429612eac503b5a30ee04d`。 [发布入口](https://github.com/LeonardSEO/riemann-xi-zero-detection/blob/v1.0.0/paper/paper.pdf)
- 原文位置。local PDF pp. 1–6 abstract/contents/main-results overview; p. 9 Theorem 6; p. 17 §8 says global positivity is still missing; pp. 204–205 conclusions
- 局部构件。Conditional/diagnostic Xi workflow: compact spectral packets, Weil-form negative-index identities, and energy lower bounds detecting a hypothetical off-line zero.
- 依赖。Uses standard xi analytic continuation/zero-counting and many cited analytic-number-theory inputs; crucial global positivity/source upper bound is explicitly unproved, so no RH consequence is established.
- 审阅状态。held—retain only conditional diagnostics; reject any reading as a proof of RH, zero simplicity, or an effective zero detector without the missing global estimate.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The source records conditional/diagnostic Xi constructions, while its abstract and main-results overview explicitly leave the global bound excluding off-line modes open. No installed Xi/Weil-form skill carries the required analytic-number-theory inputs or the missing positivity estimate.。定位。Physical pp. 1, 5--6, 9, 17, 204--205: abstract, Theorems 31/97/100/106--112 overview, missing global estimate and conclusions。全卷 208 页。后续条件。Prove the paper's global positivity/source-upper-bound statement and supply an independently checkable construction of its arithmetic operators before promoting any zero-detection statement to an RH consequence.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The manuscript explicitly leaves several global bounds open that would exclude off-line Xi zeros. Its local packet and energy constructions do not supply the missing all-height arithmetic upper bound or a finite zero detector.。定位。Physical pp. 5–6 give the claimed mechanisms, p. 17 identifies the missing global positivity step, and pp. 204–205 enumerate the still-open sufficient estimates.。全卷 208 页。后续条件。Prove one of the global upper bounds listed in the conclusion and verify the full analytic chain from arithmetic source to the Xi/Weil-form conclusion.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The v1.0.0 author manuscript presents conditional Xi packet/energy diagnostics but explicitly leaves the global positivity/source-upper-bound mechanism needed to exclude off-line modes unproved。定位。Physical pp. 5--6 (claimed mechanisms), p. 17 (missing global positivity), and pp. 204--205 (remaining sufficient estimates)。全卷 208 页。后续条件。Prove one stated global upper bound and audit the full arithmetic-source-to-Weil-form analytic chain before exposing a zero-detection conclusion。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。The manuscript contains a self-contained finite mesh-to-polynomial gate (Theorem 12 and Corollary 13) for its theta defect, distinct from its unresolved global positivity claim. A nearby public primary degree-10 Arb certificate was pinned by commit and actually replayed; it passed its endpoint-moment, rational-comparison, and finite-radius assertions, while its scope was retained。定位。physical pp. 15--17 (Theorem 12, Corollary 13, and the explicitly missing global step); separate pinned public degree-10 certificate recorded in the adopted reference。全卷 208 页。后续条件。To certify a concrete Xi/theta rectangle beyond the replayed degree-10 radius, supply certified endpoint moment envelopes, A_0 lower bounds, tail and mesh constants, and exact cover data. Global strip positivity and RH remain unproved。
- 已采用构件。物理页 15, 16, 17。Conditional finite positivity workflow for the source normalized theta defect only after supplied certified endpoint envelopes, A_0 lower bounds, tail/mesh errors, and exact cell cover. It proves neither global positivity nor RH. [方法说明](../../math-xi-theta-finite-certificates/references/van-hemert-theta-mesh-gate.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-xi-theta-finite-certificates@0c1734aabc06183d205e9b5c695460f4f77a12aae17515fb0ca606205f5c7be6。
- 处置依据。已对固定 GitHub commit 03e54ac535f5419a05f82f9ff0a4c04856e41f2e 的本地 PDF 重算 SHA-256，完全一致。实际阅读 pp.15–17：Theorem 12 的 P_m,I 下界与误差门、Corollary 13 的正裕量穷尽，以及 §8 明说全局正性仍缺失。首页虽有更强作者声称，未将其采纳为已证明结论。

### Hanna's OEIS congruence conjectures: eleven proved, three more resolved

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `73050b3d880f844b2126055a3f30225e91a8fddea42ff59614ab41f93a4e4561`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/oeis-hanna/note.pdf)
- 原文位置。local PDF pp. 1–2 theorem list/scope; pp. 4–7 formal-series proofs; pp. 8–9 Lean and attribution notes
- 局部构件。Formal-power-series congruence toolkit: differentiate functional equations in F_p\[\[x\]\], use x-adic uniqueness, and exploit dyadic/additive composition recursions.
- 依赖。Sequence definitions and historical attributions come from OEIS and cited literature; the claimed Lean proofs are external, while several direct coefficient proofs are printed locally.
- 审阅状态。candidate—local elementary congruence arguments can be distilled, while OEIS identity/version and full Lean-validation claims must remain separately checked.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The locally printed Frobenius, x-adic uniqueness and differentiated-composition arguments are concrete formal-power-series congruence proofs. They are not adopted because no active skill has the required typed formal-power-series/finite-field interface, and the claimed OEIS identities and Lean builds remain external to this PDF review.。定位。Physical pp. 3--7: Lemmas 1--3, Theorems 4--13 and written proofs; pp. 8--9: formalization scope and limitations。全卷 11 页。后续条件。For adoption, define a finite-field formal-series input schema, implement exact truncation/uniqueness checks with positive and failing fixtures, and separately verify every claimed OEIS defining equation and any Lean build.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The author preprint supplies explicit reduction modulo 2 or 3, Frobenius, formal derivative and x-adic uniqueness arguments for thirteen named equations, but a reusable tool requires a typed finite-field formal-series specification and distinct treatment of its OEIS identification claims.。定位。Physical pp. 1--2 table of equations and pp. 3--7 theorem proofs; pp. 8--9 distinguish Lean mathematics from OEIS metadata.。全卷 11 页。后续条件。Specify a finite-field formal-series input schema and independently verify the selected defining equation, normalization and coefficient conclusion before extracting a general congruence checker.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Author manuscript v2 (7 Nov 2026; 11 physical pages; no journal/preprint identifier stated). Physical p. 4 prints Frobenius, x-adic uniqueness, and a characteristic-two fixed-point support lemma. The distilled finite checker verifies F=x+F(x^p) on an exact finite prefix; p=2,N=32 has support [1,2,4,8,16,32]。定位。physical p. 4: Frobenius, x-adic uniqueness, and characteristic-two fixed-point support。全卷 11 页。后续条件。The finite recurrence checker does not identify OEIS sequences, prove all thirteen named conclusions, or verify Lean claims. Any infinite statement still requires its defining equation and a separate x-adic uniqueness proof with hypotheses checked。
- 已采用构件。物理页 4。Exact finite coefficient-window checks for the typed recurrence F=x+F(x^p) over a prime field; no OEIS identification or infinite named theorem. [方法说明](../../math-finite-field-formal-series-congruences/references/hanna-frobenius-xadic-congruence.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-field-formal-series-congruences@07317bf669cb38a937e197aced71f27ed39974eee5556029661839864eea0635。
- 处置依据。已重算 SHA-256（496,229 bytes）一致；作者稿 v2（2026-11-07）物理页 4 实际读到 F_p[[x]] Frobenius、x-adic 唯一性与 F=x+F^2 的二幂支撑。有限精确回放 p=2,N=64 的 support=[1,2,4,8,16,32,64]、exact_window=True；未推广为 OEIS 无穷断言或 Lean 声称。

### Irrationality measures from Löwner determinants

- 来源与本机版本。其他 GitHub 作者。作者公开稿。73 页。SHA-256 为 `c53187157e4e46ac2f75d33e55566fa727cfc218533916337c200ffad3f19c34`。 [发布入口](https://github.com/slitsey/catalan-irrationality-measure/tree/main/paper-trigamma)
- 原文位置。Author-hosted 73-page manuscript; PDF pp. 2–16, Theorems 1.1–1.6 and determinant setup; no archival identifier stated in the local copy.
- 局部构件。Rectangular Löwner-determinant framework for rational approximants to digamma/trigamma combinations.
- 依赖。Needs exact finite-difference identities, rational shifts and frames, prime-by-prime denominator bounds, Hermite interpolation nonvanishing, and a geometry-specific logarithmic-energy decay certificate; the stated bounds are for named planes and special points only.
- 采用有限正原子 Gram 特例，保留原文复测度与插值非零性的条件。 [Löwner 差商与正原子 Gram](../../math-openai-arithmetic-determinants/references/loewner-divided-difference-audit.md)

### November addendum to Exact Zero Detection and Compact Arithmetic Realizations for the Riemann Xi Function

- 来源与本机版本。其他 GitHub 作者。作者公开稿。3 页。SHA-256 为 `29f905db5fd468064d3b6d2e807ce02fdcb867c5566bb411520a6996dc91c296`。 [发布入口](https://github.com/LeonardSEO/riemann-xi-zero-detection/blob/main/paper/addendum.pdf)
- 原文位置。Author-hosted addendum, 24 Nov 2026, PDF pp. 1–3, Theorem 1; no journal/preprint identifier stated.
- 局部构件。Conditional transfer from prime-power-window control to fixed-band Möbius energy bounds.
- 依赖。Assumes P(a), imports the one-sided interval lemma and (FB1)/(FB2)/(FB4) from the October preprint, and requires 0&lt;a&lt;b&lt;1/2 with fixed q,H,h. It proves neither P(a) nor RH.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The three-page addendum proves only a conditional transfer from P(a), while importing its one-sided interval lemma and (FB1)/(FB2)/(FB4) from the October manuscript. It neither proves P(a) nor RH, and no finite self-contained checker is supplied.。定位。Physical pp. 1--3: Theorem 1, hypothesis P(a), imported (FB1)/(FB2)/(FB4), and stated parameter restrictions。全卷 3 页。后续条件。Prove P(a), independently audit every imported October lemma, and supply the fixed q,H,h/a,b range before any Möbius-energy conclusion is used.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The three-page addendum transfers P(a) to an energy estimate only after importing a one-sided interval lemma and (FB1)–(FB4)/(FB6) from separate manuscripts. Its claim of an external RH resolution is not an independently usable premise in this corpus.。定位。Physical pp. 1–3, especially Theorem 1 and its use of P(a), the imported October identities, and the stated external references.。全卷 3 页。后续条件。Supply an independently checked proof of P(a), the interval lemma, and each quoted fixed-band identity with its q, H, h and a,b hypotheses.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The three-page author addendum only transfers the stated P(a) hypothesis through an imported one-sided interval lemma and fixed-band identities; it supplies neither P(a) nor an independent finite checker for the quoted analytic inputs。定位。Physical pp. 1--3, Theorem 1, its P(a) premise, parameter restrictions, and imported October identities。全卷 3 页。后续条件。Independently establish P(a), the interval lemma, and every imported FB identity with its q,H,h,a,b hypotheses。
- 复核记录。2026-11-26T20:08:24+08:00。held。dependency。
- 本次依据。The three-page addendum transfers P(a) only after importing a one-sided interval lemma and fixed-band identities, and attributes the decisive arithmetic assertion to external material rather than supplying a reproducible certificate。定位。physical pp. 1--3 (P(a), Theorem 1, imported FB identities, and references)。全卷 3 页。后续条件。Provide a versioned proof/certificate of P(a), the interval lemma, and FB1--FB6 with fixed q, H, h before using the energy conclusion. The manuscript's RH attribution is not an independent local proof artifact。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。The addendum's Mellin-contour/Plancherel step is a distinct conditional transfer from a caller-supplied continuation and L2 boundary value to an endpoint energy bound. It is usable without accepting the external P(a) premise or the manuscript's RH attribution。定位。physical pp. 1--2 (Theorem 1, contour shift, and Hilbert-space Plancherel step)。全卷 3 页。后续条件。For a concrete source, independently establish the Mellin continuation, equality with the original projected source, and L2 boundary norm on Re z=b. The addendum's P(a), one-sided interval lemma, and imported FB identities remain external dependencies。
- 已采用构件。物理页 1, 2。Conditional only: when the exact fixed-band source, a continuation to Re z=b, equality to the original source, and an L2 boundary value are supplied, transfer them to the source's endpoint energy O(Y^(2b)) bound. It neither proves P(a), a zero-free region, nor RH. [方法说明](../../math-zeta-arithmetic-estimates/references/van-hemert-fixed-band-mellin-transfer.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-zeta-arithmetic-estimates@62bc7a6afac976e7659a2b67a6eaa859353389b0f70203ac68944ad82cef556b。
- 处置依据。已重算固定 GitHub PDF 的 SHA-256，完全一致。pp.1–2 明确把 P(a)、单侧区间引理和 FB1–FB4 等作为输入；因此只保留条件性 Mellin–Plancherel 步骤，不声称该文证明 P(a)、零自由半平面、任意源的界或 RH。未提供可独立运行的有限证书。

### On some positivity properties of the Riemann Xi function

- 来源与本机版本。其他 GitHub 作者。v3 · 作者公开原稿。53 页。SHA-256 为 `d3cd19f47a11051eb024ca7f81e9f7c799c1e407ad076a3f3854975873fdcab4`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/riem-xi/v3/riem-xi-v3.pdf)
- 原文位置。arXiv:2611.02944v1; Sra author preprint v3 dated 2 Nov 2026; local PDF pp. 1–53, Theorems 1.1–1.3 and Appendix C certificates.
- 局部构件。Signed-perturbation and moving-frame method for finite Pólya-frequency orders of reciprocal-Xi densities.
- 依赖。Relies on published critical-line verification through the stated height, selected zero enclosures, directed Arb interval calculations, exact covers, and particular reciprocal-Xi normalization. PF_{k*} is finite; no RH proof or extension of verified zero height follows.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The paper has a narrow finite-order reciprocal-Xi positivity route, but its large PF order depends on a published verified-height input, selected zero enclosures, directed Arb calculations and exact covers. These certificate payloads are not in a current reusable skill and the finite PF statement is not RH.。定位。Physical pp. 1--3: Theorems 1.1--1.3 and verified-height premise; pp. 44--46: Lemmas C.23--C.26 and interval-certificate route。全卷 53 页。后续条件。Export the Arb interval certificates, zero-enclosure source/version and exact covering data; then independently replay each differential-sign inequality before creating a finite PF-order checker. Keep the result distinct from RH.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The finite high-order Pólya-frequency statement depends on a verified zeta-height source, selected zero enclosures, directed Arb intervals and exact covers that are not exported as a reusable certificate.。定位。physical pp. 1--4 and 44--46, Theorems 1.1--1.3, verified-height premise and Appendix C route。全卷 53 页。后续条件。Preserve the referenced zero data and interval-cover payload, then replay every directed differential-sign inequality. Keep finite PF order distinct from RH.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The finite reciprocal-Xi Pólya-frequency statements depend indispensably on external verified-zero heights, selected enclosures, directed Arb intervals, and exact cover data that are not exported as a reusable local certificate。定位。physical pp. 1--4 (Theorems 1.1--1.3 and verified-height premise); pp. 44--46 (Appendix C interval-certificate route)。全卷 53 页。后续条件。Pin the zero-data version, Arb inputs/output intervals, and covering payload; then replay every directed differential-sign inequality. Keep any finite PF-order conclusion distinct from RH。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。The v3 appendix describes a large finite PF-order protocol and coverage parameters, but the selected-zero list, component records, directed interval output, and assembly payload required to replay it are absent from the local PDF。定位。physical pp. 1--4 (scope); pp. 44--53 (Appendix C protocol, intervals, and cover summary)。全卷 53 页。后续条件。Pin the complete certificate data and executable environment, regenerate each zero enclosure and signed matrix bound, then verify the 683-piece cover and tail record. Any finite PF conclusion must remain distinct from RH。
- 复核记录。2026-11-26T20:37:23+08:00。hold。dependency。
- 本次依据。The v3 PDF describes the finite order-256/PF certificate but omits the selected-zero indices, component records, interval enclosures, and assembly payload. The public source directory was pinned and inspected; it contains only the PDF and timestamp proof, so there is still no replayable certificate artifact。定位。physical pp. 44--53 (Appendix C certificate protocol, records required, and coverage table)。全卷 53 页。后续条件。Publish or obtain the exact factor/index list, outward interval records, preconditioners, 683-piece cover, and assembly program; regenerate all zero and matrix checks before adopting the high-order PF statement. Keep it separate from RH。
- 复核记录。2026-11-26T21:06:57+08:00。hold。dependency。
- 本次依据。The local 53-page v3 PDF and the current public repository commit cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e were rechecked. v3 exports only riem-xi-v3.pdf and its timestamp, whereas physical pp. 50 and 53 say its order-256 component needs a certificate-selected list of 270 zero indices, outward Arb enclosures, signed-matrix data, and an exact 683-piece cover. Those payloads remain absent. A hash-verified v1 code directory is present and was independently replayed, but it certifies a different, lower-order conditional PF_10 computation and cannot authenticate v3's claimed PF_1810540931075 conclusion。定位。Local physical pp. 1--4, 50, and 53; public preprints/riem-xi/versions.json and tree at cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e; bounded v1 replay recorded in skills/math-xi-theta-finite-certificates/references/sra-riem-xi-v1-pf10-replay.md。全卷 53 页。后续条件。Publish a v3-specific immutable certificate package: selected zero indices and their Arb version/inputs, all directed interval and signed-matrix outputs, dyadic/rational cover records and assembly audit, plus a runner and manifest. Then replay it against the exact v3 source; separately retain the published critical-line verification through the stated height as an external hypothesis。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。A self-contained exact sublemma used by the physical-p.50 certificate pipeline was isolated and independently checked: a fixed lower-triangular congruence with nonzero diagonal multiplies each leading principal determinant by a positive square. The direct rational replay covers strict positive/negative and zero leading minors. The adoption is only this conditional sign-transfer gate; it does not validate any v3 zero enclosure, interval calculation, cover, PF order, or RH claim。定位。Local physical p. 50, Appendix C.20 (lower triangular congruence sentence); exact replay in skills/math-xi-theta-finite-certificates/scripts/check_leading_congruence.py; public source head remained cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e on 2026-11-26。全卷 53 页。后续条件。For the source-specific v3 matrix certificate, publish its fixed dyadic basis/preconditioner, selected zero list, Arb inputs and directed outputs, signed-matrix bounds, and exact interval-cover assembly. Replaying the congruence gate alone cannot resolve the large-order PF assertion。
- 已采用构件。物理页 50。Exact leading-principal-minor sign transfer under caller-supplied lower-triangular L with nonzero diagonal and caller-certified A. It does not certify L/A for Sra v3, evaluate Xi, or establish any PF or RH claim. [方法说明](../../math-xi-theta-finite-certificates/references/sra-leading-congruence-gate.md)。
- 复核记录。2026-11-30T17:30:00+08:00。adopted-local。component。
- 本次依据。v3 和作者公开库固定提交 `cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e` 已再次核对。物理页 50、53 所述的高阶组件仍缺 270 个选定零点索引、二进尺度预条件、定向 Arb 输出和 683 块覆盖记录。已运行的严格有理数脚本仅验证一般的下三角合同变换如何保持各阶主子式符号，并不重放 v3 的输入。定位。Physical pp. 50, 53；本机 SHA-256 `d3cd19f47a11051eb024ca7f81e9f7c799c1e407ad076a3f3854975873fdcab4`；固定公开目录树。全卷 53 页。后续条件。发布选定索引、预条件、Arb 输入和定向输出以及覆盖组装记录，再逐项重放矩阵和区间不等式。有限 PF 阶数仍不能导出 RH。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-xi-theta-finite-certificates@0c1734aabc06183d205e9b5c695460f4f77a12aae17515fb0ca606205f5c7be6。
- 处置依据。Sra v3/arXiv:2611.02944v1《On some positivity properties of the Riemann Xi function》物理页50的下三角合同构件；严格有理回放含正、负和零主子式，逐阶保持符号。原稿页50、53所需270个零点索引、预条件、定向 Arb 输出与683块覆盖记录未随 PDF 提供，故不重放其 PF 阶数。

### Sharp order-four sign regularity of a Jacobi theta kernel

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。11 页。SHA-256 为 `174241481c47fe7a7228ee173d9784e68f8b2f4223ee3b83e19cfc9553bf02a0`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/csordas/v1/csordas-v1.pdf)
- 原文位置。csordas-v1.pdf, pp.1-10, Thms.1.1-1.4
- 局部构件。Wronskian-to-Hankel-minor transfer and claimed order-4 theta-kernel signs.
- 依赖。v1 preprint; compact signs and sharp failure depend on interval enclosures and Assumption 1.5; no code rerun.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The v1 preprint reduces the order-3/4 Wronskian claims to computer-assisted tail and interval signs, but explicitly adopts an interval-arithmetic trust model; no supplied certificate or independent replay was located.。定位。physical pp. 1-2 (claim and kernel); p. 4 (reduction and Assumption 1.5)。全卷 11 页。后续条件。Obtain and rerun the exact Python/SymPy/mpmath.iv sign certificate, then check the Wronskian-to-Hankel-minor reduction under its stated normalization.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The Wronskian-to-Hankel reduction is readable, but the order-three and order-four theta signs rely on a computer-assisted interval certificate and its stated trust model. No certificate source was supplied for replay.。定位。Physical pp. 1--4, Theorems 1.1--1.2, Lemma 2.2, and Assumption 1.5.。全卷 11 页。后续条件。Obtain and rerun the exact SymPy and mpmath.iv program, then check the normalization in the Wronskian-to-minor transfer.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The local 11-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. The repository supplies version metadata and the PDF, but no interval program or certificate for the order-three/four signs or the sharp order-five failure。定位。physical pp. 1-4; public preprints/csordas/v1/versions.json。全卷 11 页。后续条件。Obtain and replay the exact interval-arithmetic and tail-bound certificate, then check the Wronskian-to-Hankel normalization。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。The source contains exact algebraic transfer lemmata from caller-certified Wronskian signs to Hankel-kernel reverse regularity, independently usable without accepting its unavailable compact interval sign computation。定位。physical pp. 2--5 (definitions, Lemmas 2.1--2.2, and interval-trust boundary)。全卷 11 页。后续条件。For the theta-kernel signs themselves, obtain and rerun the mpmath.iv/SymPy certificate with all tail and interval data; the adopted transfer does not establish any Wronskian premise。
- 已采用构件。物理页 2, 3, 4, 5。For a caller-supplied C^(2q-2) function with independently certified strict signed Wronskians, transfer to strict reverse regularity of s(x+y). The source theta signs and fifth-order witness are not adopted. [方法说明](../../math-xi-theta-finite-certificates/references/sra-wronskian-hankel-transfer.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-xi-theta-finite-certificates@0c1734aabc06183d205e9b5c695460f4f77a12aae17515fb0ca606205f5c7be6。
- 处置依据。Sra v1 作者预印本《Sharp order-four sign regularity of a Jacobi theta kernel》物理页2--5的 Lemmas 2.1--2.2 给出 Wronskian 到 Hankel 逆正则性的条件传递；实际抽取的是该代数/切比雪夫条件引理。其 θ 核四阶符号、区间算术及五阶失败仍无本地证书回放，不能推出 RH。

### Simple critical zeros in a weighted family of Dirichlet L-functions

- 来源与本机版本。其他 GitHub 作者。作者公开稿。74 页。SHA-256 为 `e68819fb5cb25397d5125d744149f0af917510f505a6287650093ba91c313614`。 [发布入口](https://github.com/nic410/dirichlet-critical-zeros/blob/main/paper/main.pdf)
- 原文位置。dirichlet-critical-zeros.pdf, pp.1-10/Table 2; 28-45; 59-67
- 局部构件。Time-integrated majorant plus weighted Farey/Toeplitz large-sieve proof architecture.
- 依赖。Author manuscript; needs stated weights, classical/cited zero-density inputs and claimed rational/Lean/interval certificates; none rerun.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The 0.9322-epsilon simple-zero proportion is a preprint claim whose route combines a positive Toeplitz majorant/large sieve with classical inputs; the stated finite-height thresholds are enormous and no replayed majorant or dependency audit accompanies this screening.。定位。physical p. 1 (Theorem 1.1 claim); p. 3 (two proof routes); p. 5 (finite-height threshold discussion)。全卷 74 页。后续条件。Pin the cited large-sieve and form-factor inputs, then independently reproduce the Toeplitz-majorant inequality and certified optimization before extracting a scoped zero-density tool.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The 74-page September 2026 author manuscript gives a precise weighted-family theorem, but its claimed theorem-level verification depends on an unavailable Lean development and ancillary exact-rational and interval programs. The paper's principal analytic step still requires checking the all-vector positive Toeplitz majorant and its large-sieve constant, together with the cited zero-density input.。定位。physical pp. 1--5 state the weighted scope and theorem; p. 4 distinguishes formal and computer-assisted inputs; pp. 14--15 give the per-character certificate; pp. 43--45 require ancillary rational and interval certificates; Table 2 on pp. 4--5 lists the dependency chain。全卷 74 页。后续条件。Pin and execute the paper's Lean source plus certify.py, ctplus_arb.py and their input/output certificates. Then audit the correspondence of the formal statement with the weighted family, and independently check the Toeplitz-majorant and large-sieve hypotheses before extracting a reusable zero-density component.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The source states an explicit exact rational finite-cell evaluation of its compact variational functional. A checker now verifies caller-supplied normalized even step data and returns only the resulting lower bound p(C)>=2-Q。定位。Physical p. 2, equation (1.3), and p. 43, Lemma 7.1 and Proposition 7.3 finite-cell formula。全卷 74 页。后续条件。None for the finite functional evaluation; the manuscript's family-zero proportions require its separate large-sieve, form-factor, and limiting arguments。
- 已采用构件。物理页 2, 43。Exact evaluation for supplied rational normalized step data, not variational optimization or zero-density claims. [方法说明](../../math-l03-rational-and-interval-certificates/references/dirichlet-step-variational-certificate.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l03-rational-and-interval-certificates@b11dfaed632590e4c71d49a73d59a3f56c6c7e455faa5d244909f4eca4fd59c0。
- 处置依据。已重算固定 GitHub PDF 的 SHA-256，完全一致。pp.2–3 将大筛/Toeplitz 与加权 Farey 路线分开陈述；p.43 给出 C 依赖的 Q_{F_C} 和有限步函数接口。故采纳范围限于精确有限求值；Lean、辅助程序、Toeplitz-majorant、大筛、form-factor 与极限论证均未重放。

### Some positivity properties of Riemann Xi under smoothing

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。35 页。SHA-256 为 `f617cae40dd4b1787bd7d305b01d5ee67c1f384e747ba26105a17913369cd031`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/riem-xi-smoothing/v1/riem-xi-smoothing-v1.pdf)
- 原文位置。riem-xi-smoothing-v1.pdf, pp.1-9, Prop.2.2/Thms.2.3-4.1
- 局部构件。Exact CM criterion through positivity of the smoothed zero profile.
- 依赖。v1 preprint; prime/height improvements require explicit-formula bounds and verified-zero data; no enclosure rerun and no RH proof.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The stated complete-monotonicity conclusion at half-variance pi^2/288 depends on a computer-assisted Guinand-Weil/primes certificate with directed-rounding quadrature and tail bounds; it is not independently replayed here.。定位。physical pp. 1-2 (smoothing definition and claimed widths); p. 5, Theorem 2.5 and proof summary。全卷 35 页。后续条件。Recover the certificate inputs and rerun its directed interval proof, including the prime-power cutoff and x>=60 tail, before adopting any CM implication.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The hyperbolic-secant shifted-density formula gives a bounded strip-smoothing interface. Its pointwise positive formula and the profile-to-Laplace transformation are explicitly stated, with convergence retained as a caller premise for a new infinite family.。定位。physical pp. 3--5, Proposition 2.2, Theorem 2.3, and Lemma 2.4。全卷 35 页。后续条件。Prime-based width improvements require the directed certificate inputs. A zero-family application needs its strip bound, pairing, and convergence justification.。
- 已采用构件。物理页 3, 4, 5。Strip Poisson smoothing under caller-supplied pairing and convergence conditions, excluding narrower computational certificates. [方法说明](../../math-strip-poisson-smoothing/references/strip-poisson-smoothing.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-strip-poisson-smoothing@cefe07b45553f3033633b7a40f8ae8bd3228097081bbe5f1e7aadd0aeb88610e。
- 处置依据。复算 SHA-256 一致。物理页 2--4 的 Proposition 2.2 与 Theorem 2.3 明确给出 p_K/P_K 的 CM 判别及仅用临界带时 a>=1/2 的 Poisson 基线（半方差 1/8）；页 5 的素数改进另依赖定向舍入计算。技能仅保留调用者提供带界、配对与收敛条件时的基线陈述，未重放零点或素数证书。

### The decomposition lengths of a numerical semigroup form an interval

- 来源与本机版本。其他 GitHub 作者。作者公开稿。9 页。SHA-256 为 `528fe7e19805ae7af8a83eb6c88d437e0413b0d764c439e942ca74b1dd4299c9`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/numerical-semigroup-lengths/note.pdf)
- 原文位置。pp. 2–6, Theorems 1–2; Lemmas 2, 5–7
- 局部构件。Special-gap cover characterization plus normalizing exchange: replace a nonnormal irreducible oversemigroup by a same-Frobenius exchange and at most one repair, with a strictly decreasing integer potential; normal decompositions have r(S) parts.
- 依赖。Author GitHub preprint. Requires a numerical semigroup, irreducible oversemigroups, and the special-gap covering lemma of Rosales–García-Sánchez. The claimed Lean replay and its kernel were not independently replayed.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。This short author preprint states an attractive normal-form/exchange route for decomposition lengths, but the universal special-gap cover and each repair exchange are not formally or independently checked in this pass.。定位。physical p. 1 (Theorem 1 and exchange summary); p. 2 (definitions and theorem statement); p. 4 (normal form/exchange setup)。全卷 9 页。后续条件。Verify the special-gap cover lemma and replay the normalizing/replacement exchange on finite numerical semigroups; a formal Lean artifact would be an acceptable alternative.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The normalizing exchange relies on the special-gap cover lemma and source-specific irreducible-oversemigroup conventions. These dependencies were not independently established in this bounded review.。定位。Physical pp. 1--2 statement and definitions, pp. 3--5 normal form and exchange argument.。全卷 9 页。后续条件。Verify the special-gap cover lemma and replay the replacement/repair exchange on finite numerical semigroups before extracting an interval-of-lengths tool.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。Local manuscript (9 physical pages; publication status not verified here). A reusable component needs explicit numerical-semigroup input conventions and an independently verified gap-filling lemma; neither was completed in this review。定位。physical pp. 1,3,6: interval statement and factorization-length proof route。全卷 9 页。后续条件。Write a bounded factorization-length enumerator with positive and gap fixtures, then audit the interval proof separately。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Author manuscript dated 20 Nov 2026; no publication identifier was verified. Physical pp. 1--5 define irredundant intersections and the special-gap proof route. A direct finite gap-set enumerator independently validates all oversemigroups, irreducibility, and irredundant intersection lengths; on the source p. 6 example with gaps {1,2,3,5,6,7}, it obtains exactly lengths [2,3]。定位。physical pp. 1,3--5: decomposition definition, special-gap cover criterion, and exchange route; p. 6 printed example。全卷 9 页。后续条件。Adoption is an exact finite enumerator only. The universal interval theorem, special-gap cover characterization, normalizing exchange, claimed Lean proof, and every unbounded semigroup input remain separate proof dependencies。
- 已采用构件。物理页 1, 3, 4, 5, 6。Exact finite enumeration of irreducible-oversemigroup irredundant decomposition lengths from a caller-supplied gap set; no universal interval theorem. [方法说明](../../math-two-generator-graded-semigroup-certificates/references/numerical-semigroup-special-gap-lengths.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-two-generator-graded-semigroup-certificates@ea23f5b091edd3cc1409f0576b4c6b4635135b4e5be0d6257f5699e23b7c6478。
- 处置依据。Dong，2026-11-20 作者稿《The decomposition lengths of a numerical semigroup form an interval》物理页1--5给出不可约超半群交分解和 special-gap 路线；有限 gaps={1,2,3,5,6,7} 穷举得 15 个超半群、不可约长度集 {2,3}（连续）。不采纳全文任意数值半群的区间定理或其声称的 Lean 回放。

### The generalized Wilf conjecture for semigroups graded by a two-generated numerical semigroup

- 来源与本机版本。其他 GitHub 作者。作者公开稿。9 页。SHA-256 为 `089d5d3d8a6018278d981c4478cd14a551e12be6a66653b4a9556d8dc6ade787`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/graded-wilf/note.pdf)
- 原文位置。pp. 1–7, Corollary 1; Propositions 1–3
- 局部构件。Layer-counting certificate for T=⟨a,b⟩-graded generalized numerical semigroups: atoms are total-degree layers a,b, the below-gap region has degree at most F, and the full F−1 layer plus binomial inequalities prove d c(S)≤e(S)n(S).
- 依赖。Author GitHub preprint. Restricted to coprime 2≤a&lt;b, d≥1, and T-graded GNSs; uses Sylvester Frobenius/reflection and cited Cisto–Navarra/Bhardwaj–Cisto–Deshpande facts. Claimed Lean verification was not replayed.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。For T=<a,b> the layer-count formulas and generator description are potentially reusable, but the paper is an author preprint and its cited inputs plus claimed Lean derivation were not built or audited here.。定位。physical p. 1 (scope and claim); p. 2 (T-graded definitions and cited inputs); p. 4 (layer formulas and proof sketch)。全卷 9 页。后续条件。Verify the two-generated-semigroup layer formulas from definitions, check each cited minimal-generator input, and build the referenced Lean proof before extracting a dimension-uniform Wilf component.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。For supplied coprime a<b and dimension d, the paper gives explicit total-degree layer formulas for c, n and e. Exact integer arithmetic reproduces the parameter certificate d*c<=e*n, including the formerly uncovered example (a,b,d)=(3,4,3).。定位。Physical pp. 2--5 Theorem 1, Proposition 1 and the finite binomial inequalities in Propositions 2--3.。全卷 9 页。后续条件。The adopted command is limited to the stated two-generator total-degree-graded family. General GNS classification and the external Lean formalization are not used as runtime evidence.。
- 已采用构件。物理页 2, 3, 4, 5。Exact parameter certificate for coprime two-generator total-degree-graded semigroups only. [方法说明](../../math-two-generator-graded-semigroup-certificates/references/recent-01-graded-wilf.md)。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-two-generator-graded-semigroup-certificates@ea23f5b091edd3cc1409f0576b4c6b4635135b4e5be0d6257f5699e23b7c6478。
- 处置依据。作者公开稿 The generalized Wilf conjecture for semigroups graded by a two-generated numerical semigroup，本机记录物理页 2--5。运行 check_two_generator_graded_wilf.py 3 4 3 得 F=5、c=56、n=26、e=25 与 3c=168<=650=en，非互素输入 (2,4,3) 被拒绝。范围仅限互素双生成、总度分层的有限参数证书，不推广为一般 GNS 分类。本轮取得作者 PDF，核对字节哈希及物理页 2–5 的 Theorem 1 与 Propositions 1–3。 [原稿](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/graded-wilf/note.pdf)。

### Z is Diophantine in Q, version 21

- 来源与本机版本。其他 GitHub 作者。v21 · 作者公开原稿。833 页。SHA-256 为 `61410502c6d71bcbd7f699a697c8ea2e7a7d9ea294c61b31225f1e37754e9d47`。 [发布入口](https://github.com/elliotglazer/diophantine-z-q/blob/main/manuscripts/quartic_v21.pdf)
- 原文位置。p. 366, Theorem 1.1; p. 367, Theorem 1.2; p. 11 and pp. 26–62, Part I V21.1/V21.4–V21.5 (229-variable construction); pp. 799–821, Appendix A33–A34 (separate 222-variable family)
- 局部构件。Explicit finite sum-of-weighted-squares/quadratic-equation compilation purportedly preserves rational projection while producing quartic Diophantine definitions.
- 依赖。833-page v21 project manuscript. Theorem 1.1 depends on many external arithmetic/modularity/height inputs and author-specific supporting proofs; Theorem 1.2 has an explicitly ineffective N0, while N≥53 is only a coefficient threshold. This bounded review cannot certify the dependency chain.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。Version 21 is an 833-page preprint asserting a Diophantine definition with a very large multi-part dependency chain; its displayed quartic construction explicitly inherits prior project constructions and is far outside a bounded local proof audit.。定位。physical p. 1 (global claim and scale); p. 4 (multi-part table of contents/dependencies); p. 11 (inherited explicit quartic construction)。全卷 833 页。后续条件。First produce a dependency graph and isolate a small fully specified polynomial/lemma with independently checkable rational semantics; do not transfer the global Z-in-Q conclusion meanwhile.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The local v21 original is an 833-page dependency-heavy project manuscript. The displayed global Diophantine conclusion and quartic constructions inherit many arithmetic, modularity, and height components outside this bounded source review.。定位。physical pp. 1--4, project claims and dependency table。全卷 833 页。后续条件。Build a dependency graph and isolate one fully specified polynomial transformation whose rational projection semantics can be independently checked before adopting a component.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The local 833-page v21 PDF exactly matches the public repository copy at revision 964d7dd71f253091dbc5eac793b78cc56d1fcc73. The repository makes the manuscript and extensive project material available, but the displayed global conclusion still has a large arithmetic, modularity, height, and construction dependency graph that was not independently closed in this bounded review。定位。physical pp. 1-4, 11, 26-62, 366-367 (229-variable construction and global claims), and 799-821 (separate 222-variable A33–A34 family); public manuscripts/quartic_v21.pdf and research/version21/。全卷 833 页。后续条件。Build and audit a dependency DAG, then isolate one fully specified polynomial transformation with independently checked rational-projection semantics before adopting any component。
- 复核记录。2026-11-26T20:08:24+08:00。held。dependency。
- 本次依据。The v21 PDF is pinned to public revision 964d7dd71f253091dbc5eac793b78cc56d1fcc73, but the recovered repository checkout is a very large dependency tree and did not yield a bounded, independently replayed rational-projection certificate. The global conclusion remains unsupported here。定位。Physical pp. 1--4 (project claims/dependency scope), p. 11 and pp. 26--62 (229-variable rows and quartic), pp. 366--367 (Theorems 1.1--1.2), and pp. 799--821 (separate 222-variable A33--A34 family)。全卷 833 页。后续条件。Complete a clean fixed-revision checkout/build, then isolate and independently check one fully specified polynomial transformation with rational-projection semantics before any Z-in-Q transfer。
- 复核记录。2026-11-26T20:37:23+08:00。candidate。dependency。
- 本次依据。The v21 PDF is byte-identical to public source commit 964d7dd71f253091dbc5eac793b78cc56d1fcc73. Its documented checker was actually replayed: it hash-verified 25 files, exactly regenerated the saved construction, recomputed syntactic bounds, and passed four finite suites. Its own report explicitly says arithmetic_theorem_proved=false and excludes rational-zero projection/global height/machine semantics, so this preserves only a source-pinned finite construction-integrity interface, not the global theorem。定位。physical pp. 1--4, 11, 26--62, 366--367 (229-variable construction and global claims), and 799--821 (separate 222-variable A33--A34 family); public commit 964d7dd71f253091dbc5eac793b78cc56d1fcc73; construction/README.md and actual evidence/zq-v21-construction-checks.json。全卷 833 页。后续条件。For an adoption, independently prove or formally check one selected rational-projection transformation; do not infer it from the finite fixtures or construction hash。
- 复核记录。2026-11-26T21:06:57+08:00。adopted-local。component。
- 本次依据。At the matching pinned v21 commit independently replayed the printed rows and coefficient expansion. All 207 normalized quadratic rows compile to the displayed 229-variable quartic with 3312 monomials. Exact check of printed TeX rejects all ten mutations. Over Q the sum of squares vanishes exactly on the common zero set of these rows。定位。Physical p. 11 and pp. 26–62, displayed 229-variable quadratic system and quartic; pp. 799–821 are instead the separate 222-variable A33–A34 family; pinned research/version21/construction package。全卷 833 页。后续条件。To identify its rational input projection with Z, separately certify the arithmetic soundness and completeness of the printed row system and the named global dependencies。
- 已采用构件。物理页 11, 26–62。Rational zero-set equivalence for the checked displayed 229-variable quadratic rows and their sum-of-squares quartic. Physical pp. 799–821 are retained only as the separate 222-variable A33–A34 family. Global input-projection completeness and soundness remain separate. [方法说明](../../math-l19-coordinate-ring-certificates/references/v21-quartic-compilation-ledger.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l19-coordinate-ring-certificates@a3e25dfd3376e799e37b7cbb31e25b908e9b467071f4483a6f87cce6cac4e119。
- 处置依据。已重算 SHA-256 一致。v21 作者预印本实际物理 p.11 给出 229 变量、207 行、3312 单项式的有限构造；pp.26–62 列出行表和展开说明。固定源码回放 verify229/check_printed/verify_arithmetic：207 行、229 变量、3312 项，10 个篡改均被拒，N=15 的有理正余量为 196519/1365000。仅采用已打印行的有限编译/平方和零集接口；不采用 Z 在 Q 中的投影结论。索引现写的 pp.799–821 实为 222 变量 A33–A34，定位与 229 行构造不符。

### A roadmap of the claimed Lean proof of the Riemann hypothesis and GRH for Dirichlet L-functions

- 来源与本机版本。黎曼假设导读。导读。23 页。SHA-256 为 `115571f7519dc0a24d6414091fe07a0f1f090112708b5a2100e83a8e05c749bb`。 [发布入口](https://peabrane.github.io/)
- 原文位置。local PDF sha256=115571f7519dc0a24d6414091fe07a0f1f090112708b5a2100e83a8e05c749bb; pp. 1, 3–6, 15–18
- 局部构件。RH introduction/reading guide, not a proof. It maps a claimed Lean dependency chain from windowed Landau estimates through forced divisibility, slope/covolume/trace inputs to RH/Dirichlet GRH.
- 依赖。p. 1 and p. 3 explicitly say the authors did not build the development and make no correctness claim; p. 15 identifies unproved high-risk arithmetic inputs. The dependency is the massive external Lean archive, whose comparator build was still pending in the guide.
- 审阅状态。exclude from proof evidence; retain as an audit roadmap only, with RH/GRH strictly unendorsed.

### The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function

- 来源与本机版本。黎曼假设导读。v2 解释草稿。265 页。SHA-256 为 `b49de5037af55c6df66843db710332a358c4eb1d2799581c673cd2ea17e8ea40`。 [发布入口](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
- 原文位置。local PDF sha256=b49de5037af55c6df66843db710332a358c4eb1d2799581c673cd2ea17e8ea40; pp. 1–6, 193–208, 223–261
- 局部构件。RH explanatory working draft, not an independently complete proof. It proves/reduces some analytic pieces but states that the central inequality (M) is quoted and then reduced to thirteen hypotheses.
- 依赖。pp. 1–3 and 5 state that none of the thirteen hypotheses is proved outright in the draft; they include theta-kernel integrality/divisibility, covolume, trace-formula, Galois-cohomology, map/weight, and scale inputs. The underlying Lean archive was not built or independently audited.
- 审阅状态。hold as conditional exposition; do not promote RH or distill it into a theorem tool. The explicit blocker is the unproved (M) input chain, not merely lack of prose polish.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。This working draft itself says the main inequality (M) is not proved in the text and identifies thirteen hypotheses/Lean-sourced inputs; it cannot supply a human-audited RH transfer component in its current form.。定位。physical p. 1 (working-draft claim); p. 3 (M not yet proved in text); pp. 28-30 (remaining hypotheses and source limitations)。全卷 265 页。后续条件。Obtain a pinned Lean checkout and run its kernel build, then map the formal theorem to the intended analytic statement and separately audit the cited external theorems before any extraction.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The working draft explicitly disclaims a complete proof of its main inequality (M), but it supplies a self-contained proof of the narrow one-sided Mellin transfer from a smoothed prime-power upper bound on arbitrarily large full intervals to zero exclusion. That transfer is reusable and is kept independent of the unproved RH route.。定位。physical pp. 5--7 define G and F and state the one-sided criteria; pp. 30--31 give the differentiated-kernel proof on intervals; pp. 1--3 and 193--208 state that (M) and the hypotheses remain unproved in the draft。全卷 265 页。后续条件。For any use, provide the exact Mellin identity, pole accounting, and a rigorously uniform interval upper bound in the stated normalization. The broader RH claim still requires a pinned Lean build and verification of all thirteen hypotheses and their external sources.。
- 已采用构件。物理页 5, 6, 7, 30, 31。Scoped reference only: transfer a supplied uniform upper bound for the stated smoothed prime-power remainder on arbitrarily large full intervals to a zeta zero-exclusion half-plane. It does not prove the draft's inequality (M), the thirteen hypotheses, or RH. [方法说明](../../math-openai-arithmetic-determinants/references/rubinstein-one-sided-mellin-interval.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-statement-rechecked。math-openai-arithmetic-determinants@d3b3870aeaf4a7841a0dbc842b0a6f9ace2f8e99448dfdc0401f33a1de993eef。
- 处置依据。The exact University of Waterloo version-2 working draft was rehashed and read at physical pp. 5–7 and 30–31. This is not a formally published source: its primary host labels it a working draft, and the separately indexed Hexagon v1 is not byte-identical to this v2 file. The stated one-sided Mellin/long-interval transfer was read, but no finite executable check was run in this recovery. The document explicitly leaves (M), thirteen hypotheses, and the broader RH route unproved.

## 图论、组合概率与离散结构

### The Aaronson–Ambainis conjecture on influences

- 来源与本机版本。Anthropic 关联。PSI publication using a non-public Anthropic model; adjacent to A28, not an Anthropic publication。60 页。SHA-256 为 `7b411d8daf83c29a4a613e8c19f3d82810deff82f413f25b8cd52285ae9ea87d`。 [发布入口](https://psi.inc/research/aaronson-ambainis/index.html)
- 调用入口。[probability-boolean-fourier-invariance](../../probability-boolean-fourier-invariance/references/walsh-multilinear-bridge.md)。
- 原文位置。local PDF sha256=7b411d8daf83c29a4a613e8c19f3d82810deff82f413f25b8cd52285ae9ea87d; pp. 1–2, 5–14, 18
- 局部构件。Related PSI paper (not Anthropic publication): claims a polynomial influence lower bound (Theorem 1.1/Corollary 1.2) and an AI-produced Lean formalization. The readable route runs bijection theorem → determinant/antipodal/all-pairs inequalities → row bound → averaging.
- 依赖。The conclusion relies on the detailed combinatorial lemmas and the cited/linked PSI Lean repository; pp. 1–2 report kernel checking but this audit neither inspected the complete proof chain nor built the stated Lean revision.
- 审阅状态。hold as a related preprint/formalization claim; no reusable theorem skill until statement-to-source and pinned Lean replay are independently audited.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The paper states a strong low-degree influence bound and says it has a Lean formalization, but the referenced external repository, exact revision, and kernel build were not available in this local screening; the current Boolean-Fourier skill does not contain this exact checked result.。定位。physical p. 1 (Theorem 1.1 claim); p. 2 (formalization assertion and repository); p. 6 (original-normalization corollary)。全卷 60 页。后续条件。Pin and build the cited aaronson-ambainis Lean repository, inspect its theorem interface against Theorem 1.1/Corollary 1.2, and then check any nonformal analytic dependencies.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The PSI paper reports a Lean formalization of its strong influence bound, but the cited repository revision and kernel replay are absent from the supplied material.。定位。physical pp. 1--2 and 6。全卷 60 页。后续条件。Pin and build the cited Lean repository, match its theorem statement to Theorem 1.1 and Corollary 1.2, then audit any remaining analytic dependencies.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The paper gives a precise low-degree influence theorem and a readable route through finite-combinatorial inequalities. Its claimed Lean formalization has not been checked at a pinned revision, leaving the stated analytic and formal interfaces unresolved。定位。Physical pp. 1--6, Theorem 1.1, Corollary 1.2, proof outline and formalization claim。全卷 60 页。后续条件。Pin and build the cited Lean repository, match its theorem statement to Theorem 1.1 and Corollary 1.2, then audit the remaining nonformal hypotheses before adopting the influence inequality。
- 复核记录。2026-11-26T20:08:24+08:00。candidate。dependency。
- 本次依据。The local PDF exactly matches the public repository PDF. The recovered source is commit 2a6ceaef872ae993708950f951989134084b851a; its import checker reported 84 library modules, 2 comparator modules and 0 errors, and its static audit reported 0 findings apart from four declared comparator holes. The checked source exposes the stated PrintedConjecture/ExplicitBoundPM interfaces, but no local Lean kernel build or replay occurred。定位。Physical pp. 1--2 (formalization repository), pp. 5--6 (Theorem 1.1/normalization); recovered Conjecture.lean and Main.lean at public commit 2a6ceae。全卷 60 页。后续条件。Run the pinned Lean 4.33.0/Mathlib build and a kernel replay, then independently compare the finite-cube influence/variance definitions and explicit constant with the paper before using the theorem。
- 复核记录。2026-11-26T20:37:23+08:00。candidate。dependency。
- 本次依据。The 60-page input is byte-identical to the PDF at public commit 2a6ceaef872ae993708950f951989134084b851a. Conjecture.lean exposes ExplicitBoundPM with the paper's sign-cube, variance, degree, and sqrt(15)/(500*pi^4) constant; Main.lean targets aaronson_ambainis_pm. Local Lean 4.33.0 with the pinned Mathlib cache accepted AaronsonAmbainis/Conjecture.lean (exit 0). The complete build reached four project modules before its 260-second limit, so Main, the final axiom report, and the kernel replay remain open。定位。physical pp. 1--2, 5--6; public commit 2a6ceaef872ae993708950f951989134084b851a; AaronsonAmbainis/Conjecture.lean and Main.lean。全卷 60 页。后续条件。Finish the isolated manifest-pinned Lean 4.33.0/Mathlib db584cd6d46c92f209a44c0f1c829460d327499d build; save #print axioms for AaronsonAmbainis.aaronson_ambainis_pm and distinguish it from semantic matching。
- 复核记录。2026-11-26T21:06:57+08:00。candidate。dependency。
- 本次依据。The local source audit and Conjecture.lean declaration check passed. The resumed manifest-pinned Lean 4.33.0 build of AaronsonAmbainis.Main compiled 42 additional project modules before the 1500-second bound. The main target, axiom report and fresh kernel replay remain outstanding。定位。Physical pp. 1–2, 5–6; pinned project at 2a6ceaef872ae993708950f951989134084b851a; local source and build logs。全卷 60 页。后续条件。Resume the same pinned build from the retained incremental artifacts. Obtain the terminal main-module result, the final axiom report and a fresh kernel replay。
- 复核记录。2026-11-26T21:34:47+08:00。candidate。dependency。
- 本次依据。Pinned Lean 4.33.0 and Mathlib compiled AaronsonAmbainis.Main successfully. The supplied check_axioms.py accepted the build log for all four required top-level theorems (13 reported declarations; zero errors; allowed propext, Classical.choice, Quot.sound). We checked the printed normalization and constants independently. At review freeze a separate fresh kernel replay was active. The extended AxiomReport target still needs DetBij.Bijection.olean。定位。Physical pp. 1–2, 5–6; fixed Main and Conjecture.lean at 2a6ceaef872ae993708950f951989134084b851a; local build, axiom and normalization logs。全卷 60 页。后续条件。Obtain the terminal fresh kernel result for Main. Optionally run the broader source AxiomReport after compiling its additional imports。
- 复核记录。2026-11-30T16:34:00+08:00。adopted-local。dependency。
- 本次依据。At public commit `2a6ceaef872ae993708950f951989134084b851a`, the manifest-pinned Lean 4.33.0 project with Mathlib `db584cd6d46c92f209a44c0f1c829460d327499d` passed its source audit, then built `+AaronsonAmbainis.Main:olean` with exit 0. The emitted reports cover `aaronson_ambainis`, `aaronson_ambainis_explicit`, `aaronson_ambainis_pm`, and `aaronson_ambainis_of_fbsDegreeBound`, each with only `propext`, `Classical.choice`, and `Quot.sound`; the supplied checker accepted 13 declarations with zero errors. A separate `lake env leanchecker --fresh AaronsonAmbainis.Main` completed with exit 0 after 1075.495 seconds. Exact rational replay also checked the sign-cube/zero-one-cube variance factor, coordinate-influence normalization, and the printed constant comparison. This establishes the recorded formal Main-module artifact under that fixed environment, while statement faithfulness remains limited to the listed normalization and declaration audit. [Formal replay record](aa-formal-replay.md) · [Lean formal-proof workflow](../../lean-formal-proof/SKILL.md)。定位。Physical pp. 1–2, 5–6; fixed `Main.lean` and `Conjecture.lean`; source audit, Main build, axiom extract, normalization replay, and fresh-kernel replay recorded locally.。全卷 60 页。后续条件。The broader `AxiomReport` remains a separate coverage target. The direct wave-14 attempt exited 2 because `DetBij.Bijection.olean` was absent, so this Main replay must not be used to claim a checked report for all auxiliary declarations. A future expansion must build that target in the same pinned source and report its own declaration list and checker result。
- 已采用构件。固定主模块的形式化回放、标准公理报告和有理归一化核对。 [回放记录](aa-formal-replay.md)
- 复核记录。2026-11-30T17:13:38+08:00。adopted-local。dependency。
- 本次依据。固定 Lean 4.33.0 下扩展 `AaronsonAmbainis.AxiomReport` 目标以退出码 0 构建，实际补齐 `DetBij.Bijection`。供应方脚本和检查器以退出码 0 完成，解析 119 条传递公理报告，零错误。新结果覆盖扩展报告的构建和所列声明，主模块的既有 fresh 重放记录另见同一回放卡。 [扩展报告](aa-formal-replay.md)
- 复核记录。2026-11-30T17:30:00+08:00。adopted-local。dependency。
- 本次依据。固定 Lean 4.33.0 工作区实际加载四个顶层定理，并以 `PrintedConjecture`、`ExplicitBound`、`ExplicitBoundPM` 与 `FbsDegreeBound → ExplicitBoundImproved` 的精确类型试项通过。普通数学部分另由 Walsh 多线性桥接补齐，精确真值表检查 123 个函数，核对方差、强制翻转影响力和显式常数的有理下界。该接口检查没有重跑完整构建或 fresh 内核检查。后续独立转写 `ExplicitBoundPM` 的定义等价审计在五分钟资源界内未完成而停止，故没有新的语义或内核结论。定位。Physical pp. 1--2, 5--6；固定 `Conjecture.lean`、`Main.lean` 和本机 SHA-256 `7b411d8daf83c29a4a613e8c19f3d82810deff82f413f25b8cd52285ae9ea87d`。全卷 60 页。后续条件。若需额外的独立定理审计，为完整定义等价比较设定资源预算，并继续将其结果与既有 Main 构建、公理报告和 fresh 重放分开记录。 [接口和数学桥接](aa-formal-replay.md)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。probability-boolean-fourier-invariance@29cb2edcf724c2239be90621c306301dc8090834e534d94d800c828035776bae。
- 处置依据。已重算 SHA-256（454,110 bytes）一致；2026-11 稿物理页 1--2、5--6 读得 Theorem 1.1 与 Corollary 1.2 的低度有界多项式影响力条件及显式下界。仅记录原稿陈述/版本，不把所称 Lean 形式化或完整证明链当作本轮复核。本轮重放已采用的二维 Walsh 归一化，次数 2，方差 1/8，逐坐标影响力 1/8、1/16。

### Critical bond percolation on the integer lattice

- 来源与本机版本。Anthropic 官方。Anthropic release at pinned commit; technical guide accompanying Lean。15 页。SHA-256 为 `5540fee046a4dfff0247410630aec8d6b42c8f3c074c19e98a3b66f8f9410a75`。 [发布入口](https://github.com/anthropics/formal-math/blob/795efb86f191735c5481675763537cfb4ff37e55/percolation/README.md)
- 原文位置。local PDF sha256=5540fee046a4dfff0247410630aec8d6b42c8f3c074c19e98a3b66f8f9410a75; pp. 1–4; source commit 795efb86f191735c5481675763537cfb4ff37e55
- 局部构件。Official Anthropic formalization guide. It describes a Lean claim θ(pc)=0 for nearest-neighbour Bernoulli bond percolation on Z^d, d≥2, via additive gluing and a conditioned-slack hierarchy; it is a formalization artifact, not a conventional independently reviewed paper.
- 依赖。The stated result depends on the pinned formal-math source, Lean/Mathlib, comparator/nanoda checks, and faithful transcription of the top-level statement. p. 1 explicitly says no independent human mathematical review and warns mechanical checking does not establish semantic faithfulness.
- 审阅状态。hold; record as a major formalization candidate only. No theorem skill or factual promotion without source checkout/build, dependency review, and statement audit.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The guide describes a potentially important Lean result but explicitly says neither it nor the development has independent human review and that kernel checking alone does not establish statement-to-mathematics correspondence. The current percolation skill remains only a generic iid interface, not this theorem.。定位。physical p. 1 (claim and review limitation); p. 3 (reproduction/audit instructions); p. 5 (statement-to-mathematics warning); p. 14 (build description)。全卷 15 页。后续条件。Pin the formal repository, reproduce the documented Lean/comparator build, and audit Challenge.lean's graph, law, critical-parameter, and theta definitions against the claimed Z^d theorem.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。This guide is an important formalization lead, but it expressly distinguishes kernel checking from semantic and independent mathematical review. Its theorem and intermediary objects live in a pinned external Lean development that was not built in this review.。定位。Physical pp. 1--5 state the claim and review limitations; pp. 6--14 describe the formal objects and build route.。全卷 15 页。后续条件。Checkout and build the documented revision, then audit the Challenge.lean graph, Bernoulli law, critical parameter and theta definitions against the stated nearest-neighbour Z^d theorem.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The guide fixes a formal-math commit and transcribes the objects whose semantic interpretation determines the claimed nearest-neighbour percolation theorem. The pinned Lean development and its comparison build have not been replayed here。定位。Physical pp. 1--5, stated theta(pc)=0 result and semantic-audit checklist; pp. 6--14, development and build route。全卷 15 页。后续条件。Checkout commit 795efb86f191735c5481675763537cfb4ff37e55, reproduce the stated build, and compare the graph, Bernoulli law, critical parameter and theta definitions in Challenge.lean with the mathematical claim。
- 复核记录。2026-11-26T20:08:24+08:00。candidate。dependency。
- 本次依据。The pinned public source commit 795efb86f191735c5481675763537cfb4ff37e55 was recovered. Its Challenge.lean definition surface matches the guide's stated nearest-neighbour Z^d bond model, theta, criticalProb and PercolationContinuity d; however Lean 4.32/lake is not installed locally, so no build, axiom report, comparator, or kernel replay was run。定位。Physical pp. 1--5 (claim and statement-audit warning), p. 14 (pinned build route); recovered percolation/Challenge.lean at the cited commit。全卷 15 页。后续条件。With the pinned Lean 4.32/Mathlib revision available, build Challenge/Solution and replay comparator/axiom checks; independently audit the imported theorem chain rather than equating a successful build with a reviewed proof。
- 复核记录。2026-11-26T20:37:23+08:00。candidate。dependency。
- 本次依据。The supplied guide pins public formal-math commit 795efb86f191735c5481675763537cfb4ff37e55, recovered exactly. Solution.lean's repeated source definitions match the stated nearest-neighbour Z^d Bernoulli-bond model, theta, and critical infimum; bridge is Iff.rfl to the library target and the top-level target is BondPercolation.percolation_continuity. This is a semantic/source-binding audit only: no Lean 4.32 build, comparator run, axiom listing, or independent proof audit was completed。定位。physical pp. 1--5, 14; public commit 795efb86f191735c5481675763537cfb4ff37e55; percolation/Solution.lean and scripts/Axioms.lean。全卷 15 页。后续条件。Run the commit's documented Lean 4.32.0/Mathlib 81a5d257c8e410db227a6665ed08f64fea08e997 build and scripts/Axioms.lean; then audit the imported proof chain separately from the kernel acceptance result。
- 复核记录。2026-11-26T21:06:57+08:00。candidate。dependency。
- 本次依据。Formal PDF/commit binding and the Iff.rfl semantic interface match. At pin 795efb86f191735c5481675763537cfb4ff37e55 the formal chain is cshHolds, additive gluing, Kozma–Nitzan Conjecture 3, Theorem 6, all-dimensional continuity, then the source bridge. The reduction is arXiv:2401.12397v1 and its arXiv record currently has no journal reference。定位。Physical pp. 1–5 and 14; Solution.lean; Kozma–Nitzan arXiv v1。全卷 15 页。后续条件。Replay the pinned Lean 4.32.0 plus Mathlib and comparator and audit the indispensable CSH proof and the intended Z^d model. The historical release reports are author evidence。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。Verified the exact elementary implication AdditiveGluing to NearOneGluing at the pinned source by delta=epsilon/2 with strictness retained. The scalar regression covered 2592 rational admissible instances and the equality boundary。定位。Physical pp. 6–14 for the proof route; Statements.lean and AdditiveGluing/Suffices.lean at 795efb86。全卷 15 页。后续条件。The indispensable conditioned-slack hierarchy and its additive gluing conclusion still need full proof/replay, plus Kozma–Nitzan conditional and lattice bridges. This current transfer assumes the additive inequality。
- 已采用构件。物理页 6, 7, 8, 9, 10, 11, 12, 13, 14。Elementary conditional implication and exact rational boundary guard. Requires the supplied additive inequality for the declared finite percolation model. [方法说明](../../probability-percolation-renormalization/references/additive-gluing-near-one.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。probability-percolation-renormalization@061569ff6c16f6ba1f16df4e79e309fcdec181d6a00b532882daed84bec29f05。
- 处置依据。Leder《θ(pc)=0 for Bernoulli bond percolation on Z^d: a guide to the Lean formalization》物理页1--4及固定 formal-math 提交 795efb86；只复核 AdditiveGluing ⇒ NearOneGluing 的 δ=ε/2 严格/非严格量词桥，2592 个有理边界回归均通过且等号弱化被拒。未构建其主 Lean 开发，未采纳 θ(pc)=0 主结论。

### A negative answer to a question of Carenini on almost independent sets in regular graphs

- 来源与本机版本。其他 GitHub 作者。作者公开稿。20 页。SHA-256 为 `902d56412030f1fb983d1581e264bcb0c8ed4fe3f6fbcc7236e2a7bcb1f576c2`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/carenini-almost-independent/note.pdf)
- 原文位置。local PDF pp. 1, 4, 6–10 (counterexample statements, exact threshold count, switched constructions and Cramer argument)
- 局部构件。Counts low-induced-edge vertex subsets in regular graphs to refute the K_{d,d}-union maximizer proposal; small thresholds are handled by exact subgraph enumeration and fixed gamma by large-deviation comparison.
- 依赖。The finite formula on pp. 6–7 depends on the triangle and exceptional 4/5-set counts; the asymptotic part explicitly invokes Cramer's theorem and an external entropy upper bound. The open fixed-gamma range (0,1/8\] remains open in the paper.
- 审阅状态。candidate — preprint-audited counterexample/counting route only; keep its n,d,gamma divisibility and threshold hypotheses, and do not imply the unanswered range is resolved.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The finite triangular-prism counterexample and the fixed-gamma>1/8 asymptotic construction could be useful graph-counting probes, but the latter uses qualitative Cramer asymptotics with no explicit threshold and the paper leaves gamma in (0,1/8] open.。定位。physical p. 1 (counterexample and universal claim); p. 2 (Carenini bound/context); p. 4, Theorem D and scope limitations。全卷 20 页。后续条件。Reproduce the finite enumeration exactly, then derive/check the tail comparison under the fixed-gamma>1/8 hypothesis before extracting a narrowly scoped counterexample or enumeration tool.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The triangular-prism count and the threshold formulation are concrete, while the fixed-gamma asymptotic comparison invokes external large-deviation and biclique results and the paper leaves the range 0<gamma<=1/8 open.。定位。Physical p. 1 abstract and definitions, pp. 2--4 Theorem A and the scope of the open range.。全卷 20 页。后续条件。Reproduce the finite subset count and separately certify the tail comparison under a fixed gamma>1/8 before exposing an asymptotic regular-graph counterexample interface.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Author-hosted manuscript (20 physical pages; publication identifier not verified here). Physical p. 1 states the finite triangular-prism versus K_{3,3} witness at (n,d,gamma)=(6,3,1/18). Exhaustive enumeration independently returns 28 and 24 subsets, respectively, with at most one induced edge。定位。physical p. 1: triangular-prism versus K_{3,3} finite counterexample。全卷 20 页。后续条件。The checker proves only counts for supplied finite simple graphs; it does not establish the paper's later structural or asymptotic claims。
- 已采用构件。物理页 1。Exhaustive low-induced-edge subset counts and degree regularity for supplied small simple graphs; no extremal or asymptotic claim. [方法说明](../../math-regular-graph-low-induced-edge-count/references/carenini-triangular-prism-witness.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-regular-graph-low-induced-edge-count@23bada4dcf113067ff27fd6e99ab608c888822a96c9db7998d92681190075f92。
- 处置依据。复算 SHA-256 一致。物理页 1 的 (n,d,gamma)=(6,3,1/18) 反例可直接枚举：三角柱在至多一条诱导边时计数 28，K_3,3 为 24，二者均 3-正则。未采纳后续结构或渐近结论。

### A product inequality for Walsh coefficients and two conditional Fourier entropy–influence bounds

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `101196d99d383432ef15512bca0854863fa17f05a725798f85666758741ee822`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/fei-nonflat-spectra/note.pdf)
- 原文位置。local PDF pp. 1, 3–4 (conditional FEI statements and determinant/log proof); p. 8 (formalization report)
- 局部构件。Integer determinant/product lower bound for selected Walsh coefficients, converted by logarithmic averaging into FEI bounds under lower-mass or inclusion-comparability assumptions.
- 依赖。The proof on pp. 3–4 relies on the stated determinant/minor selection theorem and elementary log/layer lemmas; it is conditional on the explicit Fourier-support mass assumptions. The reported Lean build is not independently replayed here.
- 审阅状态。candidate — retain only the conditional Fourier entropy–influence lemma with its support and mass hypotheses; do not claim the general FEI conjecture or a verified formal certificate.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。Actual pp.2--4 give a nonduplicate signed-determinant proof and exact lower-mass/comparability conditional FEI interfaces; current Boolean-Fourier references fix normalization but do not contain this gate.。定位。Theorems 1--5, Lemmas 1--4 and proofs, physical pp.2--4.。全卷 10 页。后续条件。Caller must compute exact Fourier support/masses and certify the stated delta or L premise; Lean build remains unverified.。
- 已采用构件。物理页 1, 2, 3, 4。Sign-valued Boolean cube with exact Fourier support and caller-certified lower-mass or inclusion-comparability premise; conditional FEI only. [方法说明](../../probability-boolean-fourier-invariance/references/walsh-product-conditional-fei.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。probability-boolean-fourier-invariance@29cb2edcf724c2239be90621c306301dc8090834e534d94d800c828035776bae。
- 处置依据。Dong 作者预印本《A product inequality for Walsh coefficients and two conditional Fourier entropy--influence bounds》物理页2--4以包含矩阵行列式和对数平均导出带 δ 或 L 前提的条件 FEI 界；仅保留调用者精确验证 Fourier 支持与质量前提后的条件门，不声称一般 FEI 或外部 Lean 构建已复现。

### Answers to three problems of Hak, Kozerenko and Oliynyk on the triameter of graphs

- 来源与本机版本。其他 GitHub 作者。作者公开稿。13 页。SHA-256 为 `a6357d250a51afa65a5d4e642358e048c2247292647bb58e5f2497c79cf5cb79`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/hko-triameter/note.pdf)
- 原文位置。local PDF pp. 1–3: Abstract, Theorems A–C and literature-scope statement; subsequent sections give proofs
- 局部构件。Small finite graph counterexample/minimality workflow: enumerate labelled graphs, certify median/distance-hereditary predicates and triameter witnesses, then reduce the structural alternative.
- 依赖。Uses prior definitions/results of Hak–Kozerenko–Oliynyk and Bandelt–Mulder; claims Lean verification but the Lean sources are external to the PDF.
- 审阅状态。candidate—finite graph mechanism and stated scope are explicit; literature priority and kernel check need independent source/repository verification.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The two 8-vertex explicit graphs are checkable, but the minimality/uniqueness claims rely on exhaustive enumeration and Theorem C imports the Bandelt--Mulder four-point theorem; the external Lean corpus was not replayed.。定位。Theorems A--C, physical p.2; version-correction note p.1.。全卷 13 页。后续条件。Independent graph-enumeration certificate and primary verification of the stated four-point extension result.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The two explicitly listed eight-vertex graphs allow direct distance and triameter checks, but the uniqueness/minimality claims use external exhaustive enumeration and the distance-hereditary implication imports the Bandelt--Mulder four-point theorem.。定位。Physical pp. 1--2 definitions and Theorems A--C; subsequent sections contain the source proof route.。全卷 13 页。后续条件。Provide an independently replayable graph-enumeration certificate and verify the cited four-point extension theorem before promoting the structural theorem.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。Local manuscript (13 physical pages; publication status not verified here). The triameter answers require reconstruction of distance conventions and checking each extremal construction; no independent finite component was completed in this review。定位。physical pp. 1,3: theorem scope and graph-family setup。全卷 13 页。后续条件。Encode the source graph families and independently test their stated distance sums before extracting a bounded verifier。
- 复核记录。2026-11-26T20:08:24+08:00。candidate。dependency。
- 本次依据。Local manuscript; publication status was not verified. The explicit eight-vertex graphs permit direct distance/triameter checks, but the minimality and uniqueness claims use an external exhaustive enumeration and the distance-hereditary implication imports the Bandelt--Mulder four-point result。定位。physical pp. 1--2: definitions and Theorems A--C; later pages: source proof route。全卷 13 页。后续条件。Encode the stated graph instances and independently reproduce their distances, then provide a replayable enumeration certificate and primary verification of the four-point theorem before admitting a structural conclusion。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。Author manuscript version 2 (September 2026; no publication identifier verified). Exact replay of both printed edge lists gives medianity, diameters 4, triameters 8 and 12, G1 peripheral vertices [3,7], G1 witness {1,5,6}, G2 unique triametral triple {1,4,7}, and distance-heredity of G2 by all connected induced subgraphs。定位。physical pp. 2,4--5: edge lists, grid realizations, and finite witness arguments。全卷 13 页。后续条件。Adoption is confined to the supplied eight-vertex witnesses. The minimality/uniqueness enumeration, the general distance-hereditary theorem, its Bandelt--Mulder premise, and the claimed Lean artifact are not certified。
- 已采用构件。物理页 2, 4, 5。Exact checks for the two supplied eight-vertex graphs: metric, triameter, peripheral, median, and connected-induced-subgraph distance-heredity predicates; no minimality or general theorem. [方法说明](../../math-finite-graph-family-witnesses/references/hko-explicit-witnesses.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-graph-family-witnesses@adfcab6d04a3a7bad53469f7dfd4da3b6e92cc863c66d75588c311fc89f505d1。
- 处置依据。作者稿 v2（2026-09，13 物理页；未见正式发表标识）哈希复算一致。核对 pp.2、4--5 的两张 8 顶点图与距离约定；实际运行 check_hko.py，G1 得直径 4、三直径 8、median=true、周边 [3,7]，G2 得直径 4、三直径 12、唯一三元组 [1,4,7]、distance_hereditary=true。仅限所列有限图，不含最小性、唯一性一般结论或外部四点定理。

### Arbitrarily large antichains of trees of equal order in the independence polynomial order

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `090da46a2500847c9bb51995ad7e33c31f1aab1dd1f2633af519361e28a5c4aa`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/tree-antichains/note.pdf)
- 原文位置。local PDF pp. 1–3: Abstract and Theorem 1; §3 begins decorated-path polynomial proof
- 局部构件。Decorated-path antichain construction: compare gadget substitutions at two negative evaluation points while locating both points in each tree’s root interval.
- 依赖。Order is the Beaton–Cameron/Csikvári independence-polynomial order; any claimed formalization and cited comparison facts are external to the local PDF.
- 审阅状态。candidate—construction and quantifier n≥11 are stated and proof route is local; retain cited order theory as an explicit dependency.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The decorated-path construction is explicit but incomparability needs the supplied root-location and gadget polynomial comparisons across the entire family; the reported formalization was not available.。定位。Abstract and order definition, physical p.1; Theorem 1 begins in the introduction.。全卷 10 页。后续条件。Read and independently certify the decorated-path identities and both negative evaluation/root-interval inequalities.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The gadget independence polynomials, transfer recursion and opposite signs at -1/10 and -1/6 are printed explicitly, but incomparability in the source order also needs the source root-interval comparison theorem and the all-word zero-free proof.。定位。Physical pp. 1--2 theorem and construction, pp. 3--5 gadget identities and transfer/root arguments.。全卷 10 页。后续条件。Independently certify the transfer inequalities and verify the exact comparison-order premise for the declared root interval.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。Local manuscript (10 physical pages; publication status not verified here). The arbitrary-antichain claim uses a construction and a private Lean-root invariant; neither a reproducible formal artifact nor a standalone invariant specification is available for independent use。定位。physical pp. 1,2,7: antichain construction and formal-invariant route。全卷 10 页。后续条件。Obtain a reproducible formal artifact or a fully specified finite invariant and validate it on the construction family。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。Local manuscript; publication status was not verified. The arbitrary-antichain assertion depends on the decorated-path root interval comparison and a claimed private Lean invariant, neither of which is supplied as a reproducible finite interface。定位。physical pp. 1--5: construction and gadget/root comparisons; p. 7: formalization discussion。全卷 10 页。后续条件。Obtain a reproducible formal artifact or fully specify and independently validate the root interval and all-word zero-free invariant on the construction family。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。Author manuscript dated 22 Nov 2026; no publication identifier verified. Exact polynomial transfer for the printed A/B gadgets shows, for the finite m=2 family, strict decrease at -1/10 and strict increase at -1/6 when B is replaced by A; all arithmetic is rational。定位。physical pp. 2--5: gadget construction, polynomial identities, transfer recursion, and test points。全卷 10 页。后续条件。The finite sign check does not prove that either test point lies in the comparison interval, establish the independence-polynomial order, prove arbitrary antichains, or verify the claimed Lean artifact; these require the zero-free/root-interval argument and order premise。
- 已采用构件。物理页 2, 3, 4, 5。Exact rational two-point polynomial-sign separation for an explicit finite A/B decorated-path family; no comparison-order or root-interval conclusion. [方法说明](../../math-finite-graph-family-witnesses/references/decorated-tree-sign-witnesses.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-graph-family-witnesses@adfcab6d04a3a7bad53469f7dfd4da3b6e92cc863c66d75588c311fc89f505d1。
- 处置依据。作者稿（2026-11-22，10 物理页；未见正式发表标识）哈希复算一致。逐页核对 pp.2--5 的 A/B 构件、转移递推及 -1/10、-1/6；实际运行 check_decorated.py --family 2，以有理数得到两点严格单调分离。仅限该有限符号检查，不含根区间、比较序或任意反链结论。

### Connected cographs with distance eigenvalues just below −2

- 来源与本机版本。其他 GitHub 作者。作者公开稿。4 页。SHA-256 为 `6936a2a60b103c3ffad02d80b7a3ab5d0746abab5d943f2eb75a05af9aded699`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/cograph-distance/note.pdf)
- 原文位置。local PDF pp. 1–3: Theorem 1, graph-distance lemma, cubic-root proof and Lean artefact description
- 局部构件。Equitable-partition/small-quotient spectral construction: reduce the distance matrix of K1∨(K1∪mK2) to a cubic and bracket its smallest root.
- 依赖。Question attribution uses Lou–Lin and Manna–Mandal–Tura; the claimed Lean 4 check is external ai4math-results v1.18.0/Mathlib v4.34.1.
- 审阅状态。candidate—compact explicit construction with elementary local proof; formal verification claim still requires the hosted project.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The explicit family, quotient cubic, rational endpoint signs, and quotient-eigenvector lift are all on pp.1--2 and give a small exact certificate distinct from current L03 references.。定位。Theorem 1, quotient polynomial p_m and eigenvector calculation, physical pp.1--2.。全卷 4 页。后续条件。For use beyond the explicit G_m family, separately supply a valid equitable partition and exact distance-matrix lift; Lean report unverified.。
- 已采用构件。物理页 1, 2。Explicit family G_m only; exact cubic sign bracket and quotient lift, not arbitrary cograph spectral certification. [方法说明](../../math-l03-rational-and-interval-certificates/references/cograph-distance-cubic-bracket.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l03-rational-and-interval-certificates@b11dfaed632590e4c71d49a73d59a3f56c6c7e455faa5d244909f4eca4fd59c0。
- 处置依据。作者公开预印本（4 页；无期刊/预印本编号）。物理页 1--2 定义 G_m、商矩阵和三次式；实跑 m=1,3,100 均复算 det 多项式，并在 (-2-1/(2m),-2) 两端得到严格异号。仅采用给定 G_m 的有限商矩阵括根与提升，未采用一般分类或 Lean 声称。

### Critical graphs with the fewest cycles of length 0 modulo k

- 来源与本机版本。其他 GitHub 作者。作者公开稿。13 页。SHA-256 为 `6485685e4afb9b06f4688fa1dc11f34dedd9ab5f96ed41491995551a5407d53b`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/critical-cycles-mod-k/note.pdf)
- 原文位置。local PDF pp. 1–4: abstract, equality setup, Lemmas 2–4; pp. 5–10 case machinery
- 局部构件。Equality-rigidity analysis for critical graphs: inject counted cycles through colorings, force every counted multiple-of-k cycle to have length k, then exclude degree/cycle configurations.
- 依赖。Imports Choi–Sieniawski counting, Kim–Picollelli constructions, and Gao–Huo–Liu–Ma arithmetic-progression paths; Lean verification is claimed but source files are external.
- 审阅状态。candidate—proof architecture is explicit, but the imported graph theorems remain mandatory dependencies.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The equality-rigidity theorem depends indispensably on Choi--Sieniawski counting, Kim--Picollelli constructions, and Gao--Huo--Liu--Ma arithmetic-progression paths; none was independently verified here.。定位。Theorems 1--2 and dependency roadmap, physical p.1.。全卷 13 页。后续条件。Primary-source verification of each imported graph theorem and the full equality-case configuration chain.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The equality-rigidity argument imports counting, critical-graph construction, and arithmetic-progression path theorems, while its claimed Lean proof is external to the local material.。定位。physical pp. 1--3 and pp. 5--10。全卷 13 页。后续条件。Verify each named primary theorem and the full equality-case configuration chain before exposing the lower-bound or uniqueness theorem.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The proof gives a detailed equality-rigidity chain and a conditional long-cycle reduction. Its central admissible-path theorem, counting theorem and constructions are imported or formalized externally, so the stated uniqueness theorem is not independently callable from this PDF alone。定位。Physical pp. 1--3, Theorems 1--2 and imported roadmap; pp. 5--10, equality cases, long-cycle reduction and formalization claim。全卷 13 页。后续条件。Verify the cited Choi--Sieniawski counting, Kim--Picollelli construction and Gao--Huo--Liu--Ma path theorem, or build the declared Lean release, before using the equality or uniqueness conclusion。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。Local manuscript; publication status was not verified. The equality-rigidity and uniqueness claims indispensably import the Choi--Sieniawski counting theorem, Kim--Picollelli constructions, and Gao--Huo--Liu--Ma arithmetic-progression path theorem; the claimed Lean development is external。定位。physical pp. 1--3: theorem statements and imported roadmap; pp. 5--10: equality cases。全卷 13 页。后续条件。Verify each named primary theorem and the full equality-case configuration chain, or replay the released formal development, before using the lower-bound or uniqueness conclusion。
- 复核记录。2026-11-26T20:37:23+08:00。hold。dependency。
- 本次依据。Local manuscript; publication status was not verified. Its equality-rigidity and uniqueness conclusions depend essentially on the Choi--Sieniawski cycle count, Kim--Picollelli constructions, and Gao--Huo--Liu--Ma arithmetic-progression path theorem; no self-contained finite witness that advances this route was isolated。定位。physical pp. 1--3: theorem statements and imported roadmap; pp. 5--10: equality-case machinery。全卷 13 页。后续条件。Verify the named primary dependencies and the full equality-case configuration chain, or replay the formal artifact, before exposing a lower-bound or uniqueness certificate。
- 复核记录。2026-11-26T21:06:57+08:00。adopted-local。component。
- 本次依据。Verified the successor-reachability and colour-shift argument independently and replayed both branches on exact graphs. Fixed published Kim–Picollelli Theorem 2.4 and Gao–Huo–Liu–Ma Theorem 3.1 and matched the Choi–Sieniawski v1 Lemmas 5–6 to the saturation inputs. Scope is the local recolouring/path implication。定位。Physical pp. 2–4 and 12–13, successor digraph and initial part of Lemma 4。全卷 13 页。后续条件。For the global equality classification, finish the saturation transfer and the case proof on physical pp. 4–10. This path result alone gives no exact cycle-length or equality classification。
- 已采用构件。物理页 3。Exact graph and colouring input. Returns a proper recolouring or directed paths in both directions across the deleted edge. Partial lemma with the global critical-graph equality classification outside scope. [方法说明](../../math-finite-graph-family-witnesses/references/successor-colour-paths.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-graph-family-witnesses@adfcab6d04a3a7bad53469f7dfd4da3b6e92cc863c66d75588c311fc89f505d1。
- 处置依据。作者稿（2026-11-18，13 物理页；未见正式发表标识）哈希复算一致。核对 p.3 successor-colour 段落；实际运行两份指定输入，K5 给出双向路径 [0,2,3,4,1]、[1,2,3,4,0]，单边输入给出合法重着色。仅限删边后的有限可达性/重着色接口，不含外部计数、构造或全局等号分类。

### Fourteen new weights of the Reed–Muller code RM(7,14)

- 来源与本机版本。其他 GitHub 作者。作者公开稿。13 页。SHA-256 为 `e6ff49669127853f9c7817f1131e05e5b3125f10845552e17e8b6e0e8aa0191e`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/rm714-weights/note.pdf)
- 原文位置。local PDF pp. 1, 4–5: theorem scope and explicit codewords/finite witnesses; pp. 8–9: Lean statement/check description
- 局部构件。Finite codeword witness workflow: encode low-degree Boolean polynomials, compute Hamming weights via elementary symmetric sums, and kernel-check a finite JSON witness set.
- 依赖。The asserted full witness list (7,901 objects, SHA prefix given) and Lean modules live in external ai4math-results v1.4.0; cited Lou–Wang statements are also used for the middle-interval reduction.
- 审阅状态。held—individual explicit examples are local, but broad weight-set claims require the absent witness corpus and Lean replay.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。Individual polynomial weights are finite, but the claimed 14-weight and interval conclusions require the absent 7,901-object witness corpus/Lean replay and cited middle-interval reductions.。定位。Abstract and RM(7,14) definition, physical p.1; claimed witness discussion pp.4--5 and pp.8--9.。全卷 13 页。后续条件。Obtain the complete witness corpus with hashes, verify each codeword weight, and audit the Lou--Wang reduction.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Physical p. 4 supplies an exact finite inclusion-exclusion formula and explicit degree-seven Boolean ANFs. The extracted checker reproduces the table's weight-354 witness by both formula and complete truth-table evaluation.。定位。physical p. 4, Lemma 2.1 and Table 1。全卷 13 页。后续条件。The full 14-new-weight spectrum, middle-interval assertions, and non-existence results still require the reported 7,901-witness corpus, Lean replay, and cited reductions.。
- 已采用构件。物理页 4。Exact finite Boolean ANF Hamming weight by inclusion-exclusion and truth-table replay. [方法说明](../../probability-boolean-fourier-invariance/references/rm714-source.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。probability-boolean-fourier-invariance@29cb2edcf724c2239be90621c306301dc8090834e534d94d800c828035776bae。
- 处置依据。Dong，2026-10 v2 作者稿《Fourteen new weights of the Reed--Muller code RM(7,14)》物理页4的表中 ANF 354；精确容斥和完整 2^14 真值表均返回354、最高次数7。全体14个新权重、7901见证与中间区间结论不在本回放范围。

### Maximal energy of integral circulant graphs of order p^a q^b when one prime is 3 or one exponent is at most 2: the orders p^(2r)·3^(2s+1), pq^m and p²q^b; for exponents of equal parity, every order p^a q^b with min(a,b) ≤ 2, and every order in which one of the primes is 3

- 来源与本机版本。其他 GitHub 作者。作者公开稿。33 页。SHA-256 为 `84620c31de933ee0dd8ba6efffe042a60ec1cd8901e178f08bb87446aa1f78b0`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/icg-q3-general/note.pdf)
- 原文位置。Author-hosted manuscript v3, 9 Nov 2026, PDF pp. 1–33; no journal/preprint identifier stated.
- 局部构件。Weighted-Ramanujan-transform sign-matrix/potential proof for restricted integral-circulant energy maximizers.
- 依赖。Only covers two odd primes in the listed exponent/parity ranges; uses Jiang–Yang's conditional reduction and explicit divisor-set/transform conventions. The withdrawn v1.5 computer-assisted range is explicitly not a formal proof.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The 33-page author manuscript's maximal-energy claims depend on its weighted Ramanujan sign-matrix potential proof and a conditional Jiang--Yang reduction; the withdrawn computer-assisted range is expressly not a formal proof.。定位。Version 3 abstract, physical p.1.。全卷 33 页。后续条件。Audit the transform conventions, potential inequality, all restricted prime/exponent cases, and the external Jiang--Yang reduction.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The manuscript gives explicit weighted Ramanujan-transform and sign-matrix conventions for restricted integral-circulant energy, while its global maximizer claims also invoke an external conditional reduction and an unavailable Lean development.。定位。physical pp. 1--3, Theorems 1--5; pp. 13--15, transform reduction。全卷 33 页。后续条件。Implement and cross-check the stated divisor-set transform on supplied finite orders, then verify the Jiang--Yang reduction and the source's full potential inequality before using a maximizer theorem.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Author manuscript v3 (9 Nov 2026; 33 physical pages; no journal/preprint identifier stated). The independently reconstructed finite certificate constructs ICG_n(D), evaluates lambda_t=sum_{d in D} c_(n/d)(t) exactly, and directly matches trace(A^2), trace(A^4). For n=45,D={1,3,5}, energy=124, trace(A^2)=1710, trace(A^4)=2091690。定位。physical p. 5: weighted Ramanujan-transform energy setup; local finite replay uses explicit n,D only。全卷 33 页。后续条件。Adoption is finite-graph-only. It does not establish the Jiang--Yang matrix formula, a maximizing divisor set, any symbolic p,q family, the unavailable Lean artifact, or the source's global extremal theorem; those require separate transform, reduction, and potential-inequality audits。
- 已采用构件。物理页 5。For an explicit finite n and proper-divisor set D, compute the Ramanujan eigenvalue list and energy and directly check trace(A^2), trace(A^4); no p,q family or maximizer statement. [方法说明](../../math-graph-spectral-moment-certificates/references/icg-ramanujan-finite-energy.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-graph-spectral-moment-certificates@e1406557464d0a08cd9288c894ad7663cc183dbcc461230174154e6a1be06884。
- 处置依据。原件哈希与作者稿 v3、33 个物理页一致。物理页 5 的 Ramanujan 能量设定在 n=45,D={1,3,5} 上精确复算：能量 124，tr(A²)=1710，tr(A⁴)=2091690 且直接矩阵与特征值和一致；不采纳极值、p,q 参数族或 Jiang–Yang 归约。

### Multisets of bars that do not tile a 2 × n rectangle: the optimal growth order

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `d7f50c9bd23a6b583397fc9a7b5f32fcbd4c33b15976c4860d6b2bf83507930b`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/bar-tiling-defect/note.pdf)
- 原文位置。Author-hosted manuscript, 22 Nov 2026, PDF pp. 1–10, main theorem and Lean discussion; no journal/preprint identifier stated.
- 局部构件。Two-row tileability criterion with bounded Bézout counting for defective bar multisets.
- 依赖。Counts only 1×ℓ bars with ℓ≤k and the paper's multiset/rotation convention for a 2×n rectangle; the Θ(n^e) claim depends on the stated congruence subsequences and formalization bundle.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The exact two-row row-split iff criterion has a complete local two-direction proof on pp.3--4 and specializes the generic finite-constraint skill without duplicating its general CSP contract.。定位。Definition 1 and Proposition 1, physical pp.3--4.。全卷 10 页。后续条件。Caller supplies exact count vector/nonnegative integer split; no asymptotic defect or Lean claim is adopted.。
- 已采用构件。物理页 3, 4。Finite multisets of 1-by-ell bars for exactly a 2-by-n rectangle; test a supplied integer row split, not general tiling or asymptotic counting. [方法说明](../../math-l05-csp-sat-smt-encoding/references/two-row-bar-tiling-row-split.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l05-csp-sat-smt-encoding@e4169eb9be912a44cdf7433fbabc9eed1165731a790fd765ab3355f790c56578。
- 处置依据。作者公开预印本（10 页；无期刊/预印本编号）。物理页 3--4 的 Definition 1、Proposition 1 给出且仅给出 2×n 条形多重集的行分割当且仅当可铺；复算页 4 图示 m=(1,3,3)、n=8，取横向 2-多米诺为 2、两行余面积均为 6，等式均成立。未采用渐近缺陷结论或 Lean 声称。

### Tensor products of Mycielskians of odd cycles with odd wheels and with extended Mycielskians of odd cycles are not word-representable

- 来源与本机版本。其他 GitHub 作者。作者公开稿。9 页。SHA-256 为 `8e76ce77af955bc6674149c8733a2d856f70ab771c6a8f385404f3bd19094f39`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/wordrep-tensor/note.pdf)
- 原文位置。10_wordrep-tensor.pdf, pp.1-8, Thms.1-3
- 局部构件。Induced-subgraph obstruction embeddings for the indicated tensor products.
- 依赖。Author v2; depends on known non-word-representability including Alshammari arXiv:2609.20881v1; embeddings not rerun.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The induced-obstruction route depends on cited non-word-representability theorems and an unrerun orientation-colouring check; no finite embedding certificate was supplied in this review.。定位。Abstract and tensor-product definitions, physical p.1; Theorems 1--3 on pp.1--8.。全卷 9 页。后续条件。Verify explicit induced embeddings, the cited obstruction theorem versions, and the five-edge orientation computation.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The elementary induced-subgraph and tensor-homomorphism lemmas are explicit, but the non-word-representability conclusion still needs cited obstruction theorems and an unprovided orientation-colouring computation.。定位。physical pp. 1--3, Theorems 1--3 and Lemmas 2.1--2.2。全卷 9 页。后续条件。Verify the stated induced embeddings on supplied graph data, check the cited obstruction theorem versions, and replay the five-edge orientation computation.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。Local manuscript (9 physical pages; publication status not verified here). The non-word-representability conclusion depends on orientation/representation characterizations and product-family reductions that were not independently verified from a finite input specification。定位。physical pp. 1,3,6: family definition and representation obstruction route。全卷 9 页。后续条件。Provide a typed graph-family constructor and independently certify the required obstruction/representation theorem before distillation。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。Local manuscript; publication status was not verified. Its non-word-representability conclusion requires cited obstruction theorems and an unprovided orientation-colouring computation; no typed finite embedding certificate is present。定位。physical pp. 1--3: tensor-product definition and induced-subgraph lemmas; pp. 6--8: obstruction applications。全卷 9 页。后续条件。Provide explicit finite embeddings, verify cited obstruction theorem versions, and replay the orientation computation before distilling a non-word-representability tool。
- 复核记录。2026-11-26T20:37:23+08:00。hold。dependency。
- 本次依据。Local manuscript; publication status was not verified. The tensor-product conclusion requires external non-word-representability obstructions and an orientation-colouring computation; the source does not provide a finite typed embedding/orientation certificate usable independently。定位。physical pp. 1--3: tensor and induced-subgraph setup; pp. 6--8: obstruction applications。全卷 9 页。后续条件。Supply explicit finite embeddings, verify the cited obstruction theorem versions, and replay the orientation computation before a non-word-representability claim can be distilled。
- 复核记录。2026-11-26T21:06:57+08:00。adopted-local。component。
- 本次依据。Independently audited the prefix-count implication from a representing word, exhaustively verified the F9/F11 state-colour inequalities, and checked the fold and exact five-edge overlap algebraically. Odd closure proves Theorem 3 for the two stated tensor families under the displayed definitions. Representative exact cases include the wrapped windows。定位。Physical pp. 3–6, Theorem 3, Lemmas 4.1–4.2 and the prefix-count identity。全卷 9 页。后续条件。This verifies Theorem 3 within its stated model. The separate wheel theorem and author-reported Lean builds have their own dependency chains。
- 已采用构件。物理页 3, 4, 5, 6。Independent odd folded-window certificate for the two Theorem 3 tensor-product families with odd 3<=k<K and K>=5; excludes wheel products and all Lean-build claims. [方法说明](../../math-finite-graph-family-witnesses/references/odd-fold-window-certificate.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-graph-family-witnesses@adfcab6d04a3a7bad53469f7dfd4da3b6e92cc863c66d75588c311fc89f505d1。
- 处置依据。作者稿 v2（2026-11-12，9 物理页；未见正式发表标识）哈希复算一致。核对 pp.3--6 的折叠与 F9/F11 窗口；实际穷举复放得到 F9=72、F11=44 个可接受定向，56 条约束二分且 colouring SHA-256 为 0b800be2dc876e8adfa6100a3a6b727507ce6374411c1b02f213e9ddf405d0a8，并复放 (mu,3,5)、(muext,5,7) 的奇窗口重叠。仅限明确折叠窗口证书，不含轮积定理或 Lean 声称。

### The Macdonald (q,t)-permanent II: Probability laws and their regions of validity

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。27 页。SHA-256 为 `88917e9bf6c910b3203b08a81c956d0fcd682ff6e969cfb1d152163f24d9dbe1`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/macperm2/v1/macperm2-v1.pdf)
- 原文位置。macperm2-v1.pdf, pp.1-18, Thms.4.1-5.8
- 局部构件。Cycle-weighted scalar/matrix law regions and special realizations.
- 依赖。v1 preprint; matrix claims use CM derivative criteria and Wishart/Schur/Okounkov; some regions conjectural.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The v1 preprint distinguishes proven and conjectural matrix-law regions and relies on CM derivative criteria and Wishart/Schur machinery; no bounded standalone probability-law interface was isolated.。定位。Abstract and definitions (1.1), physical p.1; claimed theorem range pp.1--18.。全卷 27 页。后续条件。Audit the exact theorem/proof for a chosen scalar or fixed-dimension matrix regime and its complete-monotonicity conditions.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Proposition 2.2 supplies exact scalar normalization, rank-one, block, and diagonal identities. They are directly testable finite arithmetic and share the cycle-weighted-permanent interface with Paper I.。定位。physical pp. 3--5, Propositions 2.1--2.3。全卷 27 页。后续条件。Matrix-law existence still requires the complete-monotonicity conditions in the stated dimension and is not inferred from finite evaluations.。
- 已采用构件。物理页 3, 4, 5。Exact scalar normalization and finite rank-one or block identities; no matrix-law existence claim. [方法说明](../../math-cycle-weighted-permanent/references/macperm2-scalar-normalization.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-cycle-weighted-permanent@81947422cdbd19feb5e5d9d8b176c0cda3b1827182435d13857a751df79d1735。
- 处置依据。已重算 SHA-256（614,949 bytes）一致；v1 原稿物理页 3--4 实际读到 Prop. 2.2：H_n=(t;q)_n/(q;q)_n、rank-one 公式及块/对角恒等式。只保留有限标量归一化，未采用概率律区域或猜想。rank-one 精确回放给 H_2=7/4、per=42。

### The equality case of Chen's bound for invariant parking with one special preference

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `44988b0c7471819b7c884a320f0296b75c5a472684b4299ceccb59a3c87ab1c8`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/variable-length-parking/note.pdf)
- 原文位置。pp. 2–6, Theorems 1–2; Lemmas 1, 6–10
- 局部构件。Parking-gap residual recursion reduces one-special-preference invariance to subset sums; for a superdecreasing tail, extremality is equivalent to symmetry of a translated subset-sum prefix, and ruler-word/palindromic-prefix counting gives the first-length count.
- 依赖。Author GitHub preprint. Requires Chen's ordered positive-length parking model and a superdecreasing tail for the classification/count; imports Chen arXiv:2311.15699v1 and Chen et al. ECA 2024. Claimed Lean verification was not replayed.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。11-page author draft gives a parking-gap/subset-sum equality characterization, but its claimed Lean verification was not replayed and it imports Chen’s ordered positive-length model and equality bound.。定位。PDF pp. 2--6 (Theorems 1--2; Lemmas 1, 6--10).。全卷 11 页。后续条件。Replay the cited Lean package or independently verify Chen’s model, the residual recursion and the superdecreasing-tail classification before exposing a counting interface.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The manuscript gives a finite parking definition, residual recurrence, subset-sum criterion, and two four-car examples. The extracted direct enumerator reproduces both examples and agrees with the stated criterion on 1,364 positive lists of length at most five with entries at most four.。定位。physical pp. 1--6, Theorem 1 and Lemmas 1--7。全卷 11 页。后续条件。The general equality theorem remains a source claim until the reported Lean repository is pinned and built. Each supplied finite instance is certified by direct enumeration.。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6。Direct finite enumeration of W(y) and separate evaluation of the source subset-sum criterion. [方法说明](../../math-one-special-parking-equality/references/one-special-parking-source.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-one-special-parking-equality@1dcfc064c7e433f255bc2c574f0438c88d1787cb922b979f9a1a1fd521d1cd62。
- 处置依据。已重算 SHA-256 一致。作者稿物理 pp.1–6 定义 W(y)、剩余递推及子集和判据。直接枚举重放：y=(8,5,3,1) 得 |W|=8=2^3 且判据真；y=(7,5,3,1) 得 |W|=7 且判据假。仅采用调用者给定有限实例的直接枚举；一般等号分类和稿件所称 Lean 形式化未重放。

### The largest domination roots of friendship graphs and of joins with repeated petals

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `e0e58ebd36a299e344320071c0ae536a74ee7ca743320ecb480ba8f4fa544932`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/domination-root-radius/note.pdf)
- 原文位置。pp. 1, 4–6, Theorem 2 and Propositions 1–2
- 局部构件。For J_m=K_a∨mB, normalize the domination-root equation Q(1/y)^m=1−y^a; combine a loss/upper bound with a logarithmic local analytic zero argument to obtain the root-radius scale (cs m/(a log m))^(1/c).
- 依赖。Author public draft. Requires fixed nonempty B, c=1+δ(B), s equal to the number of distinct minimum closed neighborhoods, and the stated branch/log estimates; it uses standard join domination-polynomial identities. Claimed Lean build was not replayed.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。11-page author draft states the root-radius scale for J_m=K_a join mB with c=1+delta(B) and exact closed-neighborhood multiplicity s; the local analytic zero argument remains source-specific.。定位。PDF pp. 1--6 (Theorem 2, propositions and root equation).。全卷 11 页。后续条件。For a reusable asymptotic calculator, independently certify the join domination-polynomial identity, branch/log estimates, and a supplied fixed B,a,c,s instance.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The join domination-polynomial identity and root equation are explicit, but the sharp lower root-radius asymptotic uses a source-specific logarithmic branch argument and nonquantitative holomorphic zero lemma.。定位。Physical pp. 1--3 theorem and join formula, pp. 4--6 root equation and upper/lower asymptotic construction.。全卷 11 页。后续条件。Build a directed complex enclosure for a fixed B and a, then replay the branch, tail and zero-existence estimates before adopting a root-radius assertion.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Local manuscript (11 physical pages; publication status not verified here). Physical pp. 3--4 give the repeated-petal clique-join domination-polynomial reduction. The asset independently matches its coefficient identity to exhaustive enumeration; for K_1 join 2K_2 both lists are [0,1,8,10,5,1]。定位。physical pp. 3--4: domination-polynomial reduction for a clique joined to repeated petals。全卷 11 页。后续条件。The finite coefficient identity does not locate complex roots or prove limiting-radius/asymptotic conclusions; those require a separate root-analysis argument。
- 已采用构件。物理页 3, 4。Exact finite coefficient identity D(K_a join mB,x); no complex-root location or asymptotic claim. [方法说明](../../math-petal-join-domination-polynomial/references/repeated-petal-domination-identity.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-petal-join-domination-polynomial@b191a933fe7c6d343b6b5a0c7d628e4c6f1c86a2fda9b0ebf6a01abae1e3b714。
- 处置依据。复算 SHA-256 一致。物理页 3--4 给出重复花瓣 clique-join 的支配多项式分解；枚举 K_1 join 2K_2 得 direct=formula=[0,1,8,10,5,1]。仅核验有限系数恒等式，不采纳复根半径渐近。

### The maximum Manhattan length of a path through all lattice points of a box

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `634bbf691adc91458f25e575111c9de05a983a27ccc4d0c2c325246aa6506006`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/lattice-box-paths/note.pdf)
- 原文位置。pp. 1–3, Theorem 1; pp. 5–7, Lemma 1, Proposition 1, Lemmas 2–4
- 局部构件。Centered-coordinate loss identity for Manhattan Hamiltonian orderings, followed by supported-ordering inflation from parity seeds; this reduces the optimum to mandatory endpoint cost plus sign-pattern loss.
- 依赖。Author public draft. Exact formula concerns finite integer boxes with unit-axis restoration and explicit small seeds; claimed Lean repository artifacts were not replayed. Yuan's coordinatewise upper bound is an external input.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。10-page author draft gives the exact Manhattan Hamiltonian-order formula through centered-coordinate loss and parity-seed inflation, but depends on Yuan’s coordinatewise bound and an unreplayed formal construction.。定位。PDF pp. 1--3, 5--7 (Theorem 1 and ordering lemmas).。全卷 10 页。后续条件。Provide a concrete box, verify the imported upper bound, and replay a construction certificate before an optimizer can claim optimality.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The centring identity is an explicit finite ordering identity, but the announced exact optimum combines source-specific construction seeds with the imported coordinatewise bound of Yuan.。定位。Physical pp. 3--4 Theorem 1 and pp. 5--7 centring identity, endpoint-loss bound and inflation lemmas.。全卷 10 页。后续条件。Encode a supplied box ordering and independently prove or source-check the coordinatewise upper bound and each construction seed before using the formula as an optimizer certificate.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。Local manuscript (10 physical pages; publication status not verified here). The claimed Manhattan-length optimum combines a construction with a global upper bound; neither was independently encoded or checked in this review。定位。physical pp. 1,2,5: statement, construction, and upper-bound route。全卷 10 页。后续条件。Implement exact small-box Hamiltonian-path enumeration and compare both the construction and upper bound on a documented finite range。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Author manuscript dated 19 Nov 2026; no publication identifier was verified. Physical p. 1 defines the finite free-endpoint objective and p. 5 gives the centred-coordinate loss identity. An independent exhaustive checker for boxes of at most nine points verifies that identity on the computed maximizer; for 2x3 it returns the exact maximum 12。定位。physical pp. 1--2: objective and claimed formula; p. 5: centred-coordinate identity。全卷 10 页。后续条件。Adoption is restricted to explicit boxes with at most nine points. The all-box optimum formula, seed/inflation construction, claimed Lean result, and Yuan-dependent coordinatewise upper bound remain unverified。
- 已采用构件。物理页 1, 5。Exact exhaustive maximum and centring-identity verification for explicit lattice boxes with at most nine points; no arbitrary-box formula. [方法说明](../../math-lattice-box-manhattan-ordering/references/lattice-box-centering.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-lattice-box-manhattan-ordering@44c3d319f15f9b86fbbee18fe8ffc2f87d6bf39b7d973e713ce94a42f79632e3。
- 处置依据。已重算 SHA-256 一致。作者稿物理 p.1 定义自由端点格点盒排列长度，p.5 给出中心坐标损失恒等式。穷举重放 2×3：6 点最大长度 12，返回的一条排列满足中心恒等式。范围仅限至多 9 点的显式盒子穷举，不采用全维最优公式、Lean 声称或 Yuan 上界。

### The minimum order of a counterexample to a conjecture on integral generalized sun graphs

- 来源与本机版本。其他 GitHub 作者。作者公开稿。18 页。SHA-256 为 `40208497f595e0d75f36cebdf860f96958aacb99bf965c3b269f7a7cb9b85fe2`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/sun-graphs/note.pdf)
- 原文位置。pp. 1–3, Theorems 1–2; pp. 4–7 spectral lemmas; pp. 9–12 finite classification
- 局部构件。Spectral-window reduction for integral unicyclic/generalized-sun graphs: Schur-complement inertias, trace moments, and modular characteristic-polynomial tests prune a finite parameter search.
- 依赖。Author public draft. The minimum-order assertion relies on source-specific claimed Lean finite enumeration/classification and Braga–Moraes–Santos reduction to P1/P2; neither was replayed or independently audited here.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。18-page author draft’s minimum-order generalized-sun classification expressly rests on source-specific Lean finite classifications and Braga--Moraes--Santos reduction that were not replayed.。定位。PDF pp. 1--3, 4--7, 9--12 (main theorem, spectral lemmas and classification).。全卷 18 页。后续条件。Replay the claimed finite proof and verify the imported spectral reduction before adopting any pruning or minimum-order conclusion.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The minimum-order classification expressly delegates the length-three, length-six, and length-ten cases to external formal finite classifications and imports a spectral reduction.。定位。physical pp. 1--3, 4--7, and 9--12。全卷 18 页。后续条件。Replay the claimed finite proof and verify the Braga--Moraes--Santos reduction before adopting pruning or minimum-order conclusions.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The source's trace identities for a supplied finite simple graph are proved by complete closed-walk counts and are separable from its externally formalized classification. They yield an exact fourth-moment and odd-girth screening interface。定位。Physical pp. 4--5, trace-moment identities and closed-walk proof; pp. 6--12, spectral reduction and classification dependencies。全卷 18 页。后续条件。An integral-spectrum conclusion still requires an exact characteristic-polynomial or eigenvalue certificate. The source's minimum-order theorem additionally needs its imported spectral reduction and finite classifications。
- 已采用构件。物理页 4, 5。Compute exact finite trace moments and simple-cycle counts for a caller-supplied simple graph. Do not infer an integral-spectrum classification or the source minimum-order result. [方法说明](../../math-graph-spectral-moment-certificates/references/sun-graph-trace-moments.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-graph-spectral-moment-certificates@e1406557464d0a08cd9288c894ad7663cc183dbcc461230174154e6a1be06884。
- 处置依据。原件哈希与 18 个物理页一致。物理页 4–5 的有限闭游走恒等式可独立检查；C5 复算 tr(A²)=10、tr(A⁴)=30、五圈数 1，未采纳最小阶分类、外部谱归约或 Lean 枚举。

### The switching conjecture for main eigenvalues holds for trees of diameter at most 4

- 来源与本机版本。其他 GitHub 作者。作者公开稿。17 页。SHA-256 为 `376072720e813cbb0ada3d9e20c9a6e5910a4de72049f77403f879b8774c2a54`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/switching-diam4/note.pdf)
- 原文位置。pp. 1–3, Theorem 1 and scope; pp. 4–11, Lemmas 2.2–5.4 and proof
- 局部构件。Krylov-rank (including mod-p sufficient) certificate for all eigenvalues being main, coupled to secular-polynomial/orbit decomposition for radius-2 trees and constrained leaf-sign selection.
- 依赖。Author public draft. Restricted to trees of diameter at most 4, excluding K2; completion uses source-specific finite small-branch case enumeration claimed Lean-checked but not replayed. General tree and regular-graph conjectures remain open.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The exact finite-dimensional Lemmas 2.1--2.2 give a nonduplicate certificate: rank_Q[s,As,...,A^(d-1)s] equals the number of active distinct eigenvalues of a symmetric integer A. Its short orthogonal-projection/Vandermonde proof was independently checked and does not use the paper’s unreplayed tree enumeration.。定位。PDF pp. 3--4, Lemmas 2.1--2.2; distilled reference and tested helper in skills/math-krylov-main-eigenvalue-certificate/.。全卷 17 页。后续条件。Caller supplies a finite integer symmetric matrix and a +/-1 sign vector; use rational arithmetic only. This certifies a proposed switching but does not search for one or prove the diameter-four existence theorem.。
- 已采用构件。物理页 3, 4。Exact rational certificate for a supplied symmetric integer matrix A and sign vector s in {+1,-1}^n; reports whether every distinct eigenvalue of diag(s) A diag(s) is main. [方法说明](../../math-l17-filtered-linear-algebra-certificates/references/recent-04-switching-krylov.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l17-filtered-linear-algebra-certificates@98e41a3427305f2b2aa464ac453acab0f2374281b3460167dc18f54aeac901a9。
- 处置依据。作者公开预印本（17 页；无期刊/预印本编号）。物理页 3--4 的 Lemmas 2.1--2.2 将有限对称整数矩阵的有效谱数化为 Krylov 矩阵有理秩；实跑三点路径与全正符号得不同特征值数 3、Krylov 秩 2，正确拒绝“所有特征值均 main”。仅采用调用者给定矩阵/符号的精确证书，未采用直径四树存在性或 Lean 枚举。

### The unfair 0–1 polynomial conjecture for trinomial factors

- 来源与本机版本。其他 GitHub 作者。v2，2026-11-20。8 页。SHA-256 为 `62e2bdedb2d26c5376e6e4cf840c326308a6005df40e9e2bcd0e301ac335d72c`。 [发布入口](https://github.com/esonde/unfair-polynomials-conjecture)
- 原文位置。pp. 1–5, Theorem 1; Lemmas 2–3; Proposition 4
- 局部构件。Widest-strip contradiction for a coefficient-array recurrence: four forced binary rows plus an ℓ¹ Fourier-kernel bound exclude 0&lt;a&lt;1 when AB is binary and one factor is a trinomial.
- 依赖。v2 preprint, hexagon:2611.00674v2. Requires an algebraic conjugate \|λ\|&gt;1, a finite-support coefficient recurrence, and the Appendix-A Fourier estimate; Ghidelli/Dvorsky are used only for earlier cases.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。8-page v2 preprint’s four-row/widest-strip recurrence proves the trinomial case only after a conjugate-growth contradiction using its Appendix-A Fourier estimate; no independently certified finite interface was obtained.。定位。PDF pp. 1--5 (Theorem 1; Lemmas 2--3; Proposition 4).。全卷 8 页。后续条件。Audit the Fourier-kernel bound and algebraic-conjugate step, then supply a normalized finite-support coefficient recurrence before implementing a binary-factor certificate.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The v2 preprint includes a detailed widest-strip proof, but its use of the Appendix-A Fourier coefficient bound and the algebraic-conjugate reduction has not been independently certified in a reusable finite interface.。定位。Physical pp. 1--5 state Theorem 1, Lemmas 2--3 and Proposition 4; pp. 5--8 contain the Fourier-bound proof and formalization note.。全卷 8 页。后续条件。Audit Proposition 4 and its Appendix-A summability estimate, then expose a normalized finite-support coefficient-array recurrence and its algebraic conjugate assumptions.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The v2 preprint gives a self-contained proof of the normalized trinomial case. Its coefficient-array recurrence, conjugate reduction, Fourier multiplier and Appendix-A summability estimate yield a narrowly callable theorem for a supplied finite binary product with a monic nonnegative trinomial factor。定位。Physical pp. 1--5, Theorem 1, Lemmas 2--3 and Proposition 4; pp. 6--7, Appendix A proof of the Fourier estimate。全卷 8 页。后续条件。A caller must certify the exact finite polynomial factorization, its normalization, monicity and nonnegative coefficients. Factors with four or more terms require separate results。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6, 7。Apply only to a caller-certified finite normalized binary polynomial product whose monic nonnegative trinomial factor is 1+aX^r+X^m. The conclusion is a=1 and binary factors. [方法说明](../../math-unfair-polynomial-trinomial-factors/references/baravelli-trinomial-source.md)。
- 复核记录。2026-11-30T17:13:38+08:00。adopted-local。component。
- 本次依据。固定 v2 原件物理页 5–7 的系数恒等式、导数矩、能量和最后标量论证用 SymPy 精确重放。渲染页面核对末段常数为 3/2。四行阵列、代数共轭及 Fourier／Parseval 从其原稿依赖继续核对。 [精确代数重放](../../math-unfair-polynomial-trinomial-factors/references/baravelli-v2-algebra-replay.md)

## 代数、半群与对称函数

### Characterizations of E-finite algebras and conjectures on brick-finiteness

- 来源与本机版本。Haruhisa Enomoto。Hexagon 2611.01059v1。43 页。SHA-256 为 `187e8ddcf4835b3c3c4dc01987e661eef0206ee2f6f4b99d1a8c453cbaff3fc3`。 [作者题录](https://haruhisa-enomoto.github.io/papers/e-finite-characterizations/) · [固定版本](https://hexagonmath.org/2611.01059v1)
- 复核记录。2026-11-30T16:44:00+08:00。scoped-reference。statement。
- 本次依据。物理页 3–4 区分任意域、无限域和代数闭域的陈述。Theorem B 的等价适用于有限维代数、简单模同构类至多两个。按来源版次和假设登记。证明链及给定代数的 brick-finiteness 证书各自需要核对。 [调用条件](../../math-l17-filtered-linear-algebra-certificates/references/enomoto-e-finite-rank-two.md)
- 复核记录。2026-11-30T17:13:38+08:00。adopted-local。component。
- 本次依据。固定 v1 第 8 节的 Lemmas 8.1–8.2、Proposition 8.3 与 Theorem 8.4 说明应核对完整 Stern–Brocot 列表上的 presilting 证书。有限 A2 例重算两个 Hom 维数 1、0，以及唯一中介向量 (1,-1) 的自 Ext 障碍为零。一般 rank-two 结论的其他前提和外部依赖持续列在来源卡。 [调用条件与 A2 样例](../../math-l17-filtered-linear-algebra-certificates/references/enomoto-e-finite-rank-two.md)
- 已采用构件。A2 例的有理路径代数与局部 presilting 核验。 [A2 样例](../../math-l17-filtered-linear-algebra-certificates/references/enomoto-e-finite-rank-two.md)

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l17-filtered-linear-algebra-certificates@98e41a3427305f2b2aa464ac453acab0f2374281b3460167dc18f54aeac901a9。
- 处置依据。Published Hexagon 2611.01059v1 PDF hash matched the indexed source. Actual exact replay: `python -B scripts/check_enomoto_a2_rank_two.py` returned Hom(P2,P1)=1, Hom(P1,P2)=0, the sole mediant (1,-1), boundary rank 1, e(Z,Z)=0, and finite fan upper bound 5. Scope is only this Q A2 witness, not the general rank-two conclusion.

### An extriangulated category with no triangulated embedding

- 来源与本机版本。Haruhisa Enomoto。Hexagon 2611.00805v2。13 页。SHA-256 为 `8ea4a5986f14dd2be2a975c33ba6895149c8d08f85bc0a23ceed834cb437d153`。 [作者题录](https://haruhisa-enomoto.github.io/papers/extriangulated-no-triangulated-embedding/) · [固定版本](https://hexagonmath.org/2611.00805v2)
- 复核记录。2026-11-30T16:44:00+08:00。adopted-local。component。
- 本次依据。核对物理页 2–3 的 Theorem B，并对有限逆链投影独立给出逐项提升证明。核验器以有理消元检查给定有限链的转移秩、逆极限维数和投影秩。序数标记的无限系统及外三角嵌入的范畴论结论各有额外依赖。
- 已采用构件。三项有理链的逆极限维数为 3，投影秩为 1、2、3。强制满射的模式拒绝反例。 [有限逆系统投影](../../math-cohomological-transfer/references/enomoto-inverse-system-projection.md)

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-cohomological-transfer@604c1f0293f5db998e7f8bb44972f33afa9d7a6e7c2cadc14942171addeb7f64。
- 处置依据。Published Hexagon 2611.00805v2 PDF hash matched the indexed source. Actual exact replay: `python -B scripts/check_inverse_limit_projections.py examples/enomoto-finite-chain-positive.json` returned dimensions (1,2,3), map ranks (1,2), inverse-limit dimension 3, projection ranks (1,2,3), and all projections surjective. Scope is only this finite rational-chain computation, excluding ordinal/infinite and categorical embedding conclusions.

### A Koteljanskii inequality for permanents

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。9 页。SHA-256 为 `783c4168003ca8ba2325f17e3b6eb1a56c5058cff63e73835978d670a94ae484`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/perm-m-matrix/v1/perm-m-matrix-v1.pdf)
- 原文位置。local PDF pp. 1–4 (Theorem 1.1, Proposition 2.2, Lemma 2.3); pp. 5–6 (counterexample and scope)
- 局部构件。For a positive-diagonally symmetrizable inverse M-matrix, convert principal permanents into complex-Gaussian squared-modulus moments, prove the density MTP2, then obtain log-supermodularity by tilted FKG.
- 依赖。The proof page explicitly depends on the Gaussian permanent-moment representation, Ginibre correlation inequality for the Ising expansion, and Karlin–Rinott FKG for MTP2 densities; it excludes nonsymmetrizable inverse M-matrices by its own counterexample.
- 审阅状态。candidate — preprint-audited MTP2/tilting template, usable only with the symmetry, inverse-M, positivity, and finite-moment hypotheses retained.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。9-page draft proves a permanent Koteljanskii inequality only for positive-diagonally symmetrizable inverse M-matrices, via Gaussian moments, Ginibre correlation and MTP2/FKG tilting; it includes a nonsymmetrizable counterexample.。定位。PDF pp. 1--6 (Theorem 1.1, Proposition 2.2, Lemma 2.3 and counterexample).。全卷 9 页。后续条件。Independently audit the Gaussian moment representation, Ginibre and Karlin--Rinott inputs and certify inverse-M, positive-diagonal similarity and finiteness hypotheses for any matrix caller.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The Koteljanskii conclusion uses Gaussian permanent moments, Ginibre correlation and MTP2 tilted FKG. The source itself gives a nonsymmetrizable counterexample.。定位。physical pp. 1--6, Theorem 1.1, Proposition 2.2 and Lemma 2.3。全卷 9 页。后续条件。Certify inverse-M and positive diagonal symmetrizability for a caller matrix, then independently audit the Gaussian, Ginibre and Karlin--Rinott inputs and finite-moment premise.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The source theorem has a finite exact caller contract: nonnegative symmetrizable inverse M-matrix premises and log-supermodularity of all principal permanents; an exact rational checker now verifies individual instances。定位。physical pp. 1--4 (Theorem 1.1, Proposition 2.2, Lemma 2.3); pp. 5--6 (nonsymmetrizable counterexample)。全卷 9 页。后续条件。For the general theorem retain the Gaussian moment, Ginibre, Karlin--Rinott/FKG, and finite-moment dependencies. The finite checker does not discharge them and excludes the source's nonsymmetrizable counterexample class。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6。General source theorem only for positively diagonally symmetrizable inverse M-matrices. The supplied script exactly verifies the matrix-class premises and all subset-pair inequalities for a finite rational instance, not the general Gaussian/FKG theorem. [方法说明](../../math-permanent-inequality-contracts/references/sra-koteljanskii-inverse-m.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-permanent-inequality-contracts@f2ee712d6ccaf260a79a8e65e8404707d8147e0b5d1cd760aa91e6a0adbad375。
- 处置依据。重算 perm-m-matrix-v1.pdf 哈希一致；物理页1–4限定正对角相似可对称的逆M矩阵，并给出MTP2/倾斜论证，页5–6列出非对称反例。Fraction 检查器对正2×2夹具认证16个子集对且最小松弛为0，并按预期拒绝非对称相似夹具；不替代Gaussian、Ginibre或FKG输入。

### A Proof of McLeod's 1959 Conjecture on Complete Homogeneous Symmetric Ratios

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。11 页。SHA-256 为 `797790ddf9082e835141137c1fbeb6d3f7b977066a9c64cb1208afe5bf83de75`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/mcleod-hk/v1/mcleod-hk-v1.pdf)
- 原文位置。local PDF pp. 1–2 (Theorem 1.1 and strategy); pp. 3–5 (queueing and tensorization proof); p. 6 (power extension)
- 局部构件。Convexity/subadditivity of (h_{ell+r}/h_ell)^(1/r) through a closed-queue throughput representation for h_{k-1}/h_k and an auxiliary-variable tensorization curvature coupling.
- 依赖。The proof uses the closed Gordon–Newell queue stationary/throughput formula and standard finite-state ergodic facts (Appendix A), then the paper's tensorization/Hessian limiting argument; no external publication status is asserted by the local v1.
- 审阅状态。candidate — preprint-audited symmetric-polynomial/queueing technique; keep x in R_+^n, ell&gt;=0, r&gt;=1 and the stated homogeneous-ratio normalization.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。11-page draft states convexity/subadditivity of (h_{ell+r}/h_ell)^(1/r) on R_+^n, using closed-queue throughput plus auxiliary-variable tensorization; the queue and curvature coupling are not independently audited.。定位。PDF pp. 1--6 (Theorem 1.1, queueing and tensorization proof).。全卷 11 页。后续条件。Audit the finite-state closed-queue formula and tensorization/Poincare limiting argument before promoting a symmetric-polynomial inequality routine.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The formula h_(ell+r)/h_ell is a self-contained finite rational expression. Its exact evaluation can be separated from the draft's global queueing and tensorization proof.。定位。physical pp. 1--6, Theorem 1.1 and complete-homogeneous ratio definition。全卷 11 页。后续条件。Global convexity and subadditivity still require the source theorem or an independent proof of the closed-queue and tensorization steps.。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6。Exact finite evaluation of h_(ell+r)/h_ell for a supplied nonnegative rational vector. The global convexity and subadditivity claim is excluded. [方法说明](../../math-symmetric-polynomial-ratio-certificates/references/wave9-mcleod-finite-ratio.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-symmetric-polynomial-ratio-certificates@bb0c808c22c510d970fcf3083d554af50d7c2973f863d6c56e95cf0992ae8b9b。
- 处置依据。复算 SHA-256 一致。物理页 1--6 给出 G_(ell,r)^r=h_(ell+r)/h_ell 及队列/张量化证明框架；随附有理输入重放 ell=2、r=3、h_ell=7、G^r=9。该有限值不认证全域凸性或次可加性。

### A new proof of van der Waerden's inequality, and beyond

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。31 页。SHA-256 为 `847c0df5f3dfaa5a6a87bb8c226ee0ec77ba0341d98d51ea3ab48d0ee9b247ed`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/gurvits-lower/v1/gurvits-lower-v1.pdf)
- 原文位置。local PDF pp. 1, 5–7 (permanent theorem, pair averaging and completion); pp. 11–12 (Lorentzian extension/remainder)
- 局部构件。Monotone pair-averaging of a maximum-entropy correlation functional, obtaining van der Waerden and partial-matching bounds from a quadratic Alexandrov–Fenchel cofactor inequality.
- 依赖。The local proof uses Gibbs parameters/entropy duality and the quadratic Alexandrov–Fenchel inequality; the Lorentzian generalization assumes the corresponding contraction inequality. Published classical theorem names in the text are inputs, not re-proved here.
- 审阅状态。candidate — preprint-audited entropy/averaging framework, conditional on the precise Alexandrov–Fenchel or Lorentzian hypothesis and not a replacement for those inputs.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。31-page draft’s pair-averaging entropy proof of van der Waerden and extensions takes quadratic Alexandrov--Fenchel as the decisive input; it is not a replacement proof of that inequality.。定位。PDF pp. 1, 5--7, 11--12 (permanent theorem, averaging and extension).。全卷 31 页。后续条件。For any application, state the precise Alexandrov--Fenchel or Lorentzian contraction premise and audit entropy-duality/averaging conditions.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The draft's entropy monotonicity is explicitly reduced to its quadratic Alexandrov--Fenchel inequality, including the pair-averaging step used for the permanent bound.。定位。physical pp. 1, 5--7 and 11--12, Theorem 1.1, pair averaging and Lorentzian extension。全卷 31 页。后续条件。Certify the exact quadratic Alexandrov--Fenchel premise for the supplied coefficient form and separately audit the Gibbs-duality and pair-averaging hypotheses.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The v1 source gives a reusable entropy/correlation route for the van der Waerden lower bound, with matrix normalization and the cofactor inequality made explicit。定位。physical pp. 3--6 (entropy averaging and proof); pp. 9--11 (separate Lorentzian extension)。全卷 31 页。后续条件。For a new application, certify positivity/doubly-stochastic normalization, the cofactor Alexandrov--Fenchel input, and any boundary continuation; the Lorentzian extension additionally needs its stated M-convex and inertia hypotheses。
- 已采用构件。物理页 3, 4, 5, 6, 9, 10, 11。Source-preserving route for a positive doubly stochastic square matrix after the cofactor correlation inequality and boundary continuation are supplied. The pp. 9--11 extension additionally requires the source's M-convex-support and contraction-inertia premises. [方法说明](../../math-permanent-inequality-contracts/references/sra-entropy-averaging-vdw.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-permanent-inequality-contracts@f2ee712d6ccaf260a79a8e65e8404707d8147e0b5d1cd760aa91e6a0adbad375。
- 处置依据。重算 gurvits-lower-v1.pdf 哈希一致；物理页3–6给出正双随机矩阵的熵/成对平均与二次 Alexandrov–Fenchel 前提，页9–11明确Lorentzian推广另需M凸支撑和惯性条件。索引未把数值永久式计算当作一般证明，范围与原件一致。

### A sharp Brégman–Minc bound for permanents

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。12 页。SHA-256 为 `1610d9f183733a5c3b37c6b29622b38dcf7ea9e933819b3b917f52da2fee57b1`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/gurvits/v1/gurvits-v1.pdf)
- 原文位置。local PDF pp. 1–3 (Theorem 1.1 and scalar Gamma lemma); pp. 7–8 (simplex completion and permanent/equality argument)
- 局部构件。Sharp permanent bound for entrywise phi(A), phi(x)=Gamma(1+1/x)^(-x), via a scalar simplex inequality then Hölder separation of normalized minors; yields an Orlicz row-norm corollary.
- 依赖。The proof derives its scalar representation from Weierstrass's Gamma product and Tonelli, then uses the paper's simplex inequality and Hölder induction. Its equality characterization assumes the stated row-stochastic, square, nonnegative setting.
- 审阅状态。candidate — preprint-audited permanent/Gamma-function module; preserve phi's exact normalization and all row-stochastic/nonnegative hypotheses.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。12-page draft states per(phi[A]) <= 1 for nonnegative row-stochastic A with phi(x)=Gamma(1+1/x)^(-x), but its scalar simplex inequality and Gamma/Tonelli proof route have not been independently audited.。定位。PDF pp. 1--3, 7--8 (Theorem 1.1, Gamma lemma, simplex completion and equality).。全卷 12 页。后续条件。Audit the scalar simplex lemma and equality induction while retaining square, nonnegative, row-stochastic normalization and exact phi(0)=0 convention.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The stated row-stochastic permanent bound depends on the scalar simplex inequality derived through the Gamma-product and integral representation, followed by the equality induction.。定位。physical pp. 1--3 and 7--8, Theorem 1.1, scalar lemma and simplex completion。全卷 12 页。后续条件。Independently verify the scalar simplex lemma, its Tonelli justification and the equality induction while retaining square, nonnegative, row-stochastic input and phi(0)=0.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The v1 source states a sharply scoped Gamma-normalized permanent bound for nonnegative row-stochastic square matrices and records its simplex/induction proof route。定位。physical p. 1 (Theorem 1.1); pp. 3--8 (scalar reduction and induction)。全卷 12 页。后续条件。For symbolic use, preserve square row-stochastic normalization and phi(0)=0, then check the scalar-simplex, Gamma, Tonelli, and induction dependencies for the intended argument。
- 已采用构件。物理页 1, 3, 4, 5, 6, 7, 8。For a nonnegative row-stochastic square A, preserve phi(x)=Gamma(1+1/x)^(-x) with phi(0)=0 and the source's scalar-simplex, Gamma, Tonelli, and induction dependencies. [方法说明](../../math-permanent-inequality-contracts/references/sra-bregman-minc-gamma.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-permanent-inequality-contracts@f2ee712d6ccaf260a79a8e65e8404707d8147e0b5d1cd760aa91e6a0adbad375。
- 处置依据。重算 gurvits-v1.pdf 哈希一致；物理页1陈述非负行随机方阵的 per(φ[A])≤1 与φ(0)=0，页3给出Gamma/Tonelli积分表示，页7–8完成边界与归纳。索引保留标量单纯形、Tonelli及归纳依赖，未把它推广为任意逐项变换。

### A simple primitive axial algebra with a disconnected non-annihilation graph, and a decomposable axial block

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `6e02d61590ee5b2efe3a3325f0bae35c3a6b5f4c86ec24232028be96a518f304`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/axial-nonannihilation/note.pdf)
- 原文位置。local PDF pp. 1, 4–5 (definitions, explicit multiplication/eigenbasis, simplicity and graph computation)
- 局部构件。A four-dimensional rational algebra claimed to be a simple primitive axial algebra for an enlarged Jordan-type fusion law while its chosen-axis non-annihilation graph is disconnected.
- 依赖。The argument computes eigenvectors/fusion products and proves simplicity by explicit linear-function separation; applicability to the named conjectures depends on the precise axial-algebra/fusion-law conventions cited in the paper, which were not independently checked.
- 审阅状态。held — finite example is plausible but unrefereed and convention-sensitive; require an independent multiplication-table/fusion verification before using it as a counterexample.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The author manuscript supplies a closed four-dimensional rational multiplication table and the finite eigenvector, rank, and reconstruction identities used in the simplicity argument; all replayed identities are exact and self-contained.。定位。Theorem A (p. 2); Definitions 2.1--2.4 and section 3 proof (pp. 4--5)。全卷 11 页。后续条件。None for the bounded table replay; a general axial-algebra classification would require separate definitions and hypotheses.。
- 已采用构件。物理页 2, 4, 5。Exact rational replay of the supplied four-dimensional multiplication table, its displayed eigenspace/fusion witnesses, and its finite simplicity certificate only. [方法说明](../../math-finite-nonassociative-algebra-audits/references/recent-05-axial-nonannihilation.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-nonassociative-algebra-audits@e27aa23197702d80aa3cd217b7c17e96b60e53bfa8dfbb111758eb9a60c061a1。
- 处置依据。作者稿（2026-09，11 物理页；未见正式发表标识）哈希复算一致。核对 pp.2、4--5 的 Q 上四维乘法表和函数行；实际以精确 Fraction 重放，幂等元、特征向量、fusion square、P_c、重构及 xc 非零均通过，函数矩阵秩 4，扰动负例被拒绝。仅限给定乘法表，不作轴代数分类或 fusion-law 转移。

### A terrace for the alternating group `A_7`

- 来源与本机版本。其他 GitHub 作者。作者公开稿。9 页。SHA-256 为 `665e1e254dcd6bd7bf911b953e2b374f1fc3ad18f5b6f6c8e13195aa7b537ea0`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/a7-terrace/note.pdf)
- 原文位置。local PDF pp. 1, 5 (explicit encoded terrace and proof of Theorem 1); p. 4 (published consequences)
- 局部构件。Encoded 2520-term arrangement for A_7; an injective row encoding and a quotient-edge matching are intended to certify the terrace condition.
- 依赖。Theorem 1 reduces the claim to finite assertions (R1), (R2), and (S) about the supplied data; its wider symmetric-sequencing consequences import Anderson–Ihrig and survey results. The actual 2520-row data/certificate was not independently replayed.
- 审阅状态。held — finite computational certificate only; require the data file, parser and independent exact replay before treating A_7 as verified.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The manuscript describes a 2,520-point Lean certificate, but the checked PDF gives neither a pinned source revision nor the certificate data needed to reproduce the asserted terrace.。定位。Abstract (p. 1); construction and Lean-data discussion (pp. 4--5)。全卷 9 页。后续条件。Versioned Lean source and data files, plus an actual Lean build of the listed construction.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The paper reduces the A7 terrace claim to finite conditions R1, R2, and S, but the PDF does not contain the 2,520-row data, a pinned Lean source tree, or a replayable certificate.。定位。Physical pp. 2 and 4--5, Theorem 1, Lemma 1, and its stated R1/R2/S certificate reduction.。全卷 9 页。后续条件。Obtain a versioned data and Lean repository, build it with the stated toolchain, and independently check the stored permutations and quotient matching.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The local 9-page author manuscript was hash-checked. Public revision 6334a95f2e0c2396f492f3476c1d4ce80e4106ab supplies the packed A7 data; an independent standard-library decoder checked all 2,520 distinct even rows and all 2,519 stated quotient conditions. Lean itself was unavailable, so only the finite data certificate is adopted。定位。physical pp. 2, 4-5; public lean/Research/TaskR/A7/Data.lean。全卷 9 页。后续条件。A matching Lean toolchain is still needed only to replay the repository's kernel proof and any consequences beyond this finite terrace。
- 已采用构件。物理页 2, 4, 5。Verifies an explicit ordering of all even permutations and the directed-terrace quotient counts; the A7 replay reads the documented packed public Data.lean format. It does not replay Lean or assert broader consequences. [方法说明](../../math-finite-permutation-terrace-certificates/references/a7-packed-witness.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-permutation-terrace-certificates@9c1d92bf20d3a4387b7dab3d1094369548d3f3ab1ccf676ff60a74009f58e4f5。
- 处置依据。原件哈希与 9 个物理页一致。物理页 2、4–5 的压缩 A7 证书已用同一作者源树的 Data.lean（SHA-256 a00e8ea10e48bc11fd4fbd473defe9c025b487b88acc8f98d82f5ce952289ab7）独立解码：2520 个互异偶排列、2519 个相邻商条件均通过，basic terrace 且 directed=false。CheckA7.lean 哈希 f0109deca01ed29c02bcc8a6bb7a4b5ba9484890e5c9ac9f0e27f25827637ef1；未重放 Lean 内核或更广后果。

### An axial algebra whose automorphism group does not preserve its Frobenius form: an answer to a question of Shpectorov

- 来源与本机版本。其他 GitHub 作者。作者公开稿。6 页。SHA-256 为 `fb6d86171badb285190f775523cbcc00424f8e87b17e2c54ab95917382516329`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/axial-frobenius/note.pdf)
- 原文位置。local PDF pp. 2–5: Theorem 1; coordinate proof; Lean statement/module map
- 局部构件。Finite-field structure-constant audit: diagonalize each multiplication map, verify fusion products and Frobenius identities, then check a signed automorphism.
- 依赖。Works over F_11 and uses the definitions/question attributed to Gorshkov–Shpectorov; kernel check is asserted for external ai4math-results v1.20.0, Mathlib v4.34.1 (commit d13f23b7), not bundled in the PDF.
- 审阅状态。candidate—finite explicit algebra component only; theorem claim remains dependent on the separately hosted Lean artefact.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The finite F_11 multiplication table and form constraints are concrete, but a useful transfer needs a separate exact finite-field solver for every associative bilinear form and a source-specific replay of the claimed axial data.。定位。Displayed algebra and form data (pp. 2--4)。全卷 6 页。后续条件。Implement and test the F_11 table/form linear-system replay; verify the linked Lean formalization only if it is invoked as evidence.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The displayed F_11 multiplication table, diagonal form and basis swap yield a closed finite calculation. Exact modular replay verifies the Frobenius identities, one-dimensional associative-form space, swap automorphism, sign change and invertibility of the four axis multiplications.。定位。Physical pp. 2--4 displayed product, form, eigenvector computation and proof of Theorem 1.。全卷 6 页。后续条件。The bounded replay needs no external dependency. Fusion-law conventions and any claim about the external Lean build remain outside the checker.。
- 已采用构件。物理页 2, 3, 4。Exact replay of the supplied four-dimensional F_11 multiplication table and form identities only. [方法说明](../../math-finite-nonassociative-algebra-audits/references/recent-01-axial-f11-frobenius.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-nonassociative-algebra-audits@e27aa23197702d80aa3cd217b7c17e96b60e53bfa8dfbb111758eb9a60c061a1。
- 处置依据。作者稿（2026-11-13，6 物理页；未见正式发表标识）哈希复算一致。核对 pp.2--4 的 F_11 乘法表、对角型与交换；实际模 11 重放给出幂等/交换、Frobenius 恒等式、交换自同构和变号均为真，结合双线性型空间维数为 1，四个左乘均可逆。仅限该有限表恒等式，不含 fusion-law 文献约定或 Lean 构建。

### Complete mappings of the Brauer and partial Brauer monoids

- 来源与本机版本。其他 GitHub 作者。作者公开稿。16 页。SHA-256 为 `35bc80dc9ec4051a1511c0ce9a0e86af7fe6efef1ae1a1b8dff586bbc0574979`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/brauer-complete-mappings/note.pdf)
- 原文位置。local PDF pp. 1–4: abstract, Theorem 1.1 and reduction table; pp. 5–8: Rees coordinates and construction
- 局部构件。Rees 0-matrix complete-mapping construction using half-diagrams, parity of the index set, and a complete mapping on the maximal subgroup.
- 依赖。Uses Araújo–Bentz–Cameron–Hendrey–Kinyon principal-factor reduction and Hall–Paige; Lean verification is asserted in §9 but not bundled.
- 审阅状态。candidate—explicit finite-semigroup construction is auditable in the text, with external reduction/formalization dependencies retained.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The checked author manuscript invokes reduction results and diagram terminology external to the supplied proof; the exact partial-Brauer definition/version must be settled before a reusable mapping checker can be scoped.。定位。Theorem 1.1 and reduction setup (pp. 2--5)。全卷 16 页。后续条件。A stable published or corrected version and the precise external reduction and partial-Brauer conventions used by the theorem.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The asserted complete-mapping classification depends on external Rees-principal-factor conventions, Hall--Paige reductions, and a reported Lean formalization that were not supplied for replay.。定位。physical pp. 1--5, Theorem 1.1 and Table 1。全卷 16 页。后续条件。Fix the exact principal-factor and partial-Brauer conventions, then build the cited Lean release or independently verify the rank-two and rank-three reductions.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The source explicitly describes rank-two and rank-three Rees 0-matrix constructions for Brauer and partial Brauer principal factors. Its extension to complete-mapping classifications relies on external principal-factor reductions, Hall--Paige input and an external Lean development。定位。Physical pp. 1--8, Theorem 1.1, Rees coordinates, Lemmas 4.3--4.4 and rank-two/three construction; pp. 9--16, remaining reductions and formalization。全卷 16 页。后续条件。Fix the cited Rees and partial-Brauer conventions, verify the imported principal-factor reduction and Hall--Paige step, then replay the claimed formal development or isolate a finite rank-two construction certificate。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Local manuscript; publication status was not verified. Physical pp. 4--7 define Rees 0-matrix multiplication and give the explicit even-index Z/2Z quotient construction. An independent implementation verifies, for supplied finite sandwich matrices with identity diagonal, that both the displayed map and x -> x f(x) are bijections; positive and sparse 2-index cases pass。定位。physical pp. 4--7: Rees coordinates and Lemma 4.3 even-index quotient construction。全卷 16 页。后续条件。The adoption does not construct Brauer or partial-Brauer diagrams, prove the alternating-group lift, apply Hall--Paige, or establish any principal-factor or monoid classification。
- 已采用构件。物理页 4, 6, 7。Exact finite verification of the even-index quotient complete map for a supplied Rees sandwich matrix; no diagram-monoid or classification conclusion. [方法说明](../../math-rees-zero-complete-mappings/references/rees-even-index-complete-map.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-rees-zero-complete-mappings@11091cbd4cb906260abb5bd9d10fa3ee6487c0cb112997dcf3224df90471c0bc。
- 处置依据。复算 SHA-256 一致。物理页 4、6--7 定义 Rees 0-matrix 并给出偶数指标的 Z/2Z 完全映射公式；2x2 对角零实例重放 map_bijective=true 且 product_map_bijective=true。未采纳提升引理、图单子或分类结论。

### Inverse Problem in Difference Galois Theory

- 来源与本机版本。其他 GitHub 作者。作者公开稿。14 页。SHA-256 为 `945652e0952b6f59f6372d83e3f8cd9c8e9e0d020a4ffcd24ac84b44a6747d37`。 [发布入口](https://mechmath.github.io/publication/inverse-galois/)
- 原文位置。arXiv:2611.11397 (author preprint, 8 Nov 2026); local PDF pp. 2–13, Theorems 1.1, 2.8 and construction.
- 局部构件。Shift-difference Picard–Vessiot realization via a coefficient-group rigidity criterion.
- 依赖。Requires K=C(x), σ(x)=x+1, C algebraically closed of characteristic 0, an embedded closed G≤GL_n(C) with cyclic G/G°, van der Put–Singer coefficient-group results, and the manuscript's singularity/semisimple-limit construction.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。This is an arXiv preprint whose inverse-difference-Galois construction depends on broad external difference-Galois machinery and a non-finite singularity construction; no bounded operation is supplied for independent replay here.。定位。Abstract and main theorem statement (pp. 1--2)。全卷 14 页。后续条件。Check the cited difference-Galois prerequisites and isolate a finite constructive subroutine with explicit input/output semantics.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The inverse difference-Galois realization is a preprint-level global construction over C(x), depending on Picard–Vessiot prerequisites, singularity conditions, rigidity and a generating-curve construction. It does not specify a bounded finite construction for a supplied group.。定位。Physical pp. 1–3 give the theorem and imported coefficient-group criterion; pp. 4–13 give rigidity, singularity and construction arguments.。全卷 14 页。后续条件。Check the stated difference-Galois prerequisites and derive an explicit finite construction with input representation, coefficient output and independently verified Galois-group certificate.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The inverse difference-Galois realization remains a global existence construction over C(x), depending on the cited coefficient-group criterion, Picard--Vessiot theory, a rigidity theorem, and singularity construction; it has no bounded coefficient-output interface for a supplied group。定位。Physical pp. 1--3, Theorem 1.1, cyclic component condition, coefficient-group criterion, and rigidity/descent discussion。全卷 14 页。后续条件。Verify the cited difference-Galois prerequisites and produce an explicit group representation to A(x) construction with a Galois-group certificate。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Physical p. 11 gives a finite cyclic Picard–Vessiot-ring construction whose exponent-generation condition is independently checkable. The general inverse realization remains outside the extracted scope。定位。Physical p. 11, Section 4.4 (finite cyclic group construction)。全卷 14 页。后续条件。For the global theorem, independently verify the coefficient-group criterion, rational-line rigidity, singularity construction, and Picard–Vessiot hypotheses。
- 已采用构件。物理页 11。Only for a caller-supplied finite-order diagonal representation with a primitive m-th root and gcd(m,e_1,...,e_n)=1. Certifies the finite cyclic construction, not a general inverse difference-Galois realization. [方法说明](../../math-finite-cyclic-difference-pv/references/finite-cyclic-pv-source.md)。

### Irreducibility Testing of Sparse Polynomials over Integers is NP-hard and Probabilistic Polynomial Time

- 来源与本机版本。其他 GitHub 作者。作者公开稿。18 页。SHA-256 为 `1ad33a8a38ac0e351a29753ff2961ba5f2f87d8e14e717a1751096599b582ce1`。 [发布入口](https://mechmath.github.io/publication/sparse-irr/)
- 原文位置。arXiv:2610.37179v1 (27 Oct 2026); local PDF pp. 3–13, Theorems 2/4/10 and Appendix A.
- 局部构件。Sparse-polynomial irreducibility reduction and modular-root majority test.
- 依赖。Hardness uses the displayed 3-CNF-to-gap-polynomial construction; PP/PSPACE upper bound additionally depends on Cureton–Thorner's zero-free theorem and Frei–Sofos–Widmer's effective prime-ideal estimate, plus the stated sparse encoding and cutoff analysis.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The preprint's sparse-irrationality conclusion uses quantitative input attributed to external results; the required parameter ranges and the actually used preprint versions need proof-chain checking before any transfer.。定位。Abstract and stated quantitative setup (pp. 1--3)。全卷 18 页。后续条件。Verify the cited quantitative sparse-polynomial and irrationality estimates at the stated ranges, including their preprint versions.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The sparse irreducibility hardness and PP claim depend on the displayed exact-3-CNF reduction plus recent quantitative zero-free and prime-ideal estimates. The Lean account explicitly retains those literature estimates as hypotheses, so it does not independently certify the unconditional complexity conclusion.。定位。Physical pp. 2–3 state Theorems 2 and 4 plus formalization scope; pp. 8–13 use the external analytic estimates and cutoff; pp. 16–18 describe retained hypotheses.。全卷 18 页。后续条件。Verify the cited zero-free and effective prime-ideal theorems at the required parameters and audit the reduction/cutoff proof, including the actual formalization build if it is to serve as evidence.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Lemma 5's exact-3-CNF-to-root-of-unity polynomial table and its assignment encoding are explicitly stated and have a bounded integer replay. The adoption deliberately omits the paper's irreducibility and complexity conclusions。定位。Physical pp. 3--4, Lemma 5, literal polynomials, S/A/B/F construction, and root-of-unity proof。全卷 18 页。后续条件。None for construction of the finite table; irreducibility/hardness requires the cited lifting-gap argument, and the PP upper bound also requires the stated analytic estimates。
- 已采用构件。物理页 3, 4。Finite exact-3-CNF sparse polynomial construction only; no irreducibility or complexity conclusion. [方法说明](../../math-l05-csp-sat-smt-encoding/references/sparse-cnf-root-unity-encoding.md)。

### Medial racks and quandles of prime order: a proof of a conjecture of Vojtěchovský and Yang

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `f957e18c52d09b7cabea84f1e1ea36e4bd7e6e0225373d85bdf8de6372ebe36d`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/prime-medial-racks/note.pdf)
- 原文位置。Author-hosted manuscript, 22 Nov 2026, PDF pp. 1–7, Theorems 1–2 and Lean discussion; no journal/preprint identifier stated.
- 局部构件。Prime-order medial-rack classification through displacement groups and affine quandles.
- 依赖。Requires prime cardinality, medial and rack axioms, and the non-2-reductive branch; the claimed Lean statements need the referenced source files. It neither classifies composite orders nor arbitrary racks.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The source gives an explicit finite affine operation on Z/pZ and the exact identities needed for a bounded exhaustive table replay. The extracted checker validates concrete witnesses without importing the classification claim.。定位。Theorem 7 (p. 1); affine construction and proof (pp. 4--6)。全卷 10 页。后续条件。None for supplied affine witnesses; arbitrary-rack classification remains outside this component.。
- 已采用构件。物理页 1, 4, 5, 6。Exhaustive finite validation of a supplied prime-order affine medial rack only; not an arbitrary-rack classifier. [方法说明](../../math-finite-nonassociative-algebra-audits/references/recent-05-medial-racks.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-finite-nonassociative-algebra-audits@e27aa23197702d80aa3cd217b7c17e96b60e53bfa8dfbb111758eb9a60c061a1。
- 处置依据。作者稿（2026-11-22，10 物理页；未见正式发表标识）哈希复算一致。核对 p.1、pp.4--6 的仿射素阶构造；实际枚举 p=5、lambda=2 的运算表，idempotent、左平移双射、左自分配和 medial 全部通过，且非 2-reductive，lambda=1 负例被拒绝。仅限给定有限仿射见证，不是任意 rack 分类器。

### Monotonicity of Turán-ratios of symmetric polynomials

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。10 页。SHA-256 为 `9726933164c82aabc3a86746ef776517e25622b0ef450d0d1adfd4930ae771ed`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/sym-turan/v1/sym-turan-v1.pdf)
- 原文位置。Sra author preprint v1; local PDF pp. 1–10, Theorem 1.1 and the one-row/Meixner proof; no archival identifier stated in the local copy.
- 局部构件。Schur specialization Turán-ratio monotonicity, including a Meixner-zero argument for one-row shapes.
- 依赖。Needs a Schur polynomial with λ padded to n parts, S_{λ,i}=s_λ(1^{n-i},x^i), x&gt;1, and λ_1&gt;λ_n; the Macdonald assertion at the end is conjectural, not a reusable theorem.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The symmetric-function inequality has a clear statement, but its useful computational specialization depends on the paper's bialternant and maximum-principle machinery; no finite symbolic certificate or parameter interface is isolated yet.。定位。Main theorem and proof setup (pp. 1--4)。全卷 10 页。后续条件。Specify a finite partition/specialization input model and independently replay the cited symmetric-function identities in that model.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。For rational specializations the Schur Turan ratio has an exact Jacobi--Trudi determinant evaluation, independent of the draft's maximum-principle proof.。定位。physical pp. 1--4, Theorem 1.1, Turan-ratio definition and Toda proof setup。全卷 10 页。后续条件。The all-x monotonicity theorem still requires the bialternant/Toda maximum-principle proof. The manuscript's Macdonald conclusion remains conjectural.。
- 已采用构件。物理页 1, 2, 3, 4。Exact finite comparison of two rational Schur Turan-ratio specializations. Whole-interval monotonicity and the conjectural Macdonald extension are excluded. [方法说明](../../math-symmetric-polynomial-ratio-certificates/references/wave9-schur-turan-finite-ratio.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-symmetric-polynomial-ratio-certificates@bb0c808c22c510d970fcf3083d554af50d7c2973f863d6c56e95cf0992ae8b9b。
- 处置依据。Sra v1 作者预印本《Monotonicity of Turán-ratios of symmetric polynomials》物理页1--4定义 T_{λ,i} 与定理1.1；已重算有限 Jacobi--Trudi 例 λ=(2,1), n=3, i=1: T(2)=9/8<T(3)=4/3。只确认该有理输入比较，不代替全区间单调性或文末 Macdonald 猜想。

### On a Rank Nullstellensatz Conjecture for Noncommutative Polynomials

- 来源与本机版本。其他 GitHub 作者。作者公开稿。3 页。SHA-256 为 `655ba7c070fca1775a2682d11497aa462ae5391fbd2c0649271570ff6356ddc7`。 [发布入口](https://mechmath.github.io/publication/rank-nullstellensatz/)
- 原文位置。Author-hosted manuscript; local PDF pp. 1–3, Theorems 2.1–2.2; no journal/preprint identifier stated.
- 局部构件。Homogeneous-generator reduction of a rank inequality to two-sided ideal membership.
- 依赖。Needs an algebraically closed characteristic-zero field and homogeneous f_i; the forward implication relies on the Salomon–Shalit–Shamovich homogeneous Nullstellensatz. The manuscript's counterexample blocks extension to nonhomogeneous generators.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The short note gives finite rank manipulations, but its key Nullstellensatz equivalence is credited to an external theorem and is not re-established in the supplied source.。定位。Proposition and proof (pp. 2--3)。全卷 3 页。后续条件。Verify the precise cited rank-Nullstellensatz theorem and then isolate a finite matrix instance checker with its hypotheses exposed.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The explicit nonhomogeneous counterexample reduces to the finite identity rank(I-XY)=rank(I-YX), which the exact rational verifier checks for supplied matrices. The source clearly limits the ideal-membership equivalence to homogeneous generators.。定位。Physical pp. 2--3, Theorem 2.2 and Proposition 3.1 with its kernel-map proof.。全卷 3 页。后续条件。The homogeneous rank-to-ideal direction requires the externally cited Salomon--Shalit--Shamovich Nullstellensatz over its stated algebraically closed characteristic-zero field.。
- 已采用构件。物理页 2, 3。Exact verification of rank(I-XY)=rank(I-YX) for supplied rational square matrices and an explicit nonhomogeneous boundary. It does not certify the external homogeneous Nullstellensatz. [方法说明](../../math-l07-noncommutative-matrix-tests/references/rank-nullstellensatz-homogeneous-boundary.md)。

### On majorization inequalities for normalized Jack and Macdonald polynomials

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。20 页。SHA-256 为 `1c1c128f84ce4c0f7f769988c74f25d8da87d486601aef7c66bec9043c4f92c6`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/jackratio/v1/jackratio-v1.pdf)
- 原文位置。Sra author preprint v1; local PDF pp. 1–20, Theorems 1.1–1.2 and Certificate 4.2; no archival identifier stated in the local copy.
- 局部构件。Positive Gelfand–Tsetlin/Dixon–Anderson route for normalized Jack majorization and limited finite-q Macdonald checks.
- 依赖。Jack theorem needs α&gt;0, positive x, equal-size partitions and dominance; Macdonald results are only n=2, selected covers for t≤q, and n=3 with \|λ\|≤8 via exact Bernstein certificates. General finite-q majorization remains open.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The Jack/Macdonald majorization theorem is explicit, but the argument depends on external integral and recursion formulas; a bounded symbolic tool requires those dependencies and normalization conventions to be checked first.。定位。Theorem statement and proof dependencies (pp. 1--6)。全卷 20 页。后续条件。Verify the cited integral/recursion formulas and build a finite partition evaluator with an explicit normalization contract.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The Jack majorization proof imports the positive Gelfand--Tsetlin integral and Dixon--Anderson recursion. The finite-q Macdonald claims have only the stated restricted scopes.。定位。physical pp. 1--6, Theorems 1.1--1.2 and Gelfand--Tsetlin integral setup。全卷 20 页。后续条件。Verify the integral and recursion normalizations before exposing a finite partition evaluator. Preserve alpha>0, positive variables and dominance for Jack, plus each stated finite-q restriction.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The preprint supplies a narrowly stated Jack majorization route and clearly separates its restricted finite-q Macdonald claims。定位。physical pp. 1--6 (Theorems 1.1--1.2 and Jack setup); pp. 7--9 (restricted Macdonald route)。全卷 20 页。后续条件。Fix the normalization, alpha>0, positive variables, equal partition size, and dominance direction; independently validate the imported Gelfand--Tsetlin integral and Dixon--Anderson/Okounkov--Olshanski recursion before a new implementation。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6, 7, 8, 9。Source contract only: normalized Jack majorization under alpha>0, positive variables, equal-size partitions, and the stated dominance order. Keep restricted finite-q Macdonald assertions separate and do not infer an evaluator from the parent Schur helper. [方法说明](../../math-symmetric-polynomial-ratio-certificates/references/sra-jack-majorization.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-symmetric-polynomial-ratio-certificates@bb0c808c22c510d970fcf3083d554af50d7c2973f863d6c56e95cf0992ae8b9b。
- 处置依据。复算 SHA-256 一致。物理页 1--6 的 Theorem 1.1--2.3 指明 Jack 比值在 alpha>0、x>0、等大小分拆与支配序下的路线；页 7--9 的 Macdonald 结果只涵盖 n=2、t<=q 的指定 covers 或 n=3、|lambda|<=8。现有路由仅是来源契约，未有可重放的 Jack/Macdonald 通用求值器，不能升级为 component。

### On the asymptotic Makar-Limanov rank conjecture

- 来源与本机版本。其他 GitHub 作者。作者公开稿。22 页。SHA-256 为 `344713e4b8c4d473adfa429b2a9da2b47b36dfc1e0a560538bd05540c54d0f60`。 [发布入口](https://mechmath.github.io/publication/asymptotic-makar-limanov-rank/)
- 原文位置。arXiv:2610.06800v2 (6 Oct 2026); local PDF pp. 2–21, Theorem 1 and Propositions 10/12/Lemma 13.
- 局部构件。Two-derivation symbol-algebra approximation followed by Taylor/normal-order matrix compression and descent.
- 依赖。Needs k algebraically closed of characteristic 0 and a nonconstant free polynomial; it proves only inf_n r_f(n)/n=0. The construction depends on field extensions, finite-precision residual improvement, and the claimed Lean formalization, not a finite zero or uniform-size bound.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The 22-page author manuscript proves an asymptotic normalized-rank infimum through symbolic differential fields, finite-precision residual improvement, compression, and descent (physical pp. 11--21). It supplies no finite caller interface whose proof dependencies can be isolated here; its stated Lean alignment is not an independent replay.。定位。physical pp. 1--2 (statement/scope), 11--15 (residual improvement), 18--21 (compression, descent, conclusion)。全卷 22 页。后续条件。Independently verify the residual-improvement iteration and the finite compression/descent chain, including its constants, before extracting any component.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The asymptotic normalized-rank theorem relies on symbolic differential fields, residual-improvement induction, finite truncation, matrix compression and descent. The displayed 3-by-3 illustration is insufficient to expose a general finite certified interface.。定位。Physical p. 2 states the theorem and finite illustration; pp. 5–15 develop differential-symbol/residual machinery; pp. 18–21 give compression, descent and conclusion.。全卷 22 页。后续条件。Independently audit the residual-improvement iteration and the compression/descent constants, then isolate a finite input/output certificate for a fixed free polynomial and rank target.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The displayed integer shift matrices give a self-contained exact identity I-[X_n,Y_n]=nE_nn, independently replayed entrywise; this finite witness is useful without accepting the manuscript's general asymptotic theorem。定位。Physical pp. 1--2, displayed X_n,Y_n construction and direct rank-one defect calculation。全卷 22 页。后续条件。None for the fixed commutator identity; the arbitrary-free-polynomial asymptotic theorem still needs its residual-improvement, compression, and descent chain。
- 已采用构件。物理页 1, 2。Exact finite rank-one defect witness for 1-[x_1,x_2], not a general noncommutative-rank theorem. [方法说明](../../math-l07-noncommutative-matrix-tests/references/makar-limanov-commutator-defect.md)。

### On the rank of groups of equivariant permutations: a counterexample to an upper bound

- 来源与本机版本。其他 GitHub 作者。作者公开稿。9 页。SHA-256 为 `656bff9b63341f13484351183dcedad409c8cfec0c6501dc53942fe7d5abe692`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/equivariant-rank/note.pdf)
- 原文位置。14_equivariant-rank.pdf, pp.1-7, Thms.1-3
- 局部构件。C2 and cyclic finite-G-set counterexamples to proposed rank bounds.
- 依赖。Author manuscript; target journal DOI 10.1007/s00233-026-10690-y/arXiv:2607.04053v1; reported Lean not built.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。The 9-page author manuscript gives explicit finite G-set counterexamples to a bound asserted in another work, but is a correction/reference rather than a reusable mathematical operator. Its reported Lean material was not independently kernel-replayed.。定位。physical pp. 1--5 (counterexamples and cyclic-family construction), 6--8 (author-reported formalization status)。全卷 9 页。后续条件。If the external equivariant-permutation rank formula becomes an active target, independently reconstruct the finite actions and compare against the cited published definitions.。

### The q-Foulkes problem I: A fusion inequality for Macdonald plethysms

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。20 页。SHA-256 为 `02b122b396de6202bb7e74d56ca43e1c057f6cf2a921c2d8645e68e95cae158f`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/qfoulkes1/v1/qfoulkes1-v1.pdf)
- 原文位置。qfoulkes1-v1.pdf, pp.1-3, Thm.1.2; §§2-4
- 局部构件。Fusion-defect quotient claimed Schur-positive.
- 依赖。v1 preprint; depends on Haiman and Feigin-Loktev/Khoroshkin-Makedonskyi; distorted comparison is not the original conjecture.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。This 20-page v1 preprint's fusion-defect Schur-positivity claim is representation-theoretic and imports the Macdonald/fusion identifications needed to state the module. No finite coefficient calculator or independently checked proof segment is supplied by this review.。定位。physical pp. 1--4 (statement and definitions), 4--18 (fusion/module argument)。全卷 20 页。后续条件。Verify the cited Macdonald-module and fusion-product identifications, then produce a bounded symmetric-function input/output routine if needed.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The fusion-defect positivity statement is built on Garsia--Haiman and fusion-product identifications. The preprint gives its module construction, but no finite symmetric-function input/output contract was recovered independently.。定位。physical pp. 1--4, Theorem 1.2 and its construction。全卷 20 页。后续条件。Verify the Macdonald-module and fusion-product identifications for the chosen normalization, then supply a bounded character evaluator or an explicit module witness.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The local 20-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. Its fusion-defect conclusion depends on Macdonald-module and fusion-product identifications; the public v1 release provides no bounded character evaluator or independently replayable module witness。定位。physical pp. 1-4, 4-18; public preprints/qfoulkes1/v1/versions.json。全卷 20 页。后续条件。Verify the cited identifications under the paper's normalization and then provide an exact bounded symmetric-function or character interface。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Lemma B.4 gives an exact finite q-integer expansion for C_{r,m}; both sides and coefficientwise nonnegativity were independently replayed. Its representation-theoretic interpretation is deliberately excluded。定位。Physical pp. 17–18, Lemma B.4 and its displayed positive formula for C_{r,m}。全卷 20 页。后续条件。To use C_{r,m} as a fusion-defect coefficient, verify the Macdonald evaluation, Garsia–Haiman, and fusion-product identifications in the stated normalization。
- 已采用构件。物理页 17, 18。Exactly expands and checks the finite q-integer identity used for a standard-character defect coefficient. It does not certify Macdonald, fusion, Schur-positivity, or q-Foulkes claims. [方法说明](../../math-graded-character-order/references/q-integer-defect-source.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-graded-character-order@638d069a389760b9089f78c5f256993f1375ead2766c2b21ca38b3b2fc0f49f4。
- 处置依据。原件哈希与 v1、20 个物理页一致。物理页 17–18 的 Lemma B.4 只给有限 q-整数恒等式；r=2,m=3 精确复算得系数 [0,1,2,2,1] 且非负，不采纳 Macdonald、fusion 或 q-Foulkes 全局结论。

### The q-Foulkes problem II: Schur positivity with high probability

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。32 页。SHA-256 为 `c737854d2233d148aa35c8f8de8bfd9ac32d73bc05744b814db432775aee20af`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/qfoulkes2/v1/qfoulkes2-v1.pdf)
- 原文位置。qfoulkes2-v1.pdf, pp.1-4, Thm.1.2/Props.2.2-2.3
- 局部构件。Plancherel conditional-degree-law reformulation and weighted high-probability sign bound.
- 依赖。v1 preprint; requires regular modules/wreath induction and concentration estimates; no coefficientwise positivity result.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The 32-page v1 preprint reformulates a q-Foulkes positivity question through Plancherel/regular-module and concentration arguments. The high-probability conclusion is not a coefficientwise positivity certificate and its representation-theoretic and probabilistic prerequisites remain external.。定位。physical pp. 1--4 (main statements and scope), 5--29 (probability and representation steps)。全卷 32 页。后续条件。Check the stated wreath/regular-module reductions and concentration bounds before considering a finite sampler or bound checker.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The conditional degree-law identity and exact ordered-matching deficiency are finite statements with a proof from cumulative sums and nested neighborhoods. They yield a reusable checker for caller-supplied multiplicity arrays.。定位。physical pp. 3--6, Propositions 2.2--2.3 and Theorem 3.4。全卷 32 页。后续条件。The high-probability q-Foulkes conclusion still needs the paper's wreath-induction and character-ratio/concentration argument.。
- 已采用构件。物理页 3, 4, 5, 6。Exact order and matching check for caller-supplied finite nonnegative equal-mass multiplicity arrays. [方法说明](../../math-graded-character-order/references/q-foulkes-graded-order.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-graded-character-order@638d069a389760b9089f78c5f256993f1375ead2766c2b21ca38b3b2fc0f49f4。
- 处置依据。原件哈希与 v1、32 个物理页一致。物理页 3–6 的累计系数差和有序匹配缺额可作为给定等总质量数组的有限检查；正例复算总质量 3、缺额 0，不采纳表示论归约或高概率结论。

### The q-Foulkes problem III: On Foulkes' conjecture with a graded inner factor

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。18 页。SHA-256 为 `5d863372629ad01fab62be2322fb4df03c8e7843583ebf675b7df77765fa4eb5`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/qfoulkes3/v1/qfoulkes3-v1.pdf)
- 原文位置。qfoulkes3-v1.pdf, pp.1-4, Thms.1.2-1.3
- 局部构件。Conditional graded lift and claimed b&gt;=(a-1)^2 canonical-map threshold.
- 依赖。v1 preprint; full graded conjecture remains conditional/open; prior threshold cited to OpenAI 2026.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The 18-page v1 preprint explicitly leaves the graded q-Foulkes route conditional/open; the threshold statement depends on prior external work. It is not a certified operator for the general conjecture.。定位。physical pp. 1--4 (conditional statements and threshold), 5--16 (graded construction)。全卷 18 页。后续条件。Obtain and verify the conditional graded-map premise and the cited threshold result before extracting a specialized test.。
- 复核记录。2026-11-26T19:04:42+08:00。citation。citation。
- 本次依据。The canonical-map threshold b >= (a-1)^2 is presented with an internal polarization proof, while its graded Macdonald consequence uses the Garsia--Haiman identification and other parts remain conditional. It is retained as a scoped source theorem rather than a standalone character calculator.。定位。physical pp. 1--7, Theorems 1.2--1.3 and Corollary 2.4。全卷 18 页。后续条件。For a claimed Schur-positivity application, provide the canonical-map regime and independently identify the required graded module and its character.。

### The Macdonald (q,t)-permanent I: Algebra and positivity

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。28 页。SHA-256 为 `1b439b04ac1cfeae5e784bace2bae7c59c52ecd5136179ead702e2a262c13da6`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/macperm1/v1/macperm1-v1.pdf)
- 原文位置。macperm1-v1.pdf, pp.1-14, Thms.1.1-4.9
- 局部构件。Hook-content/immanant route from PSD kernels to coefficient signs.
- 依赖。v1 preprint; uses Macdonald identities, immanant positivity, Haar/Gaussian arguments; no calculations rerun.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。This 28-page v1 preprint's Macdonald permanent positivity route relies on Macdonald identities, immanant positivity, and Haar/Gaussian arguments. No standalone finite certificate has been verified here.。定位。physical pp. 1--3 (main claims), 4--14 (algebra/positivity construction)。全卷 28 页。后续条件。Audit the kernel-to-immanant positivity implication and identify a finite rational specialization with independently checkable premises.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The defining finite cycle-weighted permutation sum and its hook-content decomposition are explicit. A rational enumerator provides a nonduplicative finite specialization interface while leaving the all-size kernel sign theorem outside its scope.。定位。physical pp. 1--6, definition and finite immanant expansion。全卷 28 页。后续条件。For PSD or all-size positivity, establish the paper's rank and parameter hypotheses and the needed immanant sign premise.。
- 已采用构件。物理页 1, 3, 4, 5, 6。Exact finite permutation sums for supplied rational q, t, and matrix entries; no global PSD positivity claim. [方法说明](../../math-cycle-weighted-permanent/references/macperm1-finite-cycle-sum.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-cycle-weighted-permanent@81947422cdbd19feb5e5d9d8b176c0cda3b1827182435d13857a751df79d1735。
- 处置依据。已重算 SHA-256（645,774 bytes）一致；v1 原稿物理页 1 给出 cycle-weighted finite permutation sum 及 w_k=(1-t^k)/(1-q^k)，页 4 给出 polarization。仅采用调用者给定有理参数的有限和；未采用 PSD/kernel 区域。有限精确回放 rank-one 输入输出 permanent=42、H_2=7/4。

### The integer group determinants of the Heisenberg group of order 125

- 来源与本机版本。其他 GitHub 作者。作者公开稿。13 页。SHA-256 为 `69dabd5c8da57f112c9f5e712f00a3cc2765a18f0a1b628c3964310f663b8396`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/heisenberg-125-determinants/note.pdf)
- 原文位置。pp. 1–7, Theorem 1; Proposition 1; Propositions 3–5
- 局部构件。Cyclotomic ray-factorization and a 5-adic layer test for H_5 group determinants: a lower valuation bound together with a visible-prime obstruction/construction split.
- 依赖。Author public draft. Imports Mossinghoff–Pinner factorization/congruences and Panraksa seed elements; claimed Lean formalization was not locally replayed, and the visible-prime criterion is specific to Z\[ζ_5\].
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The 13-page author draft's 5-adic group-determinant classification imports the Mossinghoff--Pinner cyclotomic factorization/congruences and Panraksa seed elements. The claimed formalization was not independently replayed and the visible-prime condition is specific to Z[zeta_5].。定位。physical pp. 1--7 (Theorem 1, factorization and valuation/construction steps)。全卷 13 页。后续条件。Verify the imported cyclotomic factorization and the seed constructions before separating a finite 5-adic valuation checker.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The 5-adic classification imports the cyclotomic factorization and congruence results of Mossinghoff--Pinner and seed constructions of Panraksa. The supplied PDF does not make those dependencies independently replayable.。定位。Physical pp. 1--7, Theorem 1 and Propositions 1 and 3--5.。全卷 13 页。后续条件。Verify the imported factorization and seed elements, then isolate a finite Z[zeta_5] valuation and visibility checker.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The local 13-page author manuscript was hash-checked. Its displayed H5 witness was independently rebuilt as the literal 125 by 125 integer matrix f(g h^-1), and fraction-free elimination returned 11*5^28 exactly. This adopts only that finite identity, not the spectrum theorem。定位。physical pp. 2-3, 6-7; public source revision 6334a95f2e0c2396f492f3476c1d4ce80e4106ab。全卷 13 页。后续条件。The claimed full spectrum, least-value statement, and Lean formalization still need the cyclotomic/5-adic proof chain and a runnable matching Lean toolchain。
- 已采用构件。物理页 2, 3, 6, 7。Builds the literal order-125 group-determinant matrix and exactly verifies the one displayed witness value. It does not establish the H5 spectrum classification or minimality. [方法说明](../../math-heisenberg-group-determinant-certificates/references/h5-witness.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-heisenberg-group-determinant-certificates@3550dea3e89c1ff7b50d58c5d4275c6025c422a5e00add8a1aeb3f2d1fd7bcc4。
- 处置依据。原件哈希与 13 个物理页一致。物理页 2–3、6–7 的显式 H5 见证用 125×125 整数矩阵复算，det=409781932830810546875=11·5^28；不采纳 5-adic 分类、最小值或 Lean 形式化。

## 矩阵不等式、算子与分析

### A Dimension-Independent Commutator Bound

- 来源与本机版本。其他 GitHub 作者。作者公开稿。29 页。SHA-256 为 `5e142fbf0cc1f7dfb6643c8f4d6360669c5aa8d93c9187f280f8062c28cf5eed`。 [发布入口](https://mechmath.github.io/publication/com-bound/)
- 原文位置。local PDF pp. 2, 16–17 (Theorem 1.1 and induction closure); pp. 10–15 (compression construction)
- 局部构件。Finite-dimensional trace-zero commutator assembly: split by a rotated-Hermitian trace-norm test, then either build an identity block or recursively assemble equal-rank small-norm trace-zero compressions.
- 依赖。The actual induction invokes Marcus–Spielman–Srivastava vector selection in Lemma 3.8/Proposition 3.9, plus the paper's block Sylvester and assembly estimates; the Lean declarations on pp. 23–27 are not a substitute for independently checking those analytic inputs.
- 审阅状态。held — unrefereed author manuscript; retain the route as a candidate research lead only, not as a certified uniform-bound module.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The 29-page author manuscript's dimension-independent commutator assembly invokes Marcus--Spielman--Srivastava selection, block-Sylvester estimates, and a recursive compression construction. Those analytic inputs and the claimed formal declarations have not been independently verified.。定位。physical p. 2 (Theorem 1.1), pp. 10--17 (compression and induction closure), pp. 23--27 (formal declarations)。全卷 29 页。后续条件。Verify Lemma 3.8/Proposition 3.9 and the induction-closing estimates before extracting a finite-dimensional construction module.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The claimed dimension-independent single-commutator bound closes a recursive construction with Marcus–Spielman–Srivastava vector selection and block estimates. Neither that external input nor the induction constants have been independently certified here.。定位。Physical pp. 2–3 state the result; pp. 10–17 construct the compression/induction branch; pp. 23–27 describe the claimed formal material.。全卷 29 页。后续条件。Verify Lemma 3.8, Proposition 3.9, the MSS input and the induction-closing norm estimates before exposing a uniform commutator constructor.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The claimed uniform single-commutator bound is an author preprint whose induction closes only after Marcus--Spielman--Srivastava vector selection, compression estimates, and block assembly constants not independently verified here。定位。Physical pp. 1--2 (Theorem 1.1 and norm model), pp. 10--17 (compression and induction closure), and pp. 23--27 (claimed formal material)。全卷 29 页。后续条件。Verify the MSS input, Lemma 3.8/Proposition 3.9, and all induction-closing norm estimates。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。The recursive integer skew-Hadamard family on physical p. 18 has independently replayable exact identities, yielding finite zero-diagonal Hermitian unitaries. No global commutator bound is adopted。定位。Physical p. 18, equation (4.3), Lemma 4.1, and equation (4.5)。全卷 29 页。后续条件。The paper’s uniform commutator conclusion still needs its MSS vector-selection input, compression estimates, and induction-closing constants independently audited。
- 已采用构件。物理页 18。Generates and exactly checks the recursive finite skew-Hadamard matrices and the resulting zero-diagonal Hermitian unitary identity only; no paving optimum or commutator-bound claim. [方法说明](../../math-operator-algebra-certificates/references/skew-hadamard-source.md)。

### A Proof of Petz's Conjecture on the Scalar Curvature of the Kubo–Mori Metric

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。17 页。SHA-256 为 `182c41808adecbbb57c1d1b7a2d25b4ceaa495375df0ec9673bb553caf442da9`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/kubo-metric/v1/kubo-metric-v1.pdf)
- 原文位置。local PDF pp. 2, 7–12 (Theorem 1.1, Stieltjes representation and completion); pp. 13–17 (boundary-sign inequalities)
- 局部构件。Strict concavity of Dittmann's three-variable function by proving that the reciprocal homogeneous quantity restricts to a Stieltjes function along every positive ray, then applying Cauchy–Schwarz and homogeneity.
- 依赖。The passage from strict concavity to the scalar-curvature statement explicitly imports Dittmann's Theorem 3. The Stieltjes step depends on the manuscript's slit-plane continuation/keyhole reconstruction and a real-variable boundary-sign calculation, all on the stated positive cone.
- 审阅状态。candidate — preprint-audited concavity/Stieltjes method only; Petz's global conclusion remains conditional on the cited Dittmann reduction and independent checking of the long sign computation.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The 17-page v1 preprint contains a concrete Stieltjes-to-strict-concavity template on a positive cone, but its key boundary-sign calculation and slit-plane/keyhole reconstruction have not been independently checked; the scalar-curvature conclusion also imports Dittmann's reduction.。定位。physical pp. 2--7 (concavity reduction), 8--12 (analytic continuation/reconstruction), 13--17 (boundary-sign inequalities)。全卷 17 页。后续条件。Audit the boundary-sign chain on physical pp. 9--17 and Dittmann's exact reduction before adopting a positive-cone concavity component.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The strict-concavity route uses slit-plane continuation, keyhole reconstruction and a long boundary-sign calculation, while the curvature conclusion imports Dittmann's reduction.。定位。physical pp. 2, 7--12 and 13--17, Theorem 1.1, Stieltjes reconstruction and boundary signs。全卷 17 页。后续条件。Audit the boundary-sign chain and reconstruction on the positive cone and verify the exact Dittmann reduction before using the scalar-curvature conclusion.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The v1 source gives a conditional positive-cone Stieltjes-to-concavity interface for Dittmann's function and identifies the nonlocal analytic steps and the external curvature reduction。定位。physical pp. 1--3 (theorems and reduction), pp. 5--12 (normal form and Stieltjes route), pp. 13--17 (boundary signs)。全卷 17 页。后续条件。Verify the slit-plane/keyhole reconstruction and boundary-sign chain for any proof use; verify Dittmann's Theorem 3 separately before claiming Petz's scalar-curvature corollary。
- 已采用构件。物理页 1, 2, 3, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17。Conditional positive-cone interface for the preprint's Stieltjes-to-concavity route. The scalar-curvature corollary remains conditional on the separately cited Dittmann reduction and complete sign/continuation verification. [方法说明](../../math-operator-algebra-certificates/references/sra-kubo-mori-concavity.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-operator-algebra-certificates@9d5977a32c376cc87301baa18f96e7f0932bc35912ed56b92a84d794fe1a7906。
- 处置依据。已重算 SHA-256 一致。v1 作者预印本物理 pp.1–2 陈述 Dittmann 函数严格凹性及经 Dittmann Theorem 3 推出的 Petz 推论；pp.7–12 是 Stieltjes/钥匙孔重建，pp.13–17 为边界符号计算。未发现对应的有限可执行证书；仅记录正锥上的预印本方法陈述，未认证解析延拓、符号链或外部 Dittmann 归约。

### A Spectral Blakley–Roy Inequality for Nonnegative Matrices

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。10 页。SHA-256 为 `2421188766a358079a059dc7aa1a57fe5b4e539a32c4d7f2d3e8d04451be823a`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/pourya-rho/v1/pourya-rho-v1.pdf)
- 原文位置。local PDF pp. 1–5 (Theorems 1.1–1.2, entropy proof and spectral-radius passage); pp. 6–7 (equality/scope)
- 局部构件。Odd-power path inequality for nonnegative symmetric matrices: compare the Gibbs law of a short weighted path with a backtracking long-path trial law, whose KL remainders give the estimate.
- 依赖。The proof explicitly uses the Gibbs variational principle/KL nonnegativity, endpoint entropy identities and Gelfand's formula; even exponents use a separate standard lemma. Entrywise nonnegativity and symmetry are essential, as the manuscript's counterexamples note.
- 审阅状态。candidate — preprint-audited entropy-on-paths inequality template, restricted to its stated matrix positivity/symmetry and parity conditions.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The finite odd-path inequality has a precise bounded interface and a source-read proof chain: Gibbs variational identity, reversible Markov gluing, entropy identity, KL remainder, and epsilon limit. It is distinct from the installed PSD trace-energy skill and supports exact rational instance replay.。定位。physical pp. 2--4 (Theorem 1.2 and KL proof), pp. 4--5 (odd-product and parity limits)。全卷 10 页。后续条件。Treat the source as a v1 preprint; independently review it before relying on its general proof beyond the exact finite instances recorded here.。
- 已采用构件。物理页 2, 3, 4, 5。Finite exact certification of the odd path inequality for entrywise-nonnegative symmetric rational matrices and nonnegative rational endpoints; excludes general proof certification and spectral-radius limits. [方法说明](../../math-nonnegative-matrix-path-certificates/references/sra-spectral-blakley-roy-v1-wave7.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-nonnegative-matrix-path-certificates@641b2d4667f3490c7f46378a6429e1cff7a09c740ccbe94d5de4fa6ce02b0cd6。
- 处置依据。已重算 SHA-256 一致。v1 预印本物理 pp.2–5 的 Theorem 1.2/式(1.3) 是非负对称矩阵的奇幂路径不等式，pp.3–4 给 Gibbs/KL 推导及极限范围。精确分数重放：正例 205379≤323250，零边界 0=0，并复现 p.5 三因子偶幂 Frobenius 平方 1 对 0 的失效。仅为有限输入证书，不认证熵证明或谱半径极限。

### A Uniform Commutator Bound in Finite Von Neumann Algebras

- 来源与本机版本。其他 GitHub 作者。作者公开稿。23 页。SHA-256 为 `d7531760c01c791767e436c45998ef69733fe883203b2e88431bf06d9ca71b01`。 [发布入口](https://mechmath.github.io/publication/uni-com-bound/)
- 原文位置。local PDF pp. 1, 10, 17–21 (main assertion, factor construction, assembly tree, central decomposition)
- 局部构件。Proposed extension of a finite-dimensional uniform commutator bound to finite von Neumann algebras by high/low L2 splitting, recursively assembled corners, and measurable selection in central decompositions.
- 依赖。The matrix base case is explicitly imported from reference \[8\], the II_1 construction uses projection comparison/diffuse factor facts, and the general step uses Jankov–von Neumann uniformization plus separable reduction. Its key finite-dimensional source is itself only an author manuscript in this corpus.
- 审阅状态。held — preprint argument with layered unpublished/external dependencies; do not promote the uniform finite-von-Neumann claim to a tool theorem.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The asserted uniform single-commutator bound for finite von Neumann algebras depends on the imported dimension-independent matrix theorem, simultaneous compression, II_1 factor construction, measurable selection, and separable reduction; none is independently certified here.。定位。Theorems 1.1--1.2 and construction plan (physical pp. 1--3); Proposition 3.2 (physical p. 5)。全卷 23 页。后续条件。Verify the cited matrix base case and every factor/decomposition step before treating the absolute constant as a callable theorem.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The finite von Neumann algebra theorem imports the claimed finite-dimensional uniform commutator result and adds factor compression, projection comparison, measurable selection and central decomposition. The layered unpublished and external dependencies are not independently certified.。定位。Physical pp. 1–3 state the theorem and dependency plan; p. 5 gives the initial factor proposition; pp. 10 and 17–21 carry the assembly and central-decomposition arguments.。全卷 23 页。后续条件。Verify the matrix base case and every factor/decomposition/selection step, including measurability and the absolute-constant accounting.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The finite-von-Neumann-algebra uniform commutator theorem depends on the unverified matrix theorem plus simultaneous compression, paving, norm convergence, and measurable-selection arguments; no finite source component was both distinct and independently useful here。定位。Physical pp. 1--2 (main finite-factor and general-algebra claims), pp. 3--17 (compression/paving/assembly), and pp. 18--22 (central-decomposition passage)。全卷 23 页。后续条件。Verify the imported matrix bound and the finite-factor compression/paving estimates before adopting a uniform von-Neumann commutator constructor。
- 复核记录。2026-11-26T20:08:24+08:00。held。dependency。
- 本次依据。The finite-von-Neumann uniform bound imports the unverified matrix bound and additionally depends on II_1 compression/paving, convergence, measurable selection, and central-decomposition steps. No distinct finite component was recovered beyond already adopted matrix recursion。定位。Physical pp. 1–2 (dependency plan), 3–17 (factor construction), and 18–21 (central decomposition)。全卷 23 页。后续条件。Verify the cited matrix theorem and the finite-factor compression/paving construction, then audit norm convergence and measurable-selection passage to arbitrary finite von Neumann algebras。
- 复核记录。2026-11-26T20:37:23+08:00。held。dependency。
- 本次依据。The claimed uniform finite-von-Neumann commutator bound still imports an unbuilt matrix theorem and depends on factor compression/paving, convergence, measurable selection, and central decomposition. No new nonredundant bounded slice was recovered。定位。Physical pp. 1–3 (claims and dependency plan), 3–17 (factor argument), and 18–22 (central passage)。全卷 23 页。后续条件。Independently replay the matrix base case and finite-factor construction, then audit infinite assembly and measurable-selection/decomposition steps with an exact constant ledger。
- 复核记录。2026-11-26T21:06:57+08:00。held。dependency。
- 本次依据。The finite-von-Neumann bound remains a v1 preprint whose indispensable matrix base case, II_1 compression/paving, and measurable-selection passage were not locally built or independently audited. A public comparator report found during this review concerns a different Kadison uniform-derivation statement, not this matrix-base theorem。定位。Physical pp. 1–2 and 17–22; external-evidence distinction recorded in evidence.md。全卷 23 页。后续条件。Obtain and build the exact cited matrix-commutator formalization or independently check its statement correspondence; then audit the II_1 compression/paving estimates and the central-decomposition selection argument。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。Independently verified the noncommutative block multiplication and conjugation in the finite part of Proposition 3.2 and checked a rational nonzero scalar witness including norm 2. The assembly requires an exact solution of the displayed Riccati equation。定位。Physical pp. 4–5, Proposition 3.2 and equation (3.4)。全卷 23 页。后续条件。Verify the fixed-point existence and quantitative bounds for Q and then the II1/von Neumann compression/paving/limit chain before drawing a global commutator conclusion。
- 已采用构件。物理页 4, 5。Given exact coefficient-algebra certificates, conjugation constructs this identity-corner commutator. Analytic existence and all global algebra transfers remain separate. [方法说明](../../math-operator-algebra-certificates/references/identity-corner-commutator.md)。

### An Explicit Polynomial Counterexample to Connes' Embedding Conjecture

- 来源与本机版本。其他 GitHub 作者。作者公开稿。46 页。SHA-256 为 `558861199f720a2f810ae9711ec6c75bd38b201a2f8d4c984b89b5a57695426a`。 [发布入口](https://mechmath.github.io/publication/poly-connes/)
- 原文位置。local PDF pp. 1–2 (Theorem 1.1); pp. 17–21, 36 (quantitative reconstruction and claimed conclusion); pp. 39–44 (encoding)
- 局部构件。Explicit noncommutative polynomial separation claim: positive normalized trace on every selfadjoint contraction matrix tuple but a negative group-von-Neumann evaluation, via stability/reconstruction estimates and word encoding.
- 依赖。The proof page chain invokes Alekseev–Liu–Thom reconstruction, operator-algebra functional-calculus and spectral-gap inputs, plus a detailed finite group/word construction. The cited facts and long numerical-constant chain were read but not independently certified in this audit.
- 审阅状态。held — extraordinary unrefereed claim with deep external dependencies; no Connes-embedding counterexample or reusable separation theorem is accepted pending full independent verification.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The explicit polynomial separation claim is extraordinary and its matrix lower bound relies on the external Alekseev--Liu--Thom reconstruction/rigidity input plus a long finite-constant chain; the local manuscript is not an independently verified certificate.。定位。Theorem 1.1 and construction setup (physical pp. 1--5)。全卷 46 页。后续条件。Independently audit the cited group-ultraproduct obstruction and the quantitative reconstruction estimates before using the displayed polynomial as a separation witness.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The asserted Connes-embedding separation relies on the preprint Alekseev–Liu–Thom reconstruction, functional-calculus and spectral-gap estimates, and a long quantitative encoding chain. The displayed polynomial is not accepted as a separation witness without those proof dependencies.。定位。Physical pp. 1–5 state the claimed separation and setup; pp. 17–21 use reconstruction; p. 36 concludes the polynomial claim; pp. 39–45 give encoding and rounded trace bounds.。全卷 46 页。后续条件。Independently verify the group/von-Neumann evaluation, the reconstruction theorem and all quantitative rounding and trace estimates before using the polynomial as a certificate.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The asserted explicit Connes-embedding separation rests on a long quantitative chain including Alekseev--Liu--Thom reconstruction, functional-calculus and spectral-gap inputs; the author manuscript is not an independently certified separation witness。定位。Physical pp. 1--5 (separation setup), pp. 17--21 (reconstruction), p. 36 (claimed conclusion), and pp. 39--45 (encoding)。全卷 46 页。后续条件。Independently verify the group/von-Neumann evaluation, reconstruction theorem, and every rounding and trace estimate before using the displayed polynomial。
- 复核记录。2026-11-26T20:08:24+08:00。held。dependency。
- 本次依据。The claimed separating polynomial’s matrix lower bound and group-von-Neumann negative value rest on a long quantitative chain, including external reconstruction, spectral-gap, and group-obstruction results. The explicit expression is not accepted as a separation certificate。定位。Physical pp. 1–5 (statement and group setup), 17–21 (reconstruction), 36 (claimed conclusion), and 39–45 (encodings)。全卷 46 页。后续条件。Independently verify the group evaluation, the Alekseev–Liu–Thom reconstruction input, and all relation-recovery, rounding, and trace-constant estimates before using any displayed polynomial witness。
- 复核记录。2026-11-26T20:37:23+08:00。held。dependency。
- 本次依据。The displayed Connes-separation polynomial remains inseparable from an unverified group obstruction, reconstruction theorem, functional calculus, and long quantitative rounding chain. No bounded certificate of the claimed trace separation was obtained。定位。Physical pp. 1–5 (claim and group model), 17–21 (reconstruction), 36 (conclusion), and 39–45 (encoding)。全卷 46 页。后续条件。Verify the group/von-Neumann evaluation, Alekseev–Liu–Thom reconstruction, and every relation-recovery and trace-bound constant before exposing a separation witness。
- 复核记录。2026-11-26T21:06:57+08:00。adopted-local。component。
- 本次依据。Physical p. 5 contains a reusable conditional reduced-word witness in an amalgamated free product. It is separated from the unverified strict-membership and quantitative positivity parts of the local v2 manuscript。定位。Physical p. 5, Section 2.1; version comparison recorded in evidence.md。全卷 46 页。后续条件。For the local v2 polynomial claim, verify the source-specific group membership/equalities, the reconstruction theorem, and every relation-recovery and rounding estimate. Do not substitute the materially different current arXiv version without a fresh version audit。
- 已采用构件。物理页 5。Conditional normal-form witness only: after caller-verified H<=G and k notin H, it certifies this alternating word is nonidentity in G *_H (H x C2). It does not verify the source group membership, non-hyperlinearity, or polynomial positivity. [方法说明](../../math-free-group-presentation-traces/references/amalgam-word-source.md)。

### Beyond Small Balls: A Determinant Inequality for Functions of Matrix Gaussian Series

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。30 页。SHA-256 为 `eaab9688ec2cf012277a08e90523d4e630e03007356ecbb76c6140afe7e7229f`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/gsd/v1/gsd-v1.pdf)
- 原文位置。local PDF pp. 1–3: Theorems 2.1–2.2; pp. 4–10 moment, localization, and main proof
- 局部构件。Penalty-form determinant comparison for a symmetric matrix Gaussian series, reducing even log-concave functions to scalar hinge inequalities plus localization.
- 依赖。Critical matrix-weighted Poincaré input is attributed to Cordero-Erausquin and an Akbas–Sra 2026b lemma; numerical/interval checks in appendices are required for κ=13/5.
- 审阅状态。held—proof chain has substantial external analytic and computer-checked ingredients; do not promote κ=13/5 as independently audited from this PDF.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The claimed determinant comparison at dilation 13/5 rests on a matrix-weighted Poincare input and an Akbas--Sra lemma, with appendix numerical/interval components not independently rerun.。定位。Main determinant inequality and assumptions (physical pp. 1--3); proof roadmap (physical pp. 3--10)。全卷 30 页。后续条件。Audit the weighted Poincare inequality, the localization reduction, and the stated interval computations before adopting the 13/5 constant.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The determinant comparison at dilation 13/5 depends on a matrix-weighted Poincare input, an Akbas--Sra localization lemma, and appendix interval computations that were not supplied as an independently replayable chain.。定位。Physical pp. 1--10, Theorems 2.1--2.2 and the moment, localization, and hinge-reduction steps.。全卷 30 页。后续条件。Audit the weighted Poincare inequality, the hinge-localization reduction, and each stated interval calculation before adopting the 13/5 conclusion.。
- 复核记录。2026-11-26T19:33:26+08:00。held。dependency。
- 本次依据。The local 30-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. The claimed 13/5 result still uses a matrix-weighted Poincare input, a localization lemma, and interval work; the checked public release contains no replay bundle for those dependencies。定位。physical pp. 1-10; public preprints/gsd/v1/versions.json。全卷 30 页。后续条件。Audit the named analytic inputs and obtain every appendix interval calculation before admitting the 13/5 conclusion。
- 复核记录。2026-11-26T20:08:24+08:00。held。dependency。
- 本次依据。The local 30-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. The 13/5 determinant inequality still depends on the stated matrix-weighted Poincare criterion, localization lemma, and appendix interval checks; the checked v1 directory contains only the PDF and provenance sidecar, not a replay bundle。定位。physical pp. 2-10 and Appendix C; public preprints/gsd/v1/。全卷 30 页。后续条件。Audit the matrix-weighted Poincare and localization inputs and obtain the appendix interval certificate before admitting the 13/5 conclusion。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。The tensor-product anticommuting involution family and its finite series-square identity on physical pp. 4–5 were independently verified over exact integers. The determinant inequality is not adopted。定位。Physical pp. 4–5, Section 3.1 anticommuting coefficient construction。全卷 30 页。后续条件。The universal 13/5 conclusion still requires the matrix-weighted Poincare criterion, localization, and stated scalar interval calculations。
- 已采用构件。物理页 4, 5。Exact finite Clifford relations and the derived series-square identity only. It supplies stress instances, not an expectation, small-ball, or determinant-inequality certificate. [方法说明](../../probability-random-matrix-tensor/references/clifford-series-source.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。probability-random-matrix-tensor@0b6c3230b2ac1df5c9bf996e3a5be7ca50545f42b9d74bafdac6249699b55217。
- 处置依据。Sra v1 作者预印本《Beyond Small Balls: A Determinant Inequality for Functions of Matrix Gaussian Series》物理页4--5的反对易 involution 构造；3生成元整数回放给出8维、两两反对易且特化级数平方=14I。κ=13/5 行列式不等式仍依赖矩阵加权 Poincaré、局部化及附录区间计算，未被该有限检查认证。

### Lower bounds for the quantum permanent

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。30 页。SHA-256 为 `40b6a12ec9ad207cd9ca753a46c81a768ed87ca72cd7ccb5ffc7047eb65e308a`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/qperm-lower/v1/qperm-lower-v1.pdf)
- 原文位置。Sra author preprint v1, released 24 Oct 2026; Hexagon:2610.00719v1; local PDF pp. 1–30.
- 局部构件。Orbital-polynomial reduction of quantum-permanent bounds to partition-distribution linear constraints.
- 依赖。Applies to positive bistochastic maps H:M_n(C)→M_n(C); lower bounds use mixed-discriminant normalization, orbital identities, and the manuscript's positivity constraints. The asymptotic statement depends on its first-negative dimension d* and is not a sign theorem for arbitrary positive maps.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The quantum-permanent lower bounds use positive-bistochastic orbital distributions plus recursively imported low-dimensional exact certificates; their numerical seeds and external positivity results were not independently certified.。定位。Theorem 1.2 (physical p. 2); Propositions 2.1 and Lemmas 2.2--2.3 (physical pp. 3--4)。全卷 30 页。后续条件。Reproduce the exact small-dimensional certificates and verify every inherited compression constraint before using either global lower bound.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Proposition 2.1 isolates a finite rational score calculation from a supplied partition profile and square-free floor. The resulting lower bound is independently reproduced by exact fraction arithmetic.。定位。physical pp. 2--4, orbital profile and Proposition 2.1。全卷 30 页。后续条件。Establish that a profile is produced by a positive bistochastic map and independently supply the square-free floor before transferring the numerical lower bound to a map.。
- 已采用构件。物理页 3, 4。Exact partition-profile score arithmetic conditional on a supplied nonnegative profile and square-free floor. [方法说明](../../math-quantum-permanent-score/references/quantum-permanent-score.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-quantum-permanent-score@2886c71e29939796f35fae5757a248cc19736acc10c4cf303dd0d912e77cb1e2。
- 处置依据。复算 SHA-256 一致。物理页 3--4 的 Proposition 2.1 将 Phi_n 写成 partition 权重的 score，并给出 w_(1^n)>=n!/n^n；n=3 随附 profile 精确重放 score=-1/27、floor=2/9、下界=-1/27。正双随机映射的可实现性及全局主定理未由此有限算例认证。

### On Lin's Arithmetic–Geometric Means Conjecture for Singular Values

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。5 页。SHA-256 为 `4793f062c241e6e2d0125ef52607c744609e02d39203524f98707fd79b0e3c68`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/linconj/v1/linconj-v1.pdf)
- 原文位置。Sra author preprint v1; local PDF pp. 1–5, Theorem 1.1 and proof; no archival identifier stated in the local copy.
- 局部构件。Inertia-count route to a weighted singular-value arithmetic–geometric mean inequality.
- 依赖。Requires A,B positive semidefinite and 0≤t≤1; compares σ_j(A^{2(1−t)}B^{2t})^{1/2} with λ_j((1−t)A+tB). The proof uses the manuscript's inertia identity and scalar inequality, not an arbitrary matrix-product template.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。A nonduplicate, self-contained finite-rank inertia identity is proved by two Schur complements and has a useful operator-algebra certificate interface. The broader claimed Lin-conjecture resolution is not adopted.。定位。Lemma 2.1 and proof (physical p. 3)。全卷 5 页。后续条件。For the adopted identity verify Hermitian invertibility of H, isometric J, and W positive definite; singular limiting arguments are caller-provided.。
- 已采用构件。物理页 1, 3。Adopts only the explicitly proved Hermitian finite-dimensional inertia identity under invertible H, isometric J, and W positive definite; it does not adopt the source's unreviewed Lin-conjecture theorem. [方法说明](../../math-operator-algebra-certificates/references/recent07-inertia-count.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-operator-algebra-certificates@9d5977a32c376cc87301baa18f96e7f0932bc35912ed56b92a84d794fe1a7906。
- 处置依据。重算本机 linconj-v1.pdf 哈希一致；物理页3的 Lemma 2.1 给出有限维 Schur 补惯性恒等式。以 Fraction 重放三份有效夹具，左右计数依次为3=3、2=2、1=1，并按预期拒绝非等距 J 夹具。

### Positive definite functions of noncommuting contractions, Hua-Bellman matrices, and a new distance metric

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。12 页。SHA-256 为 `6d80f678b88c39a0f1f764aca1439ab53cabb1aeddae8f8fcc224ea941c58a62`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/hua/v1/hua-v1.pdf)
- 原文位置。hua-v1.pdf, pp.1-9, Thms.2.1,2.4-2.5,3.1
- 局部构件。Hua-Bellman counterexample and integer-exponent PD via alpha-permanents.
- 依赖。v1 preprint; depends on Hua/Faraut-Koranyi/Gindikin and Vere-Jones/Foata-Zeilberger; no numerical certificate rerun.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The Hua--Bellman positive-definiteness and metric claims rely on alpha-permanent representation theory, Gindikin/Wallach characterizations, and an asserted 60-digit counterexample; those external and numerical pieces are not independently certified.。定位。Counterexample and Theorem 2.1 (physical pp. 2--5)。全卷 12 页。后续条件。For a particular use, independently certify the exponent class and the relevant alpha-permanent or cone theorem; rerun a directed certificate for the counterexample if needed.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The claimed positive-definiteness ranges rely on alpha-permanent representation theory, the Gindikin/Wallach characterization, and a 60-digit counterexample whose interval certificate is absent.。定位。Physical pp. 2--6, the Bellman counterexample, Theorem 2.1, and the alpha-permanent expansion.。全卷 12 页。后续条件。For a particular use, certify the exponent class and the relevant alpha-permanent or cone theorem. For the counterexample, supply a directed interval certificate for a negative quadratic form.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The local 12-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e, whose metadata identifies the linked arXiv version. The positive-definiteness ranges import alpha-permanent and Gindikin/Wallach results, and the explicit counterexample has no directed interval certificate in the checked release。定位。physical pp. 2-6; public preprints/hua/v1/versions.json。全卷 12 页。后续条件。For any application, certify the relevant exponent theorem; for the counterexample, supply exact matrices and a directed certificate for a negative quadratic form。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。The local 12-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. The six explicit matrices on physical p. 3 make a numerical counterexample input, but the claimed negative eigenvalue is not supplied with a directed interval certificate; the positive-definiteness ranges also import alpha-permanent and Gindikin/Wallach theorems。定位。physical pp. 2-6; public preprints/hua/v1/。全卷 12 页。后续条件。Supply exact matrix normalization and a directed eigenvalue enclosure for the counterexample; separately audit the exponent-characterization inputs for any range claim。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。The six explicit real 2x2 matrices were normalized and evaluated in Arb ball arithmetic; the Hua–Bellman Gram matrix has a strictly negative least-eigenvalue enclosure. This rigorously certifies the displayed counterexample only。定位。Physical p. 3, six matrices, normalization, and Hua–Bellman counterexample。全卷 12 页。后续条件。Any exponent-range conclusion still requires separate alpha-permanent and Gindikin/Wallach theorem audits; no such range is adopted here。
- 已采用构件。物理页 3。Directed interval certificate that this specified six-point real nonsymmetric contraction kernel is indefinite. It does not certify any general exponent range. [方法说明](../../math-operator-algebra-certificates/references/hua-counterexample-source.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-operator-algebra-certificates@9d5977a32c376cc87301baa18f96e7f0932bc35912ed56b92a84d794fe1a7906。
- 处置依据。重算 hua-v1.pdf 哈希一致；物理页3实际列出六个2×2整数矩阵、缩放及最小特征值约−1.2066e−3。以数据盘缓存的 python-flint 0.9.0 在256位 Arb 定向重放，最小实特征值区间为−0.0012065843326792777172169966599522167872651715413326164278589656620089173±3.92e−74，严格小于零；仅为该六矩阵反例证书。

### The p-Bures-Wasserstein distance via 3x3 block matrices (with application to p-Bures-Wasserstein barycenters)

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。20 页。SHA-256 为 `722e22ee112e7d81446d182559af8db16460378623776dca668a61a9ff73ceb9`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/pbures/v1/pbures-v1.pdf)
- 原文位置。pbures-v1.pdf, pp.1-3, Thms.1.1-1.3; §§2-5
- 局部构件。Schatten partition inequality for claimed metricity and 3x3 block-norm PSD.
- 依赖。v1 preprint; uses interpolation and finite-dimensional PSD/support hypotheses; Appendix E is numerical.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The asserted p-Bures--Wasserstein metric and barycenter claims use a Schatten partition inequality, support/convexity arguments, and numerical appendix comparisons; the full preprint proof chain and external inputs remain unverified.。定位。Theorems 1.1--1.3 and setup (physical pp. 1--3); appendices identify additional numerical claims (physical pp. 14--20)。全卷 20 页。后续条件。Independently certify the stated partition inequality for the requested p, support assumptions, and barycenter fixed-point derivation before using the claimed metricity or convergence statements.。
- 复核记录。2026-11-26T19:04:42+08:00。citation。citation。
- 本次依据。The stated metric proof reduces to a Schatten partition inequality whose intermediate-p case invokes complex interpolation of Schatten and vector-valued spaces. The current corpus has no certified implementation of that analytic input.。定位。physical pp. 1--6, Theorems 1.1--1.3 and proof of Theorem 1.2。全卷 20 页。后续条件。For a metric or barycenter use, verify the requested p-range and reproduce the interpolation and support-limit argument with the relevant finite-dimensional hypotheses.。

### The generalized Lax conjecture holds for mixed determinants

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。31 页。SHA-256 为 `73ac282d825cbfe4abfda851839bb0a1b84be6fef333498ae460a320a9291d3f`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/eta/v1/eta-v1.pdf)
- 原文位置。pp. 1–10, Theorem 1.1; Lemmas 2.3–2.5; Propositions 3.1–3.2, 4.2
- 局部构件。Inductive spectrahedral-cone construction for mixed determinants: a rank-one affine identity and an exit threshold expressed by a compressed-inverse maximal eigenvalue, followed by tensor-sum/Schur-complement construction of the next unital CP pencil and boundary-kernel compression.
- 依赖。2 Nov 2026 v1 author GitHub preprint. Requires Borcea–Brändén mixed-determinant hyperbolicity/interlacing for Hermitian tuples relative to e_{d,m}; the induction and external stability theory were not independently certified.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The paper gives a concrete inductive spectrahedral-cone construction: rank-one affine identities and a Schur-complement exit threshold. However its general mixed-determinant theorem depends on Borcea--Branden real-rootedness/interlacing and a full induction not independently certified.。定位。Theorem 1.1 overview (physical pp. 1--3); Lemmas 2.1--2.5 (physical pp. 4--6); induction discussion (physical pp. 6--10)。全卷 31 页。后续条件。To use it, verify the exact mixed-determinant definition, the external stability/interlacing theorem, the base pencil, and each unital completely-positive/decomposable-map induction invariant.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。This 31-page author preprint states a constructive completely-positive pencil for mixed-determinant cones, but the induction uses Borcea--Branden stability/hyperbolicity results, boundary kernels and a substantial source-specific construction that is not encoded in an installed reproducible interface.。定位。Physical pp. 1--4 definition and Theorem 1.1; pp. 7--18 induction and pencil construction.。全卷 31 页。后续条件。Fix a small d,m instance, reproduce the stated CP maps and check the cone equality against the primary Borcea--Branden inputs before creating a mixed-determinant SDP certificate.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。Suvrit Sra local manuscript v1 (31 physical pages; publication status not verified here). The generalized-Lax headline theorem is a long normalization-sensitive matrix/determinantal proof; its inductive and external determinant steps were not independently checked。定位。physical pp. 1,4,12,25: theorem statement and determinant proof stages。全卷 31 页。后续条件。First isolate a fully typed low-dimensional identity with a direct symbolic check, then separately audit the theorem's proof dependencies。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。The local 31-page v1 PDF exactly matches public revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. Its rank-one bordering identity was isolated as a caller-supplied finite rational interface and independently replayed with exact Fraction arithmetic. The generalized-Lax conclusion is not adopted。定位。physical pp. 4-6, Lemma 2.3。全卷 31 页。后续条件。The cone theorem still requires the Borcea--Branden real-rootedness/interlacing input, the exit-threshold lemma, and the full pencil induction。
- 已采用构件。物理页 4, 5, 6。For caller-supplied rational symmetric matrices, exactly evaluates the finite mixed determinant and verifies the affine bordering identity. It does not prove hyperbolicity, a cone equality, or a spectrahedral pencil. [方法说明](../../math-mixed-determinant-border-certificates/references/mixed-determinant-border.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-mixed-determinant-border-certificates@327effb15011a1abb87cbaa6cf69ed6dea893226e12021fa0a518dd8c72600d5。
- 处置依据。已重算 SHA-256 一致。v1 预印本物理 pp.5–6 的 Lemma 2.3 写出秩一方向仿射式及加边行列式恒等式。精确分数重放 d=1,m=2 正例得 base=5、导数 1/4,4/9、lhs=rhs=845/36。仅采用给定有理对称矩阵的有限恒等式；不采用双曲锥谱表示归纳或外部实根性输入。

### Tsallis Metrics on Density Matrices via the S-Divergence

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。14 页。SHA-256 为 `af9de7547106524c4e3bb1b878cd5b3a3784a37d15ab46dcb07f0e3add7f03ca`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/tsallis/v1/tsallis-v1.pdf)
- 原文位置。pp. 1–7, Theorems 1.1–1.2 and 3.2 with proof
- 局部构件。Four-point S-divergence negative-type certificate: a Cayley-coordinate critical-point argument gives PSD \[−log det(I−U_iU_j)\] for i,j≤3, whose integral representation yields three-point trace-power-kernel positivity and a metric criterion.
- 依赖。Author v1. Requires positive-definite matrices/strict contractions, S-divergence identities, the scalar trace-power integral representation, and Schatten-norm geometry.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The source states an explicit metric range for the Tsallis centroid divergence and gives a four-point S-divergence proof route, but the claimed global metric theorem is a recent author preprint and its integral/trace-power transitions remain unverified.。定位。Theorems 1.1--1.2 and reduction (physical pp. 1--2); four-point proof and sharpness construction (physical pp. 3--5)。全卷 14 页。后续条件。Verify the four-point log-det kernel argument, the trace-power integral representation, and the tensoring endpoint transfer for the specific alpha range.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The metric result relies on a four-point log-determinant kernel, a trace-power integral representation and a tensoring transfer across the stated alpha range.。定位。physical pp. 1--5, Theorems 1.1--1.2, Theorem 3.2 reduction and four-point argument。全卷 14 页。后续条件。Audit the four-point kernel argument, integral representation and endpoint transfer for the caller's positive-definite density matrices and precise alpha range.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The v1 source provides a bounded-density-matrix/alpha-range contract for its Tsallis S-divergence metric route, including its four-point kernel and excluded range。定位。physical pp. 1--2 (main theorem and range); pp. 3--8 (four-point and trace-power route)。全卷 14 页。后续条件。For use beyond source citation, verify the log-determinant four-point argument, trace-power integral representation, and endpoint/tensoring transfer for the exact positive-definite input and 1/2<=alpha<1 range。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6, 7, 8。Source contract for positive-definite density matrices and 1/2<=alpha<1 only. It retains the trace-power, four-point-kernel, and Schatten-geometry dependencies and does not extend to the excluded p>2 range. [方法说明](../../math-operator-algebra-certificates/references/sra-tsallis-s-divergence.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-operator-algebra-certificates@9d5977a32c376cc87301baa18f96e7f0932bc35912ed56b92a84d794fe1a7906。
- 处置依据。重算 tsallis-v1.pdf 哈希一致；物理页1–2给出正定密度矩阵与1/2≤α<1的指标范围，页3–5给出四点负型，页6–8给出trace-power转移与p>2反例。来源卡未误扩展到奇异输入或p>2。

### Weak positivity of Schur forms under decomposable curvature

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。37 页。SHA-256 为 `25eb3c90d1d5d56ef9e46e27761a82369e027bad5425e410e40621cee64ccf52`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/qperm/v1/qperm-v1.pdf)
- 原文位置。pp. 1–2; pp. 5–10, Theorem 2.3 and Propositions 3.1–3.3; pp. 19–21, Proposition 5.1
- 局部构件。Quaternionic-Gaussian determinant representation certifies nonnegative mixed determinant Γ_n for decomposable positive maps; entanglement-breaking-addition expansion reduces hereditary sign to all square compressions.
- 依赖。Author v1. Requires Kraus decomposability, Gurvits's Gaussian determinant identity, and Finski's incidence/quotient-curvature input. It explicitly does not prove unrestricted positive-map or general Schur-form positivity.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。The decomposable-curvature route is a concrete candidate, but it relies on Gurvits's Gaussian determinant identity and Finski's quotient/incidence formula; the source explicitly does not prove unrestricted positive-map or general Schur-form positivity.。定位。Main scope and Theorem 5.3 description (physical pp. 1--2); hereditary determinant positivity interface (physical pp. 3--5)。全卷 37 页。后续条件。Verify decomposability for the supplied curvature map and independently check the Gurvits and Finski inputs before concluding weak Schur-form nonnegativity.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The decomposable-curvature conclusion uses a quaternionic-Gaussian determinant representation and Finski's incidence formula, each external to the finite source interface.。定位。physical pp. 1--5 and 19--21, Theorem 2.3, determinant interface and applications。全卷 37 页。后续条件。Verify a supplied curvature map's Kraus decomposability, then check the Gurvits determinant identity and Finski quotient/incidence input before concluding weak Schur-form nonnegativity.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The v1 source supplies a conditionally reusable decomposable-curvature interface and explicitly marks the obstruction beyond that cone。定位。physical pp. 1--5 (scope, decomposability, Gaussian determinant); pp. 19--21 (Chern and Schur-form transfer)。全卷 37 页。后续条件。A caller must provide and verify its Kraus decomposition and dimensions; then independently check the Gaussian determinant identity and Finski quotient/incidence inputs before concluding weak Schur-form nonnegativity。
- 已采用构件。物理页 1, 2, 3, 4, 5, 19, 20, 21。Conditional source interface for a supplied decomposable curvature map. It requires the Kraus decomposition, the Gaussian determinant identity, and Finski quotient/incidence inputs; it does not cover unrestricted positive maps. [方法说明](../../math-operator-algebra-certificates/references/sra-decomposable-schur-forms.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-operator-algebra-certificates@9d5977a32c376cc87301baa18f96e7f0932bc35912ed56b92a84d794fe1a7906。
- 处置依据。已重算 SHA-256 一致。v1 作者预印本物理 pp.1、5–10 陈述分解正映射的四元数高斯行列式路线与 Γ_n 非负性；pp.19–21 给压缩不变量/Chern 形式应用。未发现对应的有限可执行证书；仅记录带明确 Kraus 分解时的预印本陈述，不认证高斯恒等式、Finski 输入或一般 Schur 形式正性。

### Wigner–Yanase–Dyson Metrics Have Monotone Curvature

- 来源与本机版本。其他 GitHub 作者。v1 · 作者公开原稿。20 页。SHA-256 为 `e511329cad265f2f83f3ed14fee1a4a97d82a6c9bd448ecb4c535a386233d156`。 [发布入口](https://github.com/suvrit/preprints/blob/main/preprints/wyd/v1/wyd-v1.pdf)
- 原文位置。pp. 1–3, Theorem 1.1; pp. 8–9, Proposition 2.6/Lemma 2.7; pp. 9–15, Theorem 3.12 and conclusion
- 局部构件。Linewise Stieltjes-transform method: prove a boundary-imaginary-part sign for Dittmann's three-variable kernel, then reciprocal-Stieltjes concavity yields WYD scalar-curvature monotonicity uniformly in dimension.
- 依赖。Author v1. Requires Dittmann's curvature formula, the companion p=1 boundary estimate, exact divided-difference decomposition, and non-explicit uniform ε; conclusion applies only for p near 1.
- 审阅状态。candidate
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。Physical 20-page author v1 verified. Theorem 1.1 has non-explicit epsilon and its Stieltjes route depends on Dittmann's formula and a companion p=1 boundary inequality; it is not a finite certificate for a supplied metric parameter.。定位。Theorem 1.1 (p.2); reduction (pp.3,8--10); completion/failure at p=2/3 (p.15).。全卷 20 页。后续条件。Audit the companion p=1 source and Dittmann formula, then provide explicit epsilon and a certified boundary-sign verifier.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The monotone-curvature theorem supplies only a non-explicit epsilon. Its Stieltjes reduction depends on the companion p=1 boundary estimate and Dittmann's formula, so it cannot yet certify a supplied numerical WYD parameter.。定位。physical pp. 1--4 and 8--16, Theorem 1.1 and Stieltjes reduction。全卷 20 页。后续条件。Audit the companion boundary theorem and Dittmann formula, then derive an explicit epsilon and a finite boundary-sign certificate.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The local 20-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. Version metadata confirms the stated result retains a non-explicit epsilon; it depends on Dittmann's formula and a companion p=1 boundary theorem, with no finite parameter certificate in the release。定位。physical pp. 1-4, 8-16; public preprints/wyd/v1/versions.json。全卷 20 页。后续条件。Audit those two inputs, derive an explicit epsilon, and supply a directed boundary-sign verifier before applying to a numerical p。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。The local 20-page PDF exactly matches v1 in public repository revision cd53b549a7fd5a7a903e4b3147fef8f4d4b4e39e. The theorem retains a non-explicit epsilon and depends on Dittmann's formula plus a companion p=1 boundary estimate; no finite parameter certificate or source replay is present in the v1 directory。定位。physical pp. 1-4 and 8-16; public preprints/wyd/v1/。全卷 20 页。后续条件。Audit both external inputs, derive an explicit epsilon, and provide a directed boundary-sign verifier before applying the statement at a numerical p。
- 复核记录。2026-11-26T20:37:23+08:00。adopted-local。component。
- 本次依据。The p=2/3 boundary computation was replayed exactly from the three-term kernel decomposition, obtaining H=-271/1456-(11/182)i. It is a finite obstruction to this boundary-sign route, not a curvature result。定位。Physical pp. 4–5, Proposition 2.2; physical p. 15, Remark 3.13。全卷 20 页。后续条件。The non-explicit neighborhood-of-one theorem still depends on Dittmann’s formula and the companion p=1 boundary theorem; explicit epsilon remains unavailable。
- 已采用构件。物理页 4, 5, 15。Exact finite counterexample to the boundary-imaginary-part sign used by the source Stieltjes route at p=2/3; no conclusion about WYD curvature monotonicity. [方法说明](../../math-operator-algebra-certificates/references/wyd-boundary-obstruction-source.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-operator-algebra-certificates@9d5977a32c376cc87301baa18f96e7f0932bc35912ed56b92a84d794fe1a7906。
- 处置依据。重算 wyd-v1.pdf 哈希一致；物理页4–5的三项分解及页15 Remark 3.13均在原件中。Fraction 精确重放得到 H=−271/1456−(11/182)i，虚部严格为负；仅证实该 Stieltjes 边界符号路线在p=2/3受阻，不推出曲率结论。

## 几何、覆盖与极大算子

### A Lean-verified strict edge net for crossed polygonal roofs over a parallelogram

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `18811b3183d02d20bcc279c6e050488da45de5461c74ca2c57cd8761089f1e05`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/durer-crossed-roofs/note.pdf)
- 原文位置。local PDF pp. 1, 3 (construction and formal Theorem 1); p. 9 (tooling/provenance disclosure)
- 局部构件。Coordinate unfolding maps for a crossed-roof family, with monotone roof/floor arc-length coordinates intended to give chartwise isometry and strict non-overlap.
- 依赖。The claimed formal statement concerns coordinate maps; the facet/cut-tree/disk-topology arguments remain textual. The document itself says its Lean files, frozen build and generated certificate must be the source for kernel verification, none of which was replayed in this audit.
- 审阅状态。held — author/AI workflow draft; do not use its strict-net conclusion or formalization claim without a reproducible Lean-source audit.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。Physical 10-page author manuscript verified. The coordinate statement is explicit, but strict-net use needs unavailable external Lean sources/build and textual facet, cut-tree, and disk-topology arguments.。定位。Formal Theorems 1--2 and maps (p.3); tooling disclosure (p.9).。全卷 10 页。后续条件。Obtain the pinned Lean source, certificate, and toolchain; replay it and check the formal objects against crossed-roof topology.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The coordinate charts are explicit, but the strict-net claim relies on unavailable Lean sources and the unformalized facet, cut-tree, disk-topology, and simple-polygon assertions.。定位。Physical pp. 3--4 for coordinate charts and contacts, and pp. 6--9 for the formalization boundary.。全卷 10 页。后续条件。Obtain the frozen Lean source, certificate, and toolchain; replay them and compare their formal objects to the crossed-roof topology.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The local 10-page author manuscript and matching public source tree were checked. The coordinate charts are explicit, but the strict-net conclusion still depends on unavailable Lean replay plus nonformal facet/cut-tree/disk-topology assertions; no standalone finite input/output component was recovered。定位。physical pp. 3-4, 6-9; public lean/Research/TaskV/Durer/。全卷 10 页。后续条件。Replay the pinned source with Lean and compare the formal chart objects to the manuscript's crossed-roof topology and strict non-overlap hypotheses。

### A non-hollow lattice 4-simplex of covering radius 2 outside the equality list of a conjecture of Codenotti, Santos and Schymura

- 来源与本机版本。其他 GitHub 作者。作者公开稿。10 页。SHA-256 为 `520e8b99fbebb9f3a32398fa5d74f9ad368ee2fc91f64674857be6ab0a0592f9`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/css-covering-equality/note.pdf)
- 原文位置。local PDF pp. 1, 4–5 (simplex claim, volume/equality-list argument and Lemma 4)
- 局部构件。Specific lattice 4-simplex proposed as an equality-case counterexample, combining a covering construction, an interior-lattice-point claim and an invariant excluding direct-sum/translation constructions.
- 依赖。The equality-list exclusion is a textual Lemma 4 and the origin/interior and radius claims are attributed to Lean coordinate checks; this audit read the proof pages but did not obtain/replay the Lean source or independently certify the covering-radius computation.
- 审阅状态。held — retain as an unverified candidate counterexample, not as a settled refutation or a reusable lattice-covering theorem.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。Physical 10-page author manuscript verified. It gives a small residue proof for a radius-2 simplex, but the counterexample/equality-list claim depends on un-replayed Lean material and non-Lean Lemma 4.。定位。Residue Lemma 3 and Proposition 1 (p.4); equality-family Lemma 4 (p.5); Lean claim (p.9).。全卷 10 页。后续条件。Independently replay the residue computation, certify covering and interior-point steps, and check equality-list comparison against primary CSS definitions.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The 1296-residue Lemma 3 is an explicit finite statement with a printed exhaustive Python formulation. Its use as a full radius/equality-list result has separate affine and structural dependencies.。定位。Physical p. 4, Lemma 3 and the residue step of Proposition 1.。全卷 10 页。后续条件。Use the finite checker only after fixing modulus, weights, and score threshold. Covering-radius and equality-list conclusions require their separate geometric arguments.。
- 已采用构件。物理页 4。Exact finite residue minimax check for supplied integer modulus, weights, threshold, and optional witness. [方法说明](../../math-l03-rational-and-interval-certificates/references/css-covering-residue-certificate.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l03-rational-and-interval-certificates@b11dfaed632590e4c71d49a73d59a3f56c6c7e455faa5d244909f4eca4fd59c0。
- 处置依据。作者公开预印本（10 页；无期刊/预印本编号）。物理页 4 的 Lemma 3 是 m=6、u=(2,1,1,1) 的有限剩余最小极大值；实跑穷尽 1296 个剩余，最大最小分数为 8，给定见证六分数为 8,13,12,11,10,9。未采用覆盖半径、内部格点、等号分类或 Lean 声称。

### Bounds for the weak type (1,1) constant of the centred maximal operator over squares

- 来源与本机版本。其他 GitHub 作者。作者站在线版。12 页。SHA-256 为 `4cfd1ec7e22e15a6b80e13eb3e72e9d02386c93cdb28dc3aec0721324653e31e`。 [发布入口](https://github.com/tejasvi/square-maximal-weak-type)
- 原文位置。local PDF p. 2 Theorems 1.2–1.3; pp. 6–9 kernel and periodic-measure proofs; p. 12 formalization/disclosure
- 局部构件。Centred-maximal bound workflow: fractional comparison kernel with exact Bernstein/ball-arithmetic positivity checks, plus a finite periodic-measure lower-bound covering certificate.
- 依赖。Upper comparison principle and earlier bounds are attributed to Lin; actual certificate code and the asserted Lean verification are external, while the PDF specifies α=47/40, R=33/20, h=1/32 and proof structure.
- 审阅状态。candidate—use as a router-level certified-computation pattern only; numerical constants require replay of the external exact certificates.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。Physical 12-page author-hosted manuscript verified. It specifies a concrete kernel and exact-certificate architecture, but its 1,181 dyadic coefficients and certificate programs are external; the numerical bounds cannot be re-certified from PDF alone.。定位。Theorems 1.2--1.3 and parameters (p.2); upper design (pp.6--8); lower design (pp.8--9); formalization (p.12).。全卷 12 页。后续条件。Fetch and pin the stated certificate bundle, then replay the Bernstein/ball-arithmetic and periodic-union exact computations.。
- 复核记录。2026-11-26T19:04:42+08:00。candidate。dependency。
- 本次依据。The author-hosted paper fixes alpha, R and h and describes upper and lower certificate architectures, but the 1,181 coefficients, source programs and exact lower covering data are absent from the PDF.。定位。Physical p. 2 states Theorems 1.2--1.3 and parameters; pp. 6--9 describe the upper and lower certificates; p. 12 describes formalization.。全卷 12 页。后续条件。Pin and replay the stated certificate bundle, including Bernstein or ball-arithmetic positivity and periodic-union exact computations.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The author-hosted square-maximal manuscript fixes its kernel parameters and certificate architecture, but the coefficient bundle, programs, exact covering data, and asserted formalization are external to the PDF。定位。physical p. 2 (Theorems 1.2--1.3 and parameters); pp. 6--9 (upper/lower certificate designs); p. 12 (formalization disclosure)。全卷 12 页。后续条件。Pin and replay the stated certificate bundle, including all Bernstein or ball-arithmetic positivity checks and the periodic-union lower-cover computation, before certifying either numerical constant。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Two pinned integer programs agree on the exact periodic lower ratio. Two Arb implementations both pass C1–C4 under Python 3.12.13 and python-flint 0.9.0. Positivity of A K was checked on 219732 cells and on 443754 leaves in the two replays, respectively, with zero failures。定位。Physical pp. 2–9, Theorem 2.2, Lemma 3.1, kernel (1.4), C1–C4 and Lemmas 6.1–6.2。全卷 12 页。后续条件。Use the stated square-to-diamond and distributional transfer or the strict-radius periodic smoothing argument as appropriate. The replays apply to this planar centered basis。
- 已采用构件。物理页 2, 3, 4, 5, 6, 7, 8, 9。Replay the specific planar centered-square kernel and periodic atomic certificates under the matching analytic transfer and normalization. [方法说明](../../math-centered-cube-endpoint-budget/references/tomar-square-periodic-lower.md)。
- 复核记录。2026-11-30T16:48:00+08:00。adopted-local。component。
- 本次依据。核对物理页 7 及固定源码 `3af09fc` 的 C4。在已给 C1 的非负性下，K=0 时每个对称坐标二阶增量非负。恢复证书系数后用精确有理数核验两个正步长的代表性零域点，并检查负值输入的拒绝。支撑域内的近相消点和 r=R 邻域继续使用原有两套 Arb 全域覆盖记录。 [确定的零域规约](../../math-centered-cube-endpoint-budget/references/tomar-square-zero-set-c4.md)

### Centred maximal constants for squares: c₂ &lt; 4

- 来源与本机版本。其他 GitHub 作者。手稿标日期 2026-09-30。9 页。SHA-256 为 `e53e9da9dd9c6f9cf5389bd1b7ed9a7b14e7aa3c82634952e9e64ba27046005d`。 [发布入口](https://github.com/CoolRmal/centered-maximal-constant/commit/72c022b)
- 原文位置。local PDF p. 1 Theorem 1; pp. 5–6 proof via partial balayage/minimum principle
- 局部构件。Conditional comparison-principle transfer: if an even L1 kernel majorizes the diamond and has nonnegative fractional operator off zero, then c₂ is bounded by half its integral.
- 依赖。Relies on Spector–Stockdale partial balayage and Courrège representation; the PDF is an explanatory manuscript and does not itself supply a concrete kernel/certificate yielding the strict numerical conclusion.
- 审阅状态。held—retain only the conditional transfer lemma; do not record c₂&lt;4 as a locally instantiated proof.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。Physical 9-page explanatory manuscript verified. Its Theorem 1 is a caller-premise transfer: an even integrable K majorizing the diamond with A_alpha K>=0 off zero yields c2<=integral(K)/2 after its normalization. No concrete strict kernel is supplied.。定位。Theorem 1 and partial-balayage steps (p.1); minimum-principle conclusion (pp.5--6).。全卷 9 页。后续条件。Supply a concrete kernel plus a certified off-origin fractional-operator sign proof. Current nonlocal-balayage skill is adjacent but has no square-maximal comparison certificate.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Theorem 1 is a usable caller-premise comparison transfer. Its stated nonlocal-kernel hypotheses and normalization are now recorded at the existing centered-square endpoint entry. The strict constant needs a separate sign certificate.。定位。Physical p. 1 states Theorem 1; pp. 5--8 give the partial-balayage, minimum-principle and comparison steps; pp. 8--9 state the numerical candidate.。全卷 9 页。后续条件。A concrete kernel with a certified off-origin A_alpha sign calculation is required for any numerical c2 bound.。
- 已采用构件。物理页 1, 5, 6, 7, 8。A caller-premise two-dimensional square-maximal transfer with a supplied even majorant and certified off-origin nonlocal sign. It does not certify a strict numerical constant. [方法说明](../../math-centered-cube-endpoint-budget/references/lin-square-comparison-premise.md)。

### Continuous planar isotropy (extended manuscript)

- 来源与本机版本。其他 GitHub 作者。作者公开稿。5 页。SHA-256 为 `36cd77087f0e9ca47b6ad297183732a165c8ab3b00dc7f0b068fc0f9eca4159d`。 [发布入口](https://github.com/alexodas/pythagorean-isotropy-lean/blob/v0.2.0/manuscript/continuous_planar_isotropy_explained.pdf)
- 原文位置。local PDF pp. 1–3: scope disclaimer, Theorem 2.1 and continuous-action-to-axis-reachability argument
- 局部构件。Conditional rigidity schema: continuity plus a supplied linear isometric action, quarter-turn, axial calibration and rigidity imply the Euclidean norm; a trigonometric model supplies the converse.
- 依赖。All geometry is explicitly assumed as a linear action rather than derived from incidence axioms; Lean theorem is in the external tagged repository v0.2.0.
- 审阅状态。candidate—conditional hypothesis-audit component only; it is not a foundational derivation of planar Euclidean geometry.
- 复核记录。2026-11-26T18:11:16+08:00。adjacent。context。
- 本次依据。Physical 5-page AI-generated explanatory manuscript verified. It gives conditional rigidity from supplied continuous linear action and calibration, not a derivation from incidence axioms; Lean claim is external.。定位。Scope/authorship disclaimer (p.1); assumptions and implications (pp.2--4).。全卷 5 页。后续条件。Use only with all action, continuity, quarter-turn, calibration, and rigidity hypotheses supplied; replay tagged Lean theorem before relying on its status.。

### Covering minima of the standard terminal simplex and a discrete surface area bound for the covering radius of simplices

- 来源与本机版本。其他 GitHub 作者。作者公开稿。13 页。SHA-256 为 `1536f6a641b5eb241191a66351eeaac8b7af17d3cedc88e0ddbf85bf4ab406ef`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/css-covering-minima/note.pdf)
- 原文位置。local PDF pp. 3–7: Theorems 1–2, sawtooth averaging Lemma 5, and proofs; pp. 9–10 Lean statement map
- 局部构件。Sawtooth/Hermite averaging certificate for lattice covering: choose a common phase t to control weighted fractional parts, then turn it into a simplex covering decomposition.
- 依赖。Uses Codenotti–Santos–Schymura for conjecture formulation and for the separate lattice-polytope implication; external Lean artefacts cover the stated measured theorem.
- 审阅状态。candidate—core averaging proof is present; do not infer the equality characterization or unformalized cited implication.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。Physical 13-page author manuscript verified. Lemma 5 is fully written on pp.4--5 and yields a finite jump-phase set for rational inputs. Exact Fraction code independently checks this bounded component, excluding later covering conclusions and Lean claims.。定位。Hermite identity and Lemma 5 proof (pp.4--5); downstream geometric applications (pp.5--7).。全卷 13 页。后续条件。Checker requires only rational phases, positive integer q_j, and positive rational weights. Theorem 1/2 applications need the source's kernel-rounding, determinant, barycentric, and lattice hypotheses.。
- 已采用构件。物理页 4, 5。Exact rational finite-instance certificate for the sawtooth phase inequality only; it does not certify the source's lattice covering theorems or Lean claims. [方法说明](../../math-l03-rational-and-interval-certificates/references/sawtooth-hermite-phase-certificate.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l03-rational-and-interval-certificates@b11dfaed632590e4c71d49a73d59a3f56c6c7e455faa5d244909f4eca4fd59c0。
- 处置依据。作者公开预印本（13 页；无期刊/预印本编号）。物理页 4--5 的 Hermite 恒等式与 Lemma 5 给出有理输入的有限跳点相位构件；实跑正例得到 5 个候选相位、见证 t=-1/21，左端 5/21 不超过界 5/8。未采用后续覆盖定理或 Lean 声称。

### Illumination numbers of convex bodies between a triangular prism and a cube

- 来源与本机版本。其他 GitHub 作者。作者公开稿。8 页。SHA-256 为 `061348a08d4a94960d52d25383f4f9230df7f0e5209fa0751159dca57f8273a7`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/illumination-prism-sandwich/note.pdf)
- 原文位置。Author-hosted manuscript, 23 Nov 2026, PDF pp. 1–6, Theorem 1 and Lean mapping; no journal/preprint identifier stated.
- 局部构件。Coordinate sandwich illumination trichotomy for P⊆K⊆\[0,1\]^3.
- 依赖。Needs exactly the triangular prism P, opposite edge E, compact convex K, and the claimed Lean source bundle; it gives no general 3D illumination bound.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。Physical 8-page author manuscript verified. The coordinate prism/cube trichotomy is narrow and its upper-bound claim relies on external Lean; it yields no general illumination bound.。定位。Theorem 1 (p.2); lower-bound argument (p.3); Lean mapping/provenance (pp.6--7).。全卷 8 页。后续条件。Obtain/replay Lean package and separately inspect written upper bound for compact convex K between exact P,Q,E.。
- 复核记录。2026-11-26T19:04:42+08:00。held。dependency。
- 本次依据。The prism/cube trichotomy has an explicit coordinate statement, but the claimed all-compact-convex-body upper bounds are delegated to an unavailable Lean project and its accompanying geometric premises.。定位。Physical pp. 1--6, Theorem 1, the lower-bound construction, and the Lean mapping.。全卷 8 页。后续条件。Replay the pinned Lean package and inspect the written compactness and illumination-direction proof for the exact P, Q, and E assumptions.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The local 8-page author manuscript and its matching public source tree were checked. Its useful statement is a narrowly parameterized prism/cube illumination assertion, but the all-compact-convex-body upper bound remains delegated to Lean and has no independent finite caller interface in this review。定位。physical pp. 2-6; public lean/Research/TaskV/Illumination/。全卷 8 页。后续条件。Replay the source's illumination Lean modules with the matching toolchain and audit the formal hypotheses against the prism P, cube Q, and edge E before using the upper bound。

### Lattice simplices whose Minkowski length exceeds the lattice diameter, and dilates whose Minkowski length is not quasi-linear

- 来源与本机版本。其他 GitHub 作者。作者公开稿。11 页。SHA-256 为 `5070e4926a90b8a6a394013f023ca03b04706d71b36c667ff7ba3a6ab632b528`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/minkowski-length-simplices/note.pdf)
- 原文位置。Author-hosted manuscript, 22 Nov 2026, PDF pp. 2–10, Theorems 1–2 and Lean mapping; no journal/preprint identifier stated.
- 局部构件。Explicit lattice-simplex counterexamples for L(P)=ℓ(P) and quasi-linearity of L(tP).
- 依赖。Uses the two displayed 3D simplices T and U, exact lattice-point/segment packing inequalities, and pyramid transfer; claimed Lean checks are a separate repository dependency. It does not supply a general Minkowski-length algorithm.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。Physical 11-page author manuscript verified. It states explicit tetrahedra and finite packing arguments, but claimed formal verification is external and problem-resolution claims require checking the cited primary edition and full finite certificates.。定位。Theorems 1--2 and citation caveat (p.2); corner/T certificate (pp.3--4); U proof (p.5); Lean map (p.9).。全卷 11 页。后续条件。Verify cited problem statements, then certify lattice points/no-cube table/packing inequalities or replay pinned Lean project.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。Lemma 1 gives a complete elementary equivalence between a translated sum of integer segments and its finitely many corners. Exact barycentric containment supplies a reusable lower-bound certificate.。定位。Physical p. 3, Lemma 1 and the lower-bound construction in Proposition 1.。全卷 11 页。后续条件。Exact Minkowski lengths, the upper packing bound, lattice diameter, and the quasi-linearity counterexample require their separately stated arguments.。
- 已采用构件。物理页 3。Exact rational barycentric check that all segment-sum corners lie in a supplied integer simplex, proving only the associated lower bound. [方法说明](../../math-l02-adversarial-input-search/references/minkowski-length-corner-certificate.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l02-adversarial-input-search@b33ea91d0af3d98c81da6a576cf3949980429a1538455678a07f219b0596a5c1。
- 处置依据。原件哈希与 11 个物理页一致。物理页 3 的 Lemma 1 仅支持单纯形中线段和的角点有理重心检查；源四面体样例 4 个角均在内，故只得到长度至少 2，不采纳精确 Minkowski 长度、格直径或准线性反例。

### The Chaise Longue Theorem

- 来源与本机版本。其他 GitHub 作者。v12 · 作者公开原稿。82 页。SHA-256 为 `1334d04bfd19dfeca0593a9fdedb31c1dae747915e493922862f7c1c7e56c056`。 [发布入口](https://github.com/tretoef-estrella/chaise-longue-theorem/blob/main/paper/THE_CHAISE_LONGUE_THEOREM_v12.pdf)
- 原文位置。THE_CHAISE_LONGUE_THEOREM_v12.pdf, pp.1-9, 62-67
- 局部构件。Group-ring reduction of Fermat primitivity to characteristic-p dimension counts.
- 依赖。Unrefereed v12; geometric theorem depends on Pham and Degtyarev-Shimada; external Lean/topology not audited.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。Physical 82-page author v12 verified. Algebraic group-ring dimension claims need a large un-replayed Lean project; geometric consequences also call on Pham and Degtyarev--Shimada inputs. The manuscript is unrefereed.。定位。Abstract/result table (pp.1--2); reduction (pp.3--4); Theorem B/A (pp.6--7); certificate scope (pp.62--67).。全卷 82 页。后续条件。For bounded algebraic use, replay exact Lean sources and audit characteristic-p reduction; for geometry also verify primary topological results and source-to-formalization correspondence.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The v12 author manuscript separates a Lean-claimed algebraic quotient theorem from the topological transfer needed for Fermat-lattice primitivity. Neither the asserted Lean project nor the cited Pham and Degtyarev--Shimada inputs were available to run or compare with the manuscript's group-ring objects.。定位。physical pp. 1--3 state the algebraic theorem, its Lean claim, and the topological transfer; p. 2 tabulates which conclusion depends on external topology; pp. 62--67 describe certificates and their stated scope。全卷 82 页。后续条件。Obtain a pinned Lean 4/Mathlib project and reproduce the algebraic theorem with its exact statement. For the geometric conclusion, verify the relevant Pham homology theorem and Degtyarev--Shimada intersection/topological identifications against the source-to-formalization map.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Rehashed local v12 (82 physical pages). Adopt only the printed algebraic group-ring quotient as a caller-premise workflow: it makes the input ideal, count Q_k(m), and required full matching family explicit. The author’s public repository contains the cited Lean project, but this review did not pin or build it; no topological or integral-Hodge conclusion is adopted。定位。pp. 1–4, 45–50, 63–66, 70, 78–82。全卷 82 页。后续条件。For a proof-level use, pin and build the Lean project and independently discharge the external Degtyarev–Shimada/Pham bridge; otherwise require the exact quotient theorem as a caller-certified premise。
- 已采用构件。物理页 1, 2, 3, 4, 45, 46, 47, 48, 49, 50, 63, 64, 65, 66, 70。Treat the source's theorem as a caller-certified algebraic quotient premise only after the supplied R, full matching family, generators psi_J, and Q_k(m) have been matched to its definitions. Deductions from those already supplied data are conditional; do not infer the topological bridge or any integral-Hodge conclusion. [方法说明](../../math-fermat-hodge-lattice-quotients/references/chaise-longue-algebraic-quotient.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-fermat-hodge-lattice-quotients@97b977e068c5afa11d2e1c42969440cd2c7f7a0579b03cb8aa07a4910c35c1a9。
- 处置依据。已重算本地固定 GitHub PDF SHA-256，完全一致。pp.1–4 区分 Main Theorem′ 的代数商与依赖 Pham/Degtyarev–Shimada 的几何转移；p.63 仅报告作者自身审阅/验证叙述。尚未固定、构建或比对公开 Lean 项目，故不采纳任何机器验证或几何后果。

### The Coordinate Pythagorean Theorem from Planar Isotropy (distinct historical manuscript)

- 来源与本机版本。其他 GitHub 作者。作者公开稿。5 页。SHA-256 为 `686bb766e138173770a9dded1923efb369db3528bfd6e11751642485ff6c3de5`。 [发布入口](https://github.com/alexodas/pythagorean-isotropy-lean/blob/64c8ea3ef05d621814bc6460223f1f14d208f543/manuscript/pythagorean_isotropy_ai_disclosure.pdf)
- 原文位置。pythagorean_isotropy_ai_disclosure.pdf, pp.1-5, Thms.2.1,3.1
- 局部构件。Conditional Pythagorean derivation from rigid one-parameter action axioms.
- 依赖。AI-generated author disclosure; claimed Lean only formalizes conditional implication and was not compiled.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The local five-page author/AI-disclosure draft explicitly presents conditional coordinate Pythagorean results; the claimed Lean formalization is not a supplied, replayed build, so its stated assumptions and the formal artifact cannot become a reusable certificate.。定位。1, 2, 3, 4, 5。全卷 5 页。后续条件。Pinned Lean source and reproducible build, plus an independently specified interface for the six geometric assumptions.。
- 复核记录。2026-11-26T19:04:42+08:00。citation。citation。
- 本次依据。This five-page historical disclosure presents a conditional coordinate Pythagorean implication from six rigid-action assumptions, without a reusable finite interface beyond those supplied axioms.。定位。physical pp. 1--5, Theorems 2.1 and 3.1。全卷 5 页。后续条件。A pinned Lean source and a precise executable interface for all six geometric assumptions would be needed for a certificate tool.。

### The Watermark in Every Even Dimension

- 来源与本机版本。其他 GitHub 作者。作者公开稿。16 页。SHA-256 为 `0b47b0127e542c7aa21b6c457d819674fee4a127cf1f73a921b65382bdf51d8e`。 [发布入口](https://github.com/tretoef-estrella/chaise-longue-theorem/blob/main/paper/THE_WATERMARK_IN_EVERY_EVEN_DIMENSION.pdf)
- 原文位置。THE_WATERMARK_IN_EVERY_EVEN_DIMENSION.pdf, pp.1-15, Thms.1-4
- 局部构件。Fermat Hodge-lattice discriminant formula via group-ring ideals/Hilbert functions.
- 依赖。Unrefereed v2; depends on Pham/Looijenga, Shioda sources, Degtyarev-Shimada, BRR and Chaise Longue; patterns observed.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The author v2 manuscript's group-ring discriminant claims explicitly pass through Pham/Looijenga, Shioda, Degtyarev--Shimada and the unrefereed BRR input; no self-contained finite verifier can be extracted without rechecking those dependencies.。定位。1, 2, 3, 14, 15。全卷 16 页。后续条件。Primary versions and checked hypotheses for the cited Hodge-lattice and BRR results.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The 16-page unrefereed v2 derives the general discriminant formula through the Hodge-lattice identifications, the earlier Chaise Longue theorem, and Bezrukavnikov--Riche--Rider Proposition 2.12. Its own summary says the formula is a lower bound without the latter count, while listed machine checks cover only finitely many cells.。定位。physical pp. 1--4 state Theorems 1--3, the formula and group-ring identification; p. 2 lists dependencies and open status; pp. 14--15 distinguish the unconditional lower-bound portion, the BRR-dependent equality, and finite machine checks。全卷 16 页。后续条件。Verify primary Pham/Looijenga, Shioda/Ran, Degtyarev--Shimada and BRR hypotheses for the stated Fermat family, then reproduce the group-ring and Hilbert-function bridge. A pinned check of the cited Chaise Longue formalization is also needed for the asserted primitivity input.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Rehashed local v2 (16 physical pages). Adopt its short lattice-to-group-ring discriminant-quotient derivation only under its displayed homology, character-ideal, unimodularity, primitivity, nondegeneracy, and standard-class hypotheses. The paper itself explicitly identifies the Pham/Looijenga, Hodge-character, Degtyarev–Shimada, and BRR dependencies; unrefereed global claims are excluded。定位。pp. 1–6, 10, 16。全卷 16 页。后续条件。For an unconditional Fermat statement, verify the cited Pham/Looijenga and Hodge-character inputs; for the all-prime equality in Theorem 3 also verify BRR Proposition 2.12。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6, 10, 16。Derive the displayed Hdg(X)^vee/Hdg(X) group-ring quotient only from caller-supplied and checked lattice and character-ideal premises. This conditional deduction does not adopt the source's unverified global hypotheses; optional prime-discriminant formulas retain their stated dependencies. [方法说明](../../math-fermat-hodge-lattice-quotients/references/watermark-lattice-quotient.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-fermat-hodge-lattice-quotients@97b977e068c5afa11d2e1c42969440cd2c7f7a0579b03cb8aa07a4910c35c1a9。
- 处置依据。已重算本地固定 GitHub PDF SHA-256，完全一致。pp.1–3 给出群环/字符理想推导与假设；p.2 明列 Pham/Looijenga、Hodge-character、Degtyarev–Shimada、BRR 依赖；p.10 的说明不替代这些前提。作者稿未同行评审，未重放其 Lean/计算日志或 BRR 输入，故保留为条件接口。

### The discrete quantitative Helly number for five common lattice points

- 来源与本机版本。其他 GitHub 作者。作者公开稿。12 页。SHA-256 为 `3e0f7a08ccc433dc1e80d0c02d9e0d96572d2617bac6dc0efaa29e2fe72113a5`。 [发布入口](https://github.com/Horace-Maxwell/ai4math-results/blob/main/papers/quantitative-helly-five/note.pdf)
- 原文位置。pp. 2–6, Theorems 1–2; Proposition 2
- 局部构件。Parity/midpoint charging: each same-mod-2 triple of lattice points is charged to three nonvertex midpoint witnesses, yielding binomial capacity bounds; the finite low-dimensional residue-class enumeration is separate.
- 依赖。Author GitHub preprint. Applies to a lattice polytope P⊂R^n with at most five nonvertex lattice points; conversion to quantitative Helly uses Averkov et al.'s polytope characterization. The n=2,3 values require finite tables and a planar argument; claimed Lean proof was not replayed.
- 审阅状态。held
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The parity/midpoint charging argument is readable, but the claimed quantitative Helly conclusions also require Averkov et al.'s polytope characterization and low-dimensional finite tables/Lean checks that were not supplied as replayable certificates.。定位。2, 3, 4, 5, 6。全卷 12 页。后续条件。The cited polytope characterization and the exact enumerations or a pinned Lean project with a successful build.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The parity midpoint and triple-recovery formulas prove a finite injection independently of the claimed low-dimensional tables or the Helly transfer. They admit exact integer replay on supplied residue classes.。定位。Physical pp. 4--5, Lemmas 1--2 and Proposition 2.。全卷 12 页。后续条件。The sharp n=2 and n=3 constants need the capacity tables, and quantitative Helly conclusions additionally need the cited polytope characterization.。
- 已采用构件。物理页 4, 5。Exact midpoint-triple injection for a supplied finite mod-two residue class, excluding global capacity and Helly conclusions. [方法说明](../../math-l03-rational-and-interval-certificates/references/quantitative-helly-parity-midpoints.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-l03-rational-and-interval-certificates@b11dfaed632590e4c71d49a73d59a3f56c6c7e455faa5d244909f4eca4fd59c0。
- 处置依据。作者公开预印本（12 页；无期刊/预印本编号）。物理页 4--5 的 Lemmas 1--2、Proposition 2 仅支持同奇偶类三点的中点注入；实跑二维四点类检验 4 个三元组且注入成立。未采用低维容量表、Helly 转换或 Lean 声称。

## 算法复杂性与机器学习

### Truly Subquadratic 3SUM and Subcubic APSP

- 来源与本机版本。Anthropic 关联。Alman and Vassilevska Williams paper; Anthropic published a separate Lean formalization。76 页。SHA-256 为 `d91a79c5dbf1fc662f0c5c1bb2b690ac3d83d9ef5bf872bde4cdaf7cc9e76005`。 [发布入口](https://github.com/anthropics/formal-math/tree/main/3sum-apsp)
- 原文位置。local PDF sha256=d91a79c5dbf1fc662f0c5c1bb2b690ac3d83d9ef5bf872bde4cdaf7cc9e76005; pp. 1–3, 63
- 局部构件。External Alman–Vassilevska Williams research paper; Anthropic’s connection is model provenance and a later separate Lean certification. Main claim is a thin-matrix-product algorithm yielding stated 3SUM/APSP exponents.
- 依赖。The formalization reported on p. 63 is a separate anthropics/formal-math artifact. The mathematical claim depends on the paper’s sparse-lopsided-triangle algorithm and fine-grained reductions; no complete proof audit or pinned Lean build was performed.
- 审阅状态。hold as an external theorem paper; do not classify it as an Anthropic theorem or promote its claimed formalization.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。This is the genuine Alman--Vassilevska Williams arXiv:2610.06783v1 paper: its thin-matrix/sparse-lopsided-triangle route is an external algorithmic theorem, not a bounded mathematical-tool interface. The separate Anthropic formalization is not included or pinned here.。定位。1, 2, 3, 63。全卷 76 页。后续条件。If an adoption is later desired, select one finite matrix-product sublemma and provide its exact input/output contract and pinned proof artifact.。

### Subexponential 3-SAT

- 来源与本机版本。Anthropic 官方。Anthropic research preprint; formalization reported by publisher。49 页。SHA-256 为 `85034e06e1d058aa4ed7d895c226ae755ebd3a5c6614b07ba14981915c4f7360`。 [发布入口](https://hexagonmath.org/2610.00577v1)
- 原文位置。local PDF sha256=85034e06e1d058aa4ed7d895c226ae755ebd3a5c6614b07ba14981915c4f7360; pp. 1–5, 40–44
- 局部构件。Official Anthropic research preprint. It claims deterministic 2^o(n) counting for #3-SAT (hence ETH false); pp. 40–44 supply Lean-facing statements rather than the proof term.
- 依赖。The argument depends on the graph/tensor decomposition, sparsification, machine-model transfer, and a separate Lean proof file. The printed Lean appendix states definitions/theorem types, but this audit did not build the proof or verify the prose-to-Lean bridge described on p. 44.
- 审阅状态。hold; do not promote ETH refutation or install a theorem skill without a pinned source replay and independent audit of reductions/model translation.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The PDF asserts a subexponential 3-SAT/#3-SAT algorithm and refers to a Lean formalization, but the claimed Hexagon v1 source is not the unrelated arXiv:2610.00577 record and no pinned formal release is present; no bounded exact component is independently installable.。定位。1, 2, 3, 40, 44。全卷 49 页。后续条件。Canonical Hexagon/Lean repository revision, build instructions, and a selected finite lemma with executable inputs.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The preprint asserts a deterministic 2^o(n) algorithm and gives Lean-facing statements, but the supplied PDF does not include a pinned proof release or a bounded executable lemma that can be separated from the sparsification, tensor and machine-model reductions.。定位。Physical pp. 1--5 state the algorithm and consequences; pp. 40--44 give the Lean-facing appendix.。全卷 49 页。后续条件。A canonical formal repository revision and build instructions, followed by a selected finite lemma with executable inputs and an audit of the prose-to-Lean reduction interface.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The paper's subexponential #3-SAT assertion depends on sparsification, graph-tensor recursion, machine-model transfer and a separately referenced Lean proof. The local PDF supplies no pinned proof release or bounded independent lemma sufficient for a reusable skill。定位。Physical pp. 1--5, algorithm and runtime claims; pp. 40--44, Lean-facing appendix and reduction interface。全卷 49 页。后续条件。Obtain a canonical formal repository revision and build instructions, then audit one finite lemma and the prose-to-Lean reduction interface before exposing an algorithmic route。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。The accessible formal-math eth directory was recovered only at unpinned public HEAD 11b6c7e3c927df2658f513b6b68ea7f8929c62c5. Its paper.pdf SHA-256 differs from the supplied PDF, so the checkout cannot certify the local manuscript; no Lean build was possible locally。定位。Physical pp. 1--5 (algorithm/model claim) and pp. 40--44 (Lean statement and explicitly nonformal translation steps)。全卷 49 页。后续条件。A source commit or release digest that binds the local PDF to the Lean files, followed by a Lean 4.33.1 build/replay and an audit of the stated machine-model and promised-input bridge。
- 复核记录。2026-11-26T20:37:23+08:00。hold。dependency。
- 本次依据。The only recoverable formal-math ETH directory is at unpinned public HEAD 11b6c7e3c927df2658f513b6b68ea7f8929c62c5 and its paper.pdf has a different SHA-256 from this supplied 49-page PDF. Its Lean declarations therefore cannot certify this manuscript, and no bounded sublemma has a source-to-paper binding。定位。physical pp. 1--5, 40--44; unbound nearby formal-math eth/MainResults.lean。全卷 49 页。后续条件。Obtain a revision or release digest binding this PDF to the Lean files; then replay Lean 4.33.1 and audit the machine-model/promise-input bridge before transferring even a finite algorithmic component。
- 复核记录。2026-11-26T21:06:57+08:00。candidate。dependency。
- 本次依据。The byte mismatch is resolved at the document-content level, not as a Lean replay. The supplied Hexagon v1 PDF has an injected `hexagon:2610.00577v1` stamp and differs in PDF bytes from formal-math. Git history identifies the first primary ETH artifact commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5; its eth/paper.pdf blob is unchanged at 11b6c7e. Actual MATLAB R2026b Update 1 extraction found that, after deleting exactly that injected stamp and normalizing whitespace, the supplied and repository PDFs have identical extracted text (145793 characters). Thus this is a content-level source identity, but neither a cryptographic byte identity nor a proof replay。定位。physical pp.1--5, 40--44; Hexagon v1 stamp; formal-math commit 16a5ce4 (first ETH artifact), eth/paper.pdf and eth/README.md。全卷 49 页。后续条件。Use the identified formal-math ETH project only in an isolated Lean 4.33.1 replay: cache/build/PrintAxioms/comparator, followed by a manual audit of MainResults.lean's input and machine-model boundaries. Do not promote ETH falsity from textual identity or author CI statements。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。The stamped Hexagon copy agrees in extracted text after removing its exact stamp and normalizing whitespace. The same displayed three-bit identity was checked in 4096 MATLAB cases at the bound publication artifact。定位。Physical p. 9 (12), pp. 16–17 (28)–(31), Eight.Signs; Wave 13 text comparison。全卷 49 页。后续条件。Audit the general factorization, the recursion and cost model, and the paper-to-formal bridge. Check the exact Lean 4.33.1 proof and axioms before relying on larger results。
- 已采用构件。物理页 9, 16, 17。Three-bit eight-square signs only. General factorization, recursion and all ETH/SAT complexity conclusions need separate verification. [方法说明](../../math-discrete-proof-transfer/references/eight-square-sign-rule.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-discrete-proof-transfer@e12f9f0f438ea0f7891d4f624a1b6c7ced84891b0dea6c8ee38589f14a9b1a29。
- 处置依据。Published Hexagon 2610.00577v1 PDF hash matched the indexed source. Actual MATLAB replay of `scripts/check_eight_square_signs.m` enumerated 4096 settings: support 512, diagonal 64, cancellation 448, failures 0. Scope is only the displayed three-bit eight-square signs identity, excluding factorization, recursion, and ETH/SAT conclusions.

### VP is not equal to VNP

- 来源与本机版本。Anthropic 官方。Anthropic research preprint; formalization reported by publisher。70 页。SHA-256 为 `e6de6806c7fd939ff536451951b0c44231b3ad1b6148bdb33fcc4e3143268b88`。 [发布入口](https://hexagonmath.org/2611.00954v1)
- 原文位置。local PDF sha256=e6de6806c7fd939ff536451951b0c44231b3ad1b6148bdb33fcc4e3143268b88; pp. 1–5, 11, 17, 60–70
- 局部构件。Official Anthropic research preprint. It claims superpolynomial general arithmetic-circuit lower bounds over all fields and a Lean formalization; the written route splits into flat/contracting cases.
- 依赖。The exact statement relies on the full Appendix proof and the formal-math Lean development (Lean 4.33.1/Mathlib commit 0df444a360e reported on pp. 11, 66–70). pp. 17 and 63 expressly mark places where Lean, rather than prose, carries details. No checkout/build or full proof verification was performed.
- 审阅状态。hold; do not promote VP≠VNP, border-complexity consequences, or a theorem skill until independently replayed and statement/dependency-audited.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The PDF states a broad VP≠VNP lower bound and names Lean declarations, but its Hexagon v1 identifier is not the unrelated arXiv:2611.00954 record. The named Lean development is absent, so the extensive paper route does not yield a standalone verified tool.。定位。1, 2, 66, 67, 68, 69, 70。全卷 70 页。后续条件。Canonical formalization revision and a replayed build, followed by a narrowly scoped finite algebraic-circuit subcertificate.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The Anthropic preprint states a general arithmetic-circuit lower bound and delegates material proof details to a named Lean development that is not present in the local source bundle.。定位。physical pp. 1--2, 11, 17, and 60--70。全卷 70 页。后续条件。Obtain a pinned formalization revision, replay its build, and trace the theorem interface through the flat and contracting cases before exposing a lower-bound route.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The asserted arithmetic-circuit lower bound delegates material parts of the proof to a named Lean development and an extended appendix. The local source gives neither a checkout nor a finite independent subcertificate that bridges the flat and contracting cases to the circuit model。定位。Physical pp. 1--5, Theorem 1.1 and proof architecture; pp. 11, 17 and 60--70, formalization and appendix dependencies。全卷 70 页。后续条件。Obtain and build the stated formalization revision, trace a selected declaration through both cases, and audit the circuit-model transfer before exposing any lower-bound interface。
- 复核记录。2026-11-26T20:08:24+08:00。hold。dependency。
- 本次依据。The accessible formal-math vp-vnp directory was recovered only at unpinned public HEAD 11b6c7e3c927df2658f513b6b68ea7f8929c62c5. Its paper.pdf SHA-256 differs from the supplied PDF. The Statement.lean interface is therefore only an unverified nearby artifact, and no local Lean build/replay was possible。定位。Physical pp. 1--5 (Theorem 1.1/model), pp. 66--70 (formalization map and documented divergences)。全卷 70 页。后续条件。A revision/digest binding the local PDF to its Lean development, then a Lean 4.33.1 build/replay and a statement-to-circuit-model audit through both flat and contracting cases。
- 复核记录。2026-11-26T20:37:23+08:00。hold。dependency。
- 本次依据。The only recoverable formal-math VP--VNP directory is at unpinned public HEAD 11b6c7e3c927df2658f513b6b68ea7f8929c62c5 and its paper.pdf hash differs from this supplied 70-page PDF. Statement.lean is therefore only an unbound nearby interface, not evidence for a theorem or a transferable sublemma。定位。physical pp. 1--5, 11, 17, 60--70; unbound nearby formal-math vp-vnp/Statement.lean。全卷 70 页。后续条件。Obtain a revision/release digest binding this PDF to the formalization, replay Lean 4.33.1, and trace a selected declaration through both flat and contracting branches and the circuit-model transfer。
- 复核记录。2026-11-26T21:06:57+08:00。hold。dependency。
- 本次依据。History identifies the first primary VP artifact commit 918c8e2778aee18b0283dc5a33ed39ab3cd63a96, whose vp-vnp/paper.pdf blob is unchanged at 11b6c7e. The supplied Hexagon PDF is stamped `hexagon:2611.00954v1`, has the same title/author/page count, and was produced shortly after that commit, but is not byte-identical. MATLAB R2026b extracted-text comparison, after deleting the stamp and normalizing whitespace, is not equal; PDF math-glyph/order differences make that observation insufficient to prove either identity or a substantive manuscript change. Therefore the formal source remains an unverified nearby artifact for this exact supplied PDF。定位。physical pp.1--5, 11, 17, 60--70; Hexagon v1 stamp; formal-math commit 918c8e2 (first VP artifact), vp-vnp/paper.pdf。全卷 70 页。后续条件。Obtain an author-provided digest/release mapping Hexagon v1 to the formal-math VP revision, or perform a content-aware equation/page audit sufficient to bind them; only then run the Lean 4.33.1 build, PrintAxioms and comparator checks and audit the circuit/field semantics。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。The distinct stamped PDF has the same extracted text on all 70 physical pages after whitespace normalization and deletion of its exact p. 1 stamp. PDFium independently found the same ordered body glyphs on all pages, with box differences below 0.46 points. The Ryser formula span on p. 60 matches exactly after whitespace normalization. The exposure is limited to that independently verified identity。定位。Physical pp. 4 and 60 (Corollary L.3); completed 70-page text and glyph comparisons。全卷 70 页。后续条件。For the main circuit theorem, audit its field and circuit quantifiers and replay the pinned formal project. Preserve the two distinct PDF byte identities。
- 已采用构件。物理页 4, 60。Exact unweighted permanent identity and bounded coefficient replay, verified directly in this separate PDF. Main theorem and Lean replay have independent prerequisites. [方法说明](../../math-cycle-weighted-permanent/references/ryser-coefficient-cancellation.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-cycle-weighted-permanent@81947422cdbd19feb5e5d9d8b176c0cda3b1827182435d13857a751df79d1735。
- 处置依据。Published Hexagon 2611.00954v1 PDF hash matched the indexed source. Actual exact replay of `scripts/replay_ryser_coefficients.py` checked the unweighted Ryser expansion for n=1,2,3,4; at n=4, 24 permutation monomials survived from 256 row choices. Scope is only this bounded polynomial identity. It neither proves nor asserts VP is not equal to VNP, and it does not replay Lean.

### Place Value, Not Position: Length Generalisation Limits in Neural Modular Arithmetic

- 来源与本机版本。其他 GitHub 作者。作者公开稿。15 页。SHA-256 为 `6336ab87574a9fc2677ae40a8c2c206aa78737db592251f50eae2b1ad9f5b4eb`。 [发布入口](https://github.com/Amey-Thakur/SAIR-FOUNDATION-FOR-SCIENCE-AND-AI-RESEARCH/blob/main/papers/I-modular-arithmetic.pdf)
- 原文位置。I-modular-arithmetic.pdf, pp.1-12, §§4-9
- 局部构件。Controlled place-value versus position encoding experiment.
- 依赖。Author experimental manuscript; depends on specified implementation, dataset, one seed, and measurement protocol.
- 审阅状态。hold
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。This 15-page single-seed experimental comparison reports neural-model accuracy measurements rather than a general mathematical theorem or an exact reusable certificate; its place-value observation is not a new math-tool adoption.。定位。1, 2, 3, 11, 12, 13。全卷 15 页。后续条件。A separately specified, multi-seed reproducible experimental protocol would be needed for an empirical benchmark, not a mathematical skill.。

## 数学物理

### Hawking–Page at Weak Coupling

- 来源与本机版本。Anthropic 官方。Anthropic mathematical-physics preprint。42 页。SHA-256 为 `9ef46fdb93337018a044e743f6f664136e86d30675da917dc3e5742de5c90a52`。 [发布入口](https://hexagonmath.org/2611.00175v1)
- 原文位置。local PDF sha256=9ef46fdb93337018a044e743f6f664136e86d30675da917dc3e5742de5c90a52; pp. 1, 7–8, 20–21
- 局部构件。Official Anthropic mathematical-physics preprint. It reports the perturbative coefficient b=−1.48×10^−3 λ^2 and infers a first-order weak-coupling transition at leading 1/N and order λ^2.
- 依赖。The inference depends on the Hamiltonian/Coulomb-gauge multi-trace computation, counterterm analysis, numerical truncations and reported cross-checks. pp. 7–8 limit the scope and report a remaining diagram-class discrepancy; source code/numerical input were not rerun.
- 审阅状态。hold as an unrefereed preprint; numerical and analytic claims are not independently verified and are not a reusable mathematics-skill theorem.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The weak-coupling Hawking--Page calculation depends on a three-loop QFT renormalization and many external field-theory inputs. Its PDF's Hexagon v1 label is not arXiv:2611.00175, which belongs to an unrelated paper; no finite independently executable remainder/counterterm certificate is supplied.。定位。1, 5, 6, 22, 23, 24, 26, 27。全卷 42 页。后续条件。Canonical source/code for the three-loop calculation, fixed conventions, and a finite symbolic or interval-checked coefficient certificate.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The reported weak-coupling coefficient relies on a three-loop renormalized field-theory computation, fixed conventions and numerical truncations. The supplied PDF has no self-contained symbolic or interval certificate for a reusable mathematics tool.。定位。Physical pp. 1, 5--8 and 20--27 state the calculation, its scope, checks and remaining discrepancy.。全卷 42 页。后续条件。Canonical source and code, fixed gauge and counterterm conventions, and a finite symbolic or interval-checked coefficient certificate.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The reported quartic coefficient and phase-transition interpretation depend on a three-loop renormalized field-theory calculation with fixed gauge, counterterms and numerical truncations. The PDF records a remaining diagram-class discrepancy and contains no finite symbolic or interval certificate for the quoted coefficient。定位。Physical pp. 1, 5--8 and 20--27, phase criterion, perturbative computation, checks and stated discrepancy。全卷 42 页。后续条件。A computational component would require canonical source code, conventions and a replayable symbolic or interval certificate for the selected coefficient。

### The Spinless Modular Bootstrap

- 来源与本机版本。Anthropic 官方。Anthropic mathematical-physics preprint。131 页。SHA-256 为 `dcda16c21f6e14ab7bfb0ee483d57e2fc50bd6a97c98638dd5aea1e2dc18faec`。 [发布入口](https://hexagonmath.org/2611.00174v1)
- 原文位置。local PDF sha256=dcda16c21f6e14ab7bfb0ee483d57e2fc50bd6a97c98638dd5aea1e2dc18faec; pp. 1–5, 120–123
- 局部构件。Official Anthropic mathematical-physics preprint. It claims an exact large-c slope within its functional class and an explicit functional certified with interval arithmetic.
- 依赖。The conclusion is restricted to the defined class A-bar and uses potential-theoretic estimates plus computer-assisted interval bounds/Arb computations (pp. 120–123). Reported certificates, scripts, parameter ranges, and their execution were not independently checked.
- 审阅状态。hold; no general CFT conclusion or skill promotion beyond the stated functional class and unverified computational certificate.
- 复核记录。2026-11-26T18:11:16+08:00。hold。dependency。
- 本次依据。The 131-page modular-bootstrap preprint gives exact and computer-assisted claims, but it expressly notes an unverified external proof in its comparison route and supplies no runnable numerical certificate. Its Hexagon v1 label is not arXiv:2611.00174, an unrelated control paper.。定位。1, 3, 4, 5, 120, 121, 122, 123, 124, 125, 126。全卷 131 页。后续条件。Pinned code/data for the certified functional and interval bounds, plus rechecked external theorem inputs for any general duality/attainment tool.。
- 复核记录。2026-11-26T19:04:42+08:00。hold。dependency。
- 本次依据。The 131-page preprint limits its strongest result to a specified functional class and uses computer-assisted Arb interval bounds. Its exact functional, executable certificates and a checked dependency path for the external comparison input are not present locally.。定位。Physical pp. 1--5 define the claimed functional-class scope; pp. 120--126 describe the computer-assisted certificates and dependencies.。全卷 131 页。后续条件。Pinned source code and parameter data for the interval proof, together with a replay of the functional and a source-level audit of the external duality or attainment input.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The source gives an explicit functional-class statement and describes interval-certified constants, but its scripts, parameter data and the external comparison route required for the certificate are unavailable in the local PDF。定位。Physical pp. 1--5, functional class and large-c slope; pp. 120--126, certified constants, numerical methods and comparison dependencies。全卷 131 页。后续条件。Acquire the pinned Arb or source-code certificate and parameter data, replay it for one stated functional, and audit the external duality or attainment input before a bootstrap bound is callable。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。Theorem 2 is a separately stated analytic certification transfer: a genuinely feasible g in the defined class A-bar yields a gap bound. This usable conditional interface does not rely on the missing interval-attainment implementation。定位。physical pp. 5, 9, 13--14 (definitions and Theorem 2); pp. 50--56 (separate computer-assisted attainment context); pp. 120--123 (unreplayed interval table)。全卷 131 页。后续条件。For a concrete CFT bound, independently certify c>=40, all source admissibility conditions, g in A-bar, the global half-line sign, and strict vacuum sign. Pin/replay appendix-H data before claiming the paper's explicit attaining functional or slope。
- 已采用构件。物理页 5, 9, 13, 14, 50, 51, 52, 53, 54, 55, 56。If c>=40, g is in the paper's A-bar class, g(t)>=0 globally on [T,infinity), g_vac>0, and the spectrum has the source admissibility conditions, then conclude Delta_1<T+(c-1)/12. No explicit functional, slope, numerical constant, or grid-only sign test is adopted. [方法说明](../../math-modular-bootstrap-certification/references/anthropic-spinless-bootstrap-certification.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-statement-rechecked。math-modular-bootstrap-certification@a89ad2350f66dae5e7af958ec60c27ca1d8cf4c9e97ba8fa13ebc27177e66142。
- 处置依据。Published Hexagon 2611.00174v1 PDF hash matched the indexed source. No installed finite replay exists for the functional-class transfer. Actual source reading was limited to physical pp. 5, 9, 13--14 and 50--56: these state Theorem 2 conditionally for c>=40, g in A-bar, global g(t)>=0 for t>=T, g_vac>0, and an admissible spectrum. This is a source-statement record only; it does not certify an explicit functional, interval bounds, constants, or attainment claim.
