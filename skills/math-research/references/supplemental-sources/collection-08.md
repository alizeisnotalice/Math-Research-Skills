# 近期原稿与常数专题的补充文献

[回到索引](README.md)。

## A01 · VP ≠ VNP over Every Field

- 原件。Claude manuscript; abstract says Lean formalization, but the formal artifact was not inspected。PDF 物理页 1, 2。SHA-256 882f5eefb1e067cc8c99ddfe660c10d1d67f9fcee7b69364bd0bab06c0c1f97c。
- arithmetic-circuit lower bounds。Abstract; Theorem 1.1 (physical p.2)。在任意特征下对 Hamiltonian-cycle 多项式、且特征非二时对 permanent，声称算术电路规模具有 m^{c(log m)^{1/3}} 下界；这是算术而非布尔电路结论。
- 条件或证据待查。全域下界证明及所称 Lean 工件均未逐项审计。 仅核对题名、摘要和主定理陈述；未核对证明、代码库、形式化范围或与现有工具的可迁移性。
- 第五批定向筛选。unresolved。The asserted VP != VNP result is said to be Lean-formalized, but no Lean project, commit, theorem name, or dependency manifest is included in the raw paper; the primary proof dependency is therefore unavailable. 后续条件。Acquire the Lean repository/commit and build instructions, reproduce the theorem, and isolate any standalone finite algebraic lemma.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The source names its main Lean theorem and Mathlib revision, but the bundled text itself says the printed Lean file contains definitions only and records divergences from the prose route. Without the associated project and a replayed build, the claimed general circuit lower bound cannot yield a standalone verified component.。定位。1, 2, 66, 70。全卷 70 页。后续条件。The canonical Lean release/revision, reproducible build log, and a selected finite circuit lemma with an explicit input/output contract.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The 70-page Claude manuscript states an arithmetic-circuit lower bound and describes a Lean claim, but its own appendix says the supplied Lean material is definitions-only and differs from the prose route. No project revision, theorem declaration, dependency manifest, or reproducible build accompanies the local PDF。定位。Physical pp. 1--2, Theorem 1.1; pp. 66 and 70, Lean appendix and divergence discussion。全卷 70 页。后续条件。A public pinned Lean project with build instructions, followed by a replay and a statement-to-prose audit of a selected circuit lemma。
- 复核记录。2026-11-26T20:08:24+08:00。candidate。dependency。
- 本次依据。The local 70-page manuscript identifies a public Lean source, a Lean 4.33.1 toolchain, a pinned Mathlib revision, build commands, and the intended axiom report (physical pp.11,66). A current sparse checkout contains a manifest and proof source, but the paper URL is a mutable main-branch path rather than a release commit; Lean/lake is not installed locally, so neither the pinned build nor the source-to-PDF statement correspondence has been replayed。定位。Potential formal-artifact audit only; no circuit lower-bound adoption。全卷 70 页。后续条件。Pin a repository commit/archive corresponding to this PDF, provision Lean 4.33.1 and the declared Mathlib cache in an isolated project directory, run lake build and PrintAxioms, then audit MainTheorem against the PDF's exact arithmetic-circuit model。
- 复核记录。2026-11-26T20:37:23+08:00。candidate。dependency。
- 本次依据。The source/artifact binding is now verified: this local PDF is byte-identical (SHA-256 882f5...c1f97c) to vp-vnp/paper.pdf in public formal-math commit 11b6c7e3c927df2658f513b6b68ea7f8929c62c5. That commit pins Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 and contains Statement.lean, Solution.lean, the proof files and PrintAxioms entrypoint. This identifies a bona fide formal-proof interface, but no Lean 4.33.1 build or axiom log has been run in this review, so it is not evidence that the claimed arithmetic-circuit lower bound is kernel-checked here。定位。Pinned formal proof interface: vp-vnp/Statement.lean, Solution.mainTheorem, and scripts/PrintAxioms.lean; no theorem adoption before replay。全卷 70 页。后续条件。In an isolated project environment matching Lean 4.33.1, fetch the declared Mathlib cache, run lake build and lake env lean scripts/PrintAxioms.lean, preserve the logs, then audit Solution.mainTheorem against the PDF's circuit and field quantifiers。
- 复核记录。2026-11-26T21:06:57+08:00。candidate。dependency。
- 本次依据。This 70-page supplied PDF is byte-identical to formal-math `vp-vnp/paper.pdf` at public commit 11b6c7e3c927df2658f513b6b68ea7f8929c62c5. The project pins Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474, and its comparator names Solution.mainTheorem, mainTheoremApprox, separation, separationClosure, and permanent_over_real. This is source binding plus a static interface only, not a local Lean build, comparator run, axiom log, or semantic audit of the circuit model。定位。physical pp. 11 and 66--70; formal-math@11b6c7e: vp-vnp/Statement.lean, Solution.lean, comparator.json, scripts/PrintAxioms.lean。全卷 70 页。后续条件。In an isolated Lean 4.33.1 environment, run `lake exe cache get`, `lake build`, `lake env lean scripts/PrintAxioms.lean`, and the documented comparator check; retain logs and then compare the exact circuit/field quantifiers of Solution.mainTheorem with the paper。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。The byte-bound formal-math PDF uses Ryser in the permanent construction. Independently proved the generating coefficient cancellation over a commutative ring and replayed exact expansions for sizes 1 through 4. The 4 by 4 case has 256 enumerated row choices and 24 surviving monomials。定位。Physical p. 4 and p. 60 (Corollary L.3); Paper/Ryser.lean at fixed revision。全卷 70 页。后续条件。For a circuit separation, independently audit the exact field, reduction, model and quantifiers and the full Lean source. The finite identity gives no complexity lower bound。
- 已采用构件。物理页 4, 60。Exact unweighted permanent identity and bounded independent integer coefficient replay. Circuit separation and VNP complexity transfers need separate steps. [方法说明](../../../math-cycle-weighted-permanent/references/ryser-coefficient-cancellation.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-cycle-weighted-permanent@81947422cdbd19feb5e5d9d8b176c0cda3b1827182435d13857a751df79d1735。
- 处置依据。已重算 SHA-256（1,023,554 bytes）一致；Claude 原稿物理页 4、60 实际读到 Ryser 的有限 permanent 展开及其 (−1)^m∏(1−2e_j) 写法。以独立整数系数消去重放 n=1..4；n=4 穷举 256 个行选择，恰存活 24 个置换项。未复核 VP≠VNP 主证明或 Lean 声称。

## A03 · A 2^o(n) Time Algorithm for 3-SAT

- 原件。Claude manuscript dated 2026-10-26; Lean 4 formalization claim uninspected。PDF 物理页 1, 2。SHA-256 7af518b09342c967ea371c74b8989806684c5d02aabe5763ca08554aff5025a0。
- exact exponential algorithms。Abstract; Theorem 1 (physical p.1)。声称对 k-CNF 计数给出 2^{o(n)} 确定性算法，因此按文中定义否定 ETH；对象是输入变量数与子句数均须跟踪的计数问题。
- 条件或证据待查。算法递归、运行时间常数及 Lean 形式化工件未审计。 不能由摘要或定理页确认 ETH 反例；未形成可调用数学工具。
- 第五批定向筛选。unresolved。The asserted subexponential #3-SAT algorithm is said to be Lean-formalized, but no formal artifact or executable recurrence/cost certificate is included in the raw source for independent dependency checking. 后续条件。Acquire the Lean project/commit and exact algorithm specification; reproduce its asymptotic and finite-cost bounds before considering adoption.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The paper gives an asserted #3-SAT rate, but its Lean appendix describes a definitions-only file and explicitly leaves encoding and machine-simulation steps outside the formal proof. The recursion and a complete finite cost certificate are not supplied as an executable artifact.。定位。1, 2, 40, 44。全卷 49 页。后续条件。Pinned source of the algorithm and Lean proof, plus a finite recurrence/cost verifier that covers the text-to-machine encoding bridge.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The 49-page manuscript asserts a subexponential #3-SAT algorithm but the Lean appendix formalizes definitions while leaving the encoding and machine-simulation bridge outside the claimed proof. The actual recursion and finite cost certificate are unavailable as an executable or formal artifact。定位。Physical pp. 1--2, Theorem 1; pp. 40 and 44, Lean appendix and excluded steps。全卷 49 页。后续条件。A pinned algorithm and Lean source, a successful build, and a finite recurrence-cost checker covering formula encoding and the machine model。
- 复核记录。2026-11-26T20:08:24+08:00。candidate。dependency。
- 本次依据。The local 49-page manuscript points to a public Lean project whose current source has a pinned Lean/Mathlib manifest, MainResults, proof index, and stated build/axiom commands. The project has not been built locally because no Lean/lake toolchain is available, and the PDF itself links a mutable branch rather than a revision; source availability alone is not a replay of the #3-SAT algorithm or its claimed rate。定位。Potential formal-artifact audit only; no ETH or #3-SAT conclusion adoption。全卷 49 页。后续条件。Pin the PDF-matching project revision, build with its Lean 4.33.1/Mathlib environment in isolation, retain build and axiom logs, then separately compare the formal Turing-machine/formula encoding and asymptotic statement to the manuscript。
- 复核记录。2026-11-26T20:37:23+08:00。candidate。dependency。
- 本次依据。The source/artifact binding is now verified: this local PDF is byte-identical (SHA-256 7af518...025a0) to eth/paper.pdf in public formal-math commit 11b6c7e3c927df2658f513b6b68ea7f8929c62c5. The bound project pins Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474, and supplies MainResults.lean, proof/PaperIndex.lean, Solution.lean and scripts/PrintAxioms.lean. The project is a specific proof interface, but source availability and a matching PDF are not a completed kernel replay or a verification of its machine/formula encoding。定位。Pinned formal proof interface: eth/MainResults.lean, proof/PaperIndex.lean, Solution.lean, and scripts/PrintAxioms.lean; no ETH or #3-SAT adoption before replay。全卷 49 页。后续条件。In an isolated Lean 4.33.1 environment run lake build and the axiom script, retain exact logs, then compare MainResults.mainTheorem and the indexed formal route with the manuscript's k-CNF model, variable/clauses parameters, and asymptotic rate。
- 复核记录。2026-11-26T21:06:57+08:00。candidate。dependency。
- 本次依据。This 49-page supplied PDF is byte-identical to formal-math `eth/paper.pdf` at public commit 11b6c7e3c927df2658f513b6b68ea7f8929c62c5. The project pins Lean 4.33.1 and Mathlib 0df444a360eaa60ab8c11dca51a86af692955474; comparator.json names MainResults.ethIsFalse and MainResults.mainTheorem. The interface itself warns that the usual formula/RAM translation facts are not Lean statements or proofs. No local Lean build, comparator/nanoda replay, or semantic bridge audit was done here。定位。physical pp. 40--44; formal-math@11b6c7e: eth/MainResults.lean, Solution.lean, proof/PaperIndex.lean, comparator.json, scripts/PrintAxioms.lean。全卷 49 页。后续条件。In an isolated Lean 4.33.1 environment, run the documented cache/build/PrintAxioms/comparator commands and preserve outputs; separately audit MainResults.lean's restricted k-CNF encoding, Turing-machine cost model, and the prose-to-Lean translation boundary before any ETH/#3-SAT use。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。The formal-math paper is byte-bound to this copy. The three-bit sign identity was independently replayed in MATLAB: 4096 cases, 512 same-XOR, 64 diagonal, 448 cancellations and no failure。定位。Physical p. 9 (12), pp. 16–17 (28)–(31), Eight.Signs。全卷 49 页。后续条件。Audit the general factorization, the recursion and cost model, and the paper-to-formal bridge. Check the exact Lean 4.33.1 proof and axioms before relying on larger results。
- 已采用构件。物理页 9, 16, 17。Three-bit eight-square signs only. General factorization, recursion and all ETH/SAT complexity conclusions need separate verification. [方法说明](../../../math-discrete-proof-transfer/references/eight-square-sign-rule.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-discrete-proof-transfer@e12f9f0f438ea0f7891d4f624a1b6c7ced84891b0dea6c8ee38589f14a9b1a29。
- 处置依据。已重算 SHA-256（900,337 bytes）一致；Claude 原稿物理页 16--17 实际读到三比特八平方符号 σ、R+C=2[x=v][y=u]。MATLAB 穷举 8^4=4096：support=512、diagonal=64、cancellation=448、failures=0。该回放仅证实有限符号恒等式，不复核 #3-SAT/ETH 主张或 Lean 项目。

## A09 · Discovering state-of-the-art quantum circuits with large language models

- 原件。arXiv:2610.22367。PDF 物理页 1, 29, 46。SHA-256 3607f457c3349db74e10b131abadef23a4a2dea0fefa0cf6ac6d0ed9f37fdfd9。
- quantum-circuit search。Abstract; Appendix A Proposition A.2; conclusion/appendix endpoint。研究以 LLM 提议和进化搜索量子电路，附录含特定模块算术规则；可见内容是面向实验基准的电路搜索，而非一般数学证明工具。
- 归档定位。电路评测、搜索实现与量子模型前提未复核。 未审计实验数据或把附录规则外推为通用量子算法。
- 第六批定向筛选。adjacent。The verified preprint is an empirical LLM-plus-evolutionary quantum-circuit search framework. Its Appendix A decoder rule is architecture-specific and not a general mathematical tool. 定位。Abstract p.1; reversible walk/decoder discussion p.29; Theorem A.6 equation (A11) p.46.。全卷 46 页。 后续条件。A reusable component would require a declared circuit-state representation, gate semantics, and independent evaluator contract.

- 复核记录。2026-12-01T11:03:19+08:00。adjacent。context。
- 复核处置。2026-12-01T11:03:19+08:00。adjacent-reviewed。-。
- 处置依据。The LLM-plus-evolutionary circuit search and architecture-specific appendix decoder rule are empirical quantum-computing material, outside the mathematical tool routes.。版本 OpenAI, arXiv:2610.22367 (2026).。页码或卷页 46。 [主来源](https://arxiv.org/abs/2610.22367)

## A21 · Worse Together: How Performance Breaks Down in Multi-User Multi-Agent Teams

- 原件。arXiv:2610.00583, preprint under review。PDF 物理页 1, 9。SHA-256 d57efb1e2019b8ffbe2a19cddc0c50e927b8dc66421150ec53f0654fc791ff7e。
- multi-agent empirical evaluation。Abstract; Conclusion (physical p.9)。在四类共享资源环境和多模型实验中比较单协调者与分用户代理，报告多代理协作可出现性能下降。
- 归档定位。结论依赖所列场景、提示和评价协议，未复现实验。 经验性 AI 协作研究，不是数学工具构件。
- 第六批定向筛选。citation。This under-review empirical multi-agent study reports scenario-dependent coordination failures, not a transferable mathematical proof or computation primitive. 定位。Abstract and experimental setting p.1; safety/implications discussion p.9.。全卷 63 页。 后续条件。Reproduction would require the 77 scenario prompts, model versions, evaluation protocol, and raw episode data.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。Version and cited scope checked. This empirical multi-agent evaluation depends on its scenarios, prompts, model versions, and assessment protocol and supplies no mathematical proof component.。版本 Archived arXiv:2610.00583, under review. 63 physical pages.。页码或卷页 63。 [主来源](https://arxiv.org/abs/2610.00583)

## A25 · Lowered crossover points of Anthropic's subexponential 3-SAT algorithm

- 原件。arXiv:2610.41622。PDF 物理页 1, 2。SHA-256 48b490c8412fe8b8724b8ee607135f0781417ba99376b2932e56443d640bc4ad。
- 3-SAT asymptotic crossover analysis。Abstract and introductory main-result paragraph (physical p.1)。对所称 Anthropic #3-SAT 递归的显式常数和分组参数作交叉点估计，声称降低若干渐近界的实际交叉规模。
- 条件或证据待查。关键递归及 2^{o(n)} 基础结果依赖 A03，且各常数推导未逐页复核。 不能将数值交叉点或 ETH 结论当作已核验的算法证书。
- 第五批定向筛选。unresolved。Its crossover estimates explicitly depend on the unverified A03 recursion and its proved constants; without that upstream formal/executable artifact the claimed numerical crossover interface has no checked dependency chain. 后续条件。First resolve A03 with its Lean/executable proof artifacts, then obtain the integer tables and recurrence inputs used for this crossover calculation.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The local arXiv:2610.41622v1 manuscript's crossover calculations and Signed Network Sums analysis explicitly build on the unclosed Anthropic #3-SAT recursion. Although scripts are linked by the record, neither the upstream proof artifact nor the claimed integer tables/schedules are in this assigned bundle.。定位。1, 2, 3, 4, 54, 55, 56。全卷 56 页。后续条件。First close the upstream #3-SAT recurrence; then pin and run the cited scripts with all schedule and integer-table inputs.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The crossover estimates explicitly require the unclosed #3-SAT recurrence from A03 and further schedule and integer-table inputs. The local v1 PDF gives neither a verified upstream proof artifact nor complete replay inputs。定位。Physical pp. 1--4 and 54--56, stated dependence and computational appendices。全卷 56 页。后续条件。Close A03 first, then pin and run the cited scripts with every schedule and integer-table input。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。The local arXiv:2610.41622v1 PDF links a public MIT-licensed script repository. A shallow checkout observed at commit 7b5611921a0467fd0a1662254174b5a275a558b2 includes dependency instructions and recorded outputs. Two bounded replays succeeded: r122b_expansion.py at lambda=3 for two positive seeds and two negative controls exactly matched the corresponding four recorded lines; r123_chr_check.py completed its stated finite/exact-range checks. These are source-code executions for the repository's model, not validation of the unbuilt upstream Anthropic #3-SAT proof or a general ETH result。定位。math-computational-claim-replay。全卷 56 页。后续条件。For a paper-version certificate, obtain a repository tag/commit fixed by the paper and independently validate the model assumptions, imported literature bounds, schedule inputs, and the upstream #3-SAT recursion before using any crossover conclusion。
- 已采用构件。物理页 1, 50, 54, 55, 56。Records only the observed repository commit and two bounded executions; it does not validate the paper-version source, imported assumptions, the upstream #3-SAT algorithm, or ETH-related claims. [方法说明](../../../math-tool-router/references/a25-crossover-replay.md)。

## A26 · A Mathematical Theory of the Jacobian Lens

- 原件。arXiv:2610.31955 preprint。PDF 物理页 1, 3, 4。SHA-256 89454dc3ee81ba4a6e354eee08eec603dc8fad86f953b0f4ce8d112b92203d90。
- dynamical-systems analysis of neural representations。Abstract; Sections 1–2 and displayed bound (8) (physical pp.1,3–4)。把 transformer 深度与 token 位移下的 Jacobian 平均联系到有限时间/对流 Lyapunov 模态；在上下文残差重叠受控等假设下，平均抑制不相干方向。
- 条件或证据待查。结论取决于文中 Jacobian 分解、独立上下文重叠界及前序 J-lens 定义；均未完整审计。 只核对局部数学叙述，未验证模型实验或把该不等式移用于其他网络。
- 第五批定向筛选。unresolved。The J-lens paper is model- and data-dependent. This screen found no standalone finite mathematical interface whose hypotheses can be checked without the cited architecture, trained models, and empirical setup. 后续条件。Provide the precise J-lens definition, model checkpoints/data, and a bounded theorem with all dynamical assumptions isolated.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The local 27-page Jacobian-Lens preprint states a conditional suppression inequality for independent contexts and bounded modal scales, not a generic finite operator certificate. Moreover, arXiv now lists v2 while this local source has no matching current-version identifier, so its scope cannot be promoted from the checked local text.。定位。1, 3, 4。全卷 27 页。后续条件。A pinned version, precise J-lens/Jacobian inputs, and a reproducible finite model/checkpoint dataset that verifies the stated coherence assumptions.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The local Jacobian-Lens preprint gives a model-dependent conditional suppression analysis. It requires the architecture, trained checkpoints, context model, and coherence hypotheses, and its local version lacks a corresponding pinned current version for a transferable mathematical interface。定位。Physical pp. 1, 3--4, abstract, definitions, and suppression inequality。全卷 27 页。后续条件。A pinned paper version, exact J-lens inputs, and reproducible model and data evidence for each stated coherence premise。

## A27 · Hilbert Series in Four Variables and Linear Factors of High Multiplicity

- 原件。arXiv:2608.24797v4。PDF 物理页 1, 2。SHA-256 cb6b597a08a65e5bd5f433f32d6dcea41b00cc19a48590a8abbe8db1d04d4498。
- commutative algebra and Hilbert series。Abstract; Theorem 1.1 and Corollary 1.2 (physical p.2)。在特征零四元多项式环中，定理对一般 quintic 或 septic 形式的任意个数给出 Fröberg 预测 Hilbert 级数；另给出高重线性因子情形的阻碍。
- 条件或证据待查。一般位置、逆系统和文中 exact certificates 的证明/计算输入未复核。 仅核对主陈述；未验证证书，不能推广到其他次数、变量数或正特征。
- 第五批定向筛选。adopt。The paper proves an elementary modular-rank-to-characteristic-zero transfer and specifies endpoint propagation; the full quintic/septic result relies on ancillary certificate files not present here, so adoption is restricted to the proved transfer interface. 后续条件。For full Hilbert-series claims, acquire and run the named quintic/septic verifier sources and certificate JSON, then verify their reported maximal minors.
- 已采用方法。物理页 2, 3, 4, 5, 6, 7。A nonzero maximal minor after integral specialization modulo a prime certifies the corresponding characteristic-zero rank locus; endpoint injectivity/surjectivity propagates under the stated multiplication-map hypotheses. [方法说明](../../../math-l17-filtered-linear-algebra-certificates/references/wave5-c08-01-modular-rank-transfer.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l17-filtered-linear-algebra-certificates@98e41a3427305f2b2aa464ac453acab0f2374281b3460167dc18f54aeac901a9。
- 处置依据。本地 SHA-256 与索引一致；arXiv:2608.24797v4。实际读取物理 pp.2--5：Lemma 2.1 证明整系数专门化的非零模 p minor 推出 characteristic-zero 非空 rank locus；p.4--5 的 endpoint 表和 Proposition 3.1 列出具体模 2/101/1009 秩证书。组件仅采“给定精确形式、素数、minor 和基序”的有限 modular-rank-to-char-0 转移，未声称本地拥有或复跑论文 quintic/septic 附属证书。

## A28 · Formalizing inverse problems in the age of AI: possibilities, pitfalls, and an invitation

- 原件。arXiv:2611.06962v1, work in progress。PDF 物理页 1, 2。SHA-256 23946706504bf7f0252e619a8f4fbee9d92746177c7775f3f4ea3ba126d0f13a。
- formalized inverse problems。Abstract; introduction (physical pp.1–2)。介绍 AutoIP 的 Lean 4 正则化理论库，并强调形式证明只认证已编码陈述，仍须核对自然语言命题与假设是否一致。
- 条件或证据待查。库覆盖度、接口和每项形式化定理均未检查。 可作形式化审阅流程线索；不把工作进行中的库视为已安装或已验证工具。
- 第五批定向筛选。hold。arXiv:2611.06962v1 calls AutoIP work in progress. The overview correctly limits formal certification to statements actually encoded, but it supplies no stable repository revision or checked theorem interface to distill. 定位。physical pp. 1-2; 13-page PDF 后续条件。Pin a public Lean repository revision, identify a theorem with its exact types and hypotheses, and compile it before creating a formalization route.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The current arXiv v1 overview correctly says that Lean certifies only the statement actually encoded, but it is explicitly work in progress and supplies no pinned AutoIP repository revision or theorem-level interface to inspect and compile.。定位。1, 2。全卷 13 页。后续条件。Public repository revision, exact theorem declarations and dependencies, followed by a successful Lean build and statement-to-prose audit.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。This work-in-progress overview correctly distinguishes formal statements from their natural-language intent but supplies no pinned AutoIP repository revision, theorem declaration, or buildable interface. It is useful as formalization-review context only。定位。Physical pp. 1--2, abstract and review workflow; 13-page PDF。全卷 13 页。后续条件。A public repository revision, theorem declarations and dependencies, a successful build, and a statement-to-prose audit。

## G13 · Applications of a theorem by A. B. Shidlovski

- 原件。public-source copy per inventory; scanned PDF has no extractable text。PDF 物理页 1。SHA-256 0e39a6cbb76c8357b7ffe6eb4a5ec6765aa19cf0f2eb567a88a9c69470ae70c0。
- E-functions and Shidlovskii theory。physical p.1 image-only; no machine-readable theorem locator。库存题名表明主题为 Shidlovskii 定理的应用，但该副本 25 页均无可提取文本，未能从原页确认作者、版本或命题。
- 条件或证据待查。不可读的源文本阻断对所用 E-函数假设和外部定理的审计。 需人工视觉定位或可检索版本后再提取；当前不得采用任何数学结论。
- 第五批定向筛选。hold。Mahler's 1968 Proceedings of the Royal Society paper is formally published (DOI 10.1098/rspa.1968.0111), but this local 25-page scan is image-only and no theorem or hypothesis could be verified from the actual copy. 定位。physical p. 1 (image-only); 25-page PDF 后续条件。Acquire searchable authoritative text or manually transcribe and verify the specific Shidlovskii application before use.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The supplied 25-page copy is image-only: actual p.1 has no extractable theorem text. Publication metadata alone cannot identify the statement, hypotheses, or which Shidlovskii application would be usable.。定位。1。全卷 25 页。后续条件。Searchable authoritative text or a checked manual transcription of the selected theorem and all E-function hypotheses.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The local 25-page scan is image-only. Bibliographic metadata identifies Mahler's published 1968 article and its Bessel-derivative E-function theme, but the actual local copy has no searchable theorem text or verified hypotheses. It remains a citation rather than a callable component。定位。Local physical p. 1 and all 25 image-only pages. Publication identity checked as Proceedings of the Royal Society A 305 (1968), 149--173, DOI 10.1098/rspa.1968.0111。全卷 25 页。后续条件。A searchable authoritative text or a manual transcription of a chosen theorem together with all E-function and differential-system hypotheses。

## G18 · How can we escape Thomae's relations?

- 原件。arXiv:math/0502276v1 (2005-02-13)。PDF 物理页 1, 2。SHA-256 70e270a25ad4a8fbf71614c9712773d6ca7d358530285d4a5aa28bd100721597。
- hypergeometric transformations and zeta linear forms。Abstract; Theorems 1–2 (physical p.2)。给出两族超几何 3F2(1) 关系以解释超出 120 个 Thomae 关系的例子；定理有参数非极点与实部收敛条件。
- 既有方法覆盖。与整系数线性形式/γ 判据的实际嵌入未由本文两页核完。 现有 γ 工具已保留 Thomae 变换的条件性接口；本次未审计全文证明或断言新的 γ 无理性结论。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:34:22+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The source proves hypergeometric 3F2 transformation and contiguous-relation families beyond Thomae relations. It does not give a matched gamma integral family, an arithmetic denominator bound, or a nonzero shrinking linear form.。版本 Krattenthaler and Rivoal, arXiv:math/0502276v1 (2005), 26 pages. No final version was used for a dependency.。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The source proves hypergeometric 3F2 transformations and contiguous-relation families. The Gregory additions supply no matched gamma integral, arithmetic denominator bound, or nonzero shrinking linear form, so this remains scoped context.。版本 Krattenthaler and Rivoal, arXiv:math/0502276v1 (2005), 26 pages. No final version was used for a dependency.。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:16:52+08:00。scoped-context-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The source proves hypergeometric 3F2 transformations and contiguous-relation families. The Gregory additions supply no matched gamma integral, arithmetic denominator bound, or nonzero shrinking linear form, so this remains scoped context. Wave 36 route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Krattenthaler and Rivoal, arXiv:math/0502276v1 (2005), 26 pages. No final version was used for a dependency.。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:40:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。The source proves hypergeometric 3F2 transformations and contiguous-relation families. The Gregory additions supply no matched gamma integral, arithmetic denominator bound, or nonzero shrinking linear form, so this remains scoped context. Wave 37 current-route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Krattenthaler and Rivoal, arXiv:math/0502276v1 (2005), 26 pages. No final version was used for a dependency.。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Reread Theorems 1–2. The hypergeometric 3F2 transformations still lack a matched gamma integral family, arithmetic denominator bound, and nonzero shrinking form. The current finite compiler is not such a family.。版本 Krattenthaler–Rivoal, arXiv:math/0502276v1 (2005).。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 26-page extent were recomputed. The hypergeometric 3F2 transformations still lack a matched gamma-integral family, arithmetic denominator bound, and nonzero shrinking form for the current finite compiler.。版本 Krattenthaler and Rivoal, arXiv:math/0502276v1 (2005), archived 26-page preprint.。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:01:01+08:00。scoped-context-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Rehashed the 26-page preprint and reread Theorems 1–2. Its hypergeometric 3F2 transformations still lack a matched gamma integral family, arithmetic denominator bound, and nonzero shrinking linear form. The exact finite prime-power detector is not such a family, so the context-only route is unchanged.。版本 Krattenthaler and Rivoal, arXiv:math/0502276v1 (2005), 26-page preprint.。页码或卷页 26。 [主来源](https://arxiv.org/abs/math/0502276)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:19:17+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:12:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:28:51+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:49:26+08:00。scoped-context-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:09:15+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:23:47+08:00。scoped-context-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:55:42+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T15:28:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:05:31+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:29:23+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:47:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:09:43+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:34:30+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:55:33+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:29:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:53:03+08:00。scoped-context-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:25:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:45:39+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。context。
- 复核处置。2026-12-01T20:02:50+08:00。scoped-context-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。context。
- 复核处置。2026-12-02T13:53:41+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:07:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:25:20+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。scoped-reference。context。
- 复核处置。2026-12-02T15:30:32+08:00。scoped-context-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:30:27+08:00。scoped-context-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:54:29+08:00。scoped-context-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T17:21:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。context。
- 复核处置。2026-12-02T18:08:08+08:00。scoped-context-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T19:04:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## G20 · Automatic Discovery of Irrationality Proofs and Irrationality Measures

- 原件。arXiv:1912.10381v1 (2019-12-22)。PDF 物理页 1, 2。SHA-256 7f21845a06486d86b662bb7c6df5c234380b14c8af69290028e2448615db12b4。
- symbolic experimental irrationality search。Abstract/package list (physical p.1); introductory workflow (p.2)。以 Maple 包自动产生若干积分或对数常数的候选小线性形式，并区分可完全自动化的例子与仍需人工证明的步骤。
- 构件候选。每个包的正确性、整数性、误差界和非零性均须按具体常数另审，本文概述不构成通用证明。 候选是“搜索与审计分离”的工作流，不部署脚本、不采纳任一自动发现结论。
- 相关入口。[math-tool-router](../../../math-tool-router/SKILL.md)。
- 第五批定向筛选。unresolved。The PDF identifies its concrete automatic outputs as external Maple packages; those packages and their generated certificates are not in the assigned raw bundle, so the claimed automated proof/measure dependencies cannot be checked here. 后续条件。Acquire the cited ALLADI/GAT/BEUKERS/SALIKHOV package sources and representative output certificates; then screen their exact recurrences and integrality bounds.
- 复核记录。2026-11-26T18:35:59+08:00。citation。citation。
- 本次依据。This is the arXiv v1 text with a 2021 journal reference. It explicitly presents four external Maple packages and distinguishes automatic discovery from proof completion; those packages and their generated integrality, error, and nonvanishing certificates are absent here.。定位。1, 2。全卷 10 页。后续条件。Acquire pinned ALLADI/GAT/BEUKERS/SALIKHOV sources and concrete outputs before screening any constant-specific certificate.。

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-tool-router@27237436ef91c58ee599acd83e539dcf4663a77d31d7ed74f5d4f9de38ee038a。
- 处置依据。Version and experimental-search workflow scope checked. The cited external packages and generated certificates are absent, so no automated irrationality claim is adopted.。版本 Kauers and Koutschan, arXiv:1912.10381v1 (2019-12-22), 10 physical PDF pages.。页码或卷页 10。 [主来源](https://arxiv.org/abs/1912.10381v1)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-tool-router@43ec5d6df39be6d04ca650c8ea35ccf8d4242a6f52a9f7e3ebe65f726b40f1d5。
- 处置依据。Version and experimental-search workflow scope checked. The cited external packages and generated certificates are absent, so no automated irrationality claim is adopted. Wave 39 refresh independently rehashed the archive file and checked the current exact skill scope: Current tool router cites no generated certificate or external package result from this experimental-search paper.。版本 Kauers and Koutschan, arXiv:1912.10381v1 (2019-12-22), 10 physical PDF pages.。页码或卷页 10。 [主来源](https://arxiv.org/abs/1912.10381v1)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-tool-router@d65abad75a48e0e30f8a28a77be699991162f8b4f33de79f9fccfae054c2c1c7。
- 处置依据。An experimental Maple workflow for candidate irrationality proofs. each constant still needs independent integrality, error, and nonvanishing proofs, and no automated conclusion is adopted by the router.。版本 Dougherty-Bliss and Zeilberger, arXiv:1912.10381v1 (2019).。页码或卷页 10。 [主来源](https://arxiv.org/abs/1912.10381)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-tool-router@1f081c8f8ced0372065b2bbd31eb3ebb6cc3e0fa3e4e5e9c2a729ab9a458847c。
- 处置依据。原有工具入口及参数范围保留，核对新增选择与旧用途相容。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T12:45:10+08:00。citation。citation。
- 复核处置。2026-12-01T12:45:10+08:00。citation-only。math-tool-router@67a22a698a76eb61d04d930054f6fc8b7024db2d61b06733c8c56edc7f188fa1。
- 处置依据。原有工具入口及参数范围保留，核对新增选择与旧用途相容。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-tool-router@7911d8e042860571b3a465c0bbafa6cdb204a05a0751445f1893382ee7884b99。
- 处置依据。按任务层级收束两项专题的分流，既有工具通过专题入口继续可用。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-tool-router@dcbe251ca74dff6325088fec7ec98d572ba4929e63c4cae1f66600fefdcccf41。
- 处置依据。既有调用保留，补充正矩、整数尾界与球族刺穿的新选路。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-tool-router@20d01340d726a1a5db978c550c2e648fc24b81b97914681cd293b0d9ee71792a。
- 处置依据。既有调用保留，新增小直径、Gregory 余项与有理赋值比较的决策。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-tool-router@08de4b9560e695862d7f31e0fd4657e1a402d5de71f0a93c043d7ac029400d9e。
- 处置依据。保留原有调用，新增素数单元和有限原子上界的选路。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-tool-router@86efe638a2f41982b53f29ae126e8764854510ac9da88c16818df09953d3ff41。
- 处置依据。保留原有调用，加入普通调和算术和结构支撑分流。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-tool-router@0b4ed2e13c9c0f3506b9cc4a7c5d22e0e6f0bd7e51b144f329f452bc106a8ffb。
- 处置依据。保留原有调用，加入逆矩保持和完整见证并集分流。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-tool-router@628f57367d82ea4bf8a3fb2d82f2a86446b36c66decea7016d9d109896a6d85a。
- 处置依据。接入两条主题的新选择行，并强化 γ 的精确输出条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-tool-router@bb814055bf87463fa00aae03cf547ac365eaca16002cfbe934983b23de7d03f4。
- 处置依据。补入正余项及热近峰路由，原有技能调用和适用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-tool-router@fa86be50d8e15a2266c5808f85bf6c48a82d40808014d5a8891b9c9d0df54b26。
- 处置依据。加入中点消对数和临界点阵入口，原有技能调用和适用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-tool-router@06e3f616ce493940edb8a92abf6df6f1635f65898eac7627d0762c1e90f41e85。
- 处置依据。加入纯有理 Todd 区间和加权格点入口，原有技能调用和适用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-tool-router@30b778b20460637b484ab4bab44d68fb992aafecafbd293d2d5d78f7e9832df2。
- 处置依据。加入分母消元、奇偶位和任意权重积支撑，原有技能调用和适用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-tool-router@99c0a83ba93f6a23746fa4e3845becddbebfa0af85b67c478e50fe1e715b5493。
- 处置依据。加入相邻短移位、小团簇及来源打包，保留既有路由及适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-tool-router@bfd5ddf4d990cf2a60f0c16545d2dee15e129a997b5f2d8ca9c170a8f8fd840a。
- 处置依据。加入调和分母轮廓与正余维尺度运输，保留既有路由及适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-tool-router@b0b4c7411ca10423b598f8f93a1fabb0f4c3f40a93d861db3d2ef4ce81b2f7e4。
- 处置依据。接入精确有限子集和，已有专题与运行工具按原条件调用。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-tool-router@2b5751ae98d79f75c6460df3311bc51f9b2c49b71288f63abd471009dd4bf02b。
- 处置依据。接入有限离散 Neumann 数值证书，其他专题的调用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-tool-router@99ef9b567b9b6591912f38cb90f6400c2a5584e988cbbf5de0763287d3d1adb8。
- 处置依据。接入有限离散 Neumann 数值证书，其他专题的调用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-tool-router@ea2d149b1d7e2f8ae8dbc2a1e508ae5c1203016f39c3feed3564396ff77e3182。
- 处置依据。接入有限离散 Neumann 数值证书，其他专题的调用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-tool-router@b9e2898160907eab9b6d8a56ef400e800547a10497ade95b5b11c0a120608fe3。
- 处置依据。接入有限离散 Neumann 数值证书，其他专题的调用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-tool-router@d32eaf638a9d8a19b21121f70c8284f13c8843e79ad55748f8a3ec2ad4d4dbd2。
- 处置依据。接入有限离散 Neumann 数值证书，其他专题的调用条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-tool-router@2396886f38dd5924f9c8db206abcf92c6faea61d4e191cacd9a9780b650edc7f。
- 处置依据。登记两套重点研究的决策入口并保留既有数学方法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-tool-router@1eb4cce1ddc4c8e16bb61eefc188e3fd499b5870420e69b5e5dee293cd42b9b8。
- 处置依据。合并 Laguerre 的重复选择入口，并为混合约束的几何证书登记独立入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:44:09+08:00。citation。citation。
- 复核处置。2026-12-02T14:44:09+08:00。citation-only。math-tool-router@ae09ebf36d34216cf53059d730e48f6be908c2429c6137811555709bb94e52ac。
- 处置依据。登记两指标 Laguerre 格和成功球内部的小团配对路线，保留既有计算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-tool-router@8679a640287f4a12ef1d06ccf54ae178ca55f5b4e75105f01745658e5f8d9da7。
- 处置依据。登记共同舍入及无上截断搬运入口并保留其余方法。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-tool-router@eb3d18b55cb0e3941f88edbdb5d82b8476713b35ffe94601035c4165fe9b80ae。
- 处置依据。核对相邻 Laguerre 和格、球伙伴环带的直接入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-tool-router@3914385f25cf46424f3aff01888318c0ca4ef3781474d15ce08ebc297822b05f。
- 处置依据。登记共同调和极点及带标记见证的包络核验入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-tool-router@27f22e29b9ec4809e2af5022110930a81b8d7b9123398a338fd9d38a9b36000f。
- 处置依据。登记半截核整数证书及分数标记严格可行性入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-tool-router@a0e29ba55d35753113d637d1eee519ef5f186801281b3c4754d526b579e74a90。
- 处置依据。登记完整端点压缩及共享标记观察区覆盖门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-tool-router@c3518c9cb06f31b6239c434ae56f5c75189528fed985e099bd45e31b4d4aa3c7。
- 处置依据。接入局部 Padé 权重及超平面投影窗的精确核验。此条沿用该来源既有版本、定位及数学用途。

## G21 · Mellin transforms, transfinite diameter and rational approximations of integrals

- 原件。arXiv:2604.20741。PDF 物理页 1, 2。SHA-256 fcbcc22ee7504b9e057c534c0e5fae3f3812af8548d132cd2018ce4857a20bef。
- periods and multivariate rational approximation。Abstract; Section 1 and Theorem 1.1 (physical p.2)。提出用 Mellin 积分像的多变量 transfinite diameter 控制周期的小线性形式，并以 M0,5 上 ζ(2) 的五参数积分作为示例。
- 构件候选。从行列式/直径估计到可用有理线性形式仍依赖分母清除、非零性及后续定理；本次未完整复核。 仅保留一般候选路线，不能转用于 γ 或其他周期而不逐项满足其解析与算术假设。
- 第五批定向筛选。adopt。The PDF proves a finite matrix/Minkowski irrationality interface and states its denominator and nonzero-determinant hypotheses explicitly; the adopted reference is restricted to that conditional criterion. 后续条件。For a period application, supply a verified Mellin family, basis of periods, denominator matrices, and determinant/transfinite-diameter bounds.
- 已采用方法。物理页 4, 5, 21, 22。For a Mellin-integral matrix Q with nonzero determinant and verified denominator factor delta_N, the stated transfinite-diameter/Minkowski condition gives a conditional irrationality or period-space dimension conclusion. [方法说明](../../../math-integer-linear-form-rates/references/wave5-c08-01-mellin-transfinite-diameter.md)。

## G27 · A class of relations among multiple zeta values

- 原件。arXiv:math/0702824v3 (2009-01-28)。PDF 物理页 1, 2, 3。SHA-256 23bf9292e11c2dd178c702e87d9408f7d936148a2587dd4a32384373047d904b。
- multiple zeta value relations。Abstract; Sections 1 and 5 discussion (physical pp.1–3)。以有限多重调和和的 Newton 级数导出包含 Ohno 关系的一类 MZV 线性关系；文中固定权重独立数目的公式是相对该类关系的计数。
- 条件或证据待查。Newton 级数收敛、关键有限和对偶公式与关系推导未完整复核。 不能把相对关系空间的维数与全部 MZV 的线性独立维数混同。
- 第五批定向筛选。adopt。The published Journal of Number Theory 129 (2009), 755-788 paper supplies an exact finite multiple-harmonic binomial-duality identity and a Newton-coefficient interface. The adopted Corollaries 3.9-3.10 were checked with their stated Theorem 3.8 generating-function induction, and do not assert MZV independence. 定位。physical pp. 2-3, 14-15; 36-page PDF 后续条件。For any infinite Newton-series or MZV conclusion, separately verify convergence and the relevant product/derivative hypotheses; finite identity checks are insufficient.
- 已采用方法。物理页 2, 3, 14, 15。Exact finite multiple-harmonic binomial duality and Newton coefficients only; no claim of complete MZV relations or linear independence. [方法说明](../../../math-mzv-newton-harmonic-relations/references/kawashima-newton-harmonic-duality.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-mzv-newton-harmonic-relations@a0c4b37a5c628f77341e59c3b224cc4a984a6cffb44c301a924a8c45fc828422。
- 处置依据。重算 36-page 本机 arXiv:math/0702824v3 原件 SHA-256 一致。正式版为 Kawashima, Journal of Number Theory 129(4) (2009), 755--788, DOI 10.1016/j.jnt.2008.11.002。依正式发表文献规则仅核对版本与引文，不将有限和、Newton 插值或 MZV 关系定理当作本轮重新审核的构件。

## G27 · A note on Kawashima functions

- 原件。arXiv:1702.01377v1 (2017-02-05); inventory groups it with G27 but observed title differs。PDF 物理页 1, 3。SHA-256 fed2200529adfe9c15b50a1af1440b4fede19533bb8bd10b89326c030205f0f2。
- Kawashima functions and MZVs。Abstract; Theorem 2.1 (physical p.3)。综述 Kawashima 函数作为 digamma 函数推广，并记录其积分表达及与 Kawashima 型 MZV 关系的联系。
- 版本与引用。定理 2.1 的第一积分式明确引自另一文献，其他综述性关系也依赖所引原始工作。 只作为 G27 的背景/题录；未把综述转写为独立证明或数值算法。
- 第六批定向筛选。existing。Its Newton-series, integral, and finite-harmonic duality interfaces are already covered by math-mzv-newton-harmonic-relations. The physical source is a survey and attributes the integral theorem to prior work. 定位。Survey abstract p.1; Theorem 2.1 with explicit attribution p.3; Newton/integral formulas (2.5)--(2.9) pp.4--5.。全卷 12 页。 后续条件。Use the existing route and its primary Kawashima source for any new MZV claim.

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:36:25+08:00。dependency-rechecked。math-mzv-newton-harmonic-relations@a0c4b37a5c628f77341e59c3b224cc4a984a6cffb44c301a924a8c45fc828422。
- 处置依据。Physical pp.3–6 (Theorem 2.1 and Propositions 2.6–2.9) were checked for the finite Newton/binomial-harmonic preparation identities. The source is a Kawashima-function survey and does not certify MZV independence or Euler-constant claims. the installed limitation remains.。版本 arXiv:1702.01377v1 (5 Feb 2017), 12 physical PDF pages.。页码或卷页 12。 [主来源](https://arxiv.org/abs/1702.01377)

## G33 · Periods

- 原件。IHES/M/01/22 (May 2001) survey/prepublication。PDF 物理页 1, 2, 4。SHA-256 7d43a82180893c0012e6d59f13270af9a8bde4d54dfe1f92009f39f60eae8e1a。
- periods survey。Abstract and introduction (physical pp.2–4)。定义代数函数在半代数域上的积分所形成的 periods，并综述其与微分方程、超越论和开放问题的关系。
- 版本与引用。该文是综述，具体例子和猜想依赖参考文献。 不将“period”身份自动推出代数性、超越性或可判定性。
- 相关入口。[math-research](../../../math-research/SKILL.md)。
- 第六批定向筛选。citation。Kontsevich--Zagier is a survey and status source for periods. It explicitly presents conjectural equality verification and does not supply a γ-specific transfer. 定位。Title p.1; abstract and survey scope p.2; introductory conjectural-status discussion p.4.。全卷 38 页。 后续条件。A proposed period identity must be checked against the relevant primary integral/motive source.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-research@2ae376914345046d64be2d38229674d4fed1bc9357c99c5d88c7964ff5688c4d。
- 处置依据。Rehashed IHES survey. It defines periods and records conjectural equality verification. It supplies no gamma-specific arithmetic transfer or decision procedure.。版本 Kontsevich–Zagier, Periods, IHES/M/01/22 (May 2001), 38 physical pages.。页码或卷页 38。 [主来源](https://archives.ihes.fr/document/M_01_22.pdf)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-research@76656212fae3fa3c7a03183a6d02e0c30af49ab6bff00d3fa4fee8d28de01b68。
- 处置依据。General periods background citation only. no theorem from this exposition is an installed route dependency.。版本 Kontsevich–Zagier, Periods, IHES/M/01/22 (May 2001).。页码或卷页 38。 [主来源](https://archives.ihes.fr/document/M_01_22.pdf)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-research@96d048a0708c6caf363a868ce1556bb317d0533748a33912568e8af5fd149998。
- 处置依据。Archive SHA-256 and 38-page extent recomputed. This is general periods background. it defines periods and records conjectural equality verification, but supplies no installed route dependency or gamma-specific arithmetic transfer.。版本 Kontsevich and Zagier, Periods, IHES/M/01/22 (May 2001).。页码或卷页 38。 [主来源](https://archives.ihes.fr/document/M_01_22.pdf)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-research@ae74ce05b779882292c86aa823e2adf76165ee67091631b3005c8c3dbae8b833。
- 处置依据。原有研究路由和复核内容保留。本批补充出处及版本记录。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T12:45:10+08:00。citation。citation。
- 复核处置。2026-12-01T12:45:10+08:00。citation-only。math-research@5650a527424e73b148db86a6b30a55726c8999c1b24db6787599515018ae6b54。
- 处置依据。原有研究路由和复核内容保留。本批补充出处及版本记录。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-research@f3f28f24f4723d074067f7573dc23c73c73361cda038f5e49b32bcea54744e6b。
- 处置依据。研究路由补充两项专题的可复核构件，既有来源的适用对象与结论保持原范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-research@ac3c0a6f200e7f43c34e8614d0c7fc45ea250e9d2364cb616ca3eb539e28803f。
- 处置依据。研究路由与来源说明更新，已有引用维持原版本与数学用途。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-research@7eb2c9b50fcbea8bb48c67eafc023c4826361594f350227d613ff2a241a6458e。
- 处置依据。研究路由和 V22 依赖说明更新，原引用保持既定版本与数学用途。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-research@8bd3ca0b02c1a1ffa0f9229640302048385a2f4ff33644817b82a35d97d24673。
- 处置依据。更新两个专题的研究路由和 V22 的已验收局部构件，原引用保持既定版本与用途。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-research@7bf1cd524bbcadd01977cd55e90610e2b539e925dac23de5f47ea70d389363a3。
- 处置依据。更新两个专题的研究路由，原引用保持既定版本与用途。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:37:38+08:00。citation。citation。
- 复核处置。2026-12-01T14:37:38+08:00。citation-only。math-research@e73355062afcae73dacf9a49467afff62423178622915e109b534b263c7a923d。
- 处置依据。补入早期概率来源索引，保留现有研究路由及同一方法的实际适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-research@2578dd6bc9eb599d824c76e1ef8dcd73bc75cd664589143c2760371c67405ec4。
- 处置依据。更新两个专题研究路由，原引用保持既定版本与适用对象。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:08:36+08:00。citation。citation。
- 复核处置。2026-12-01T15:08:36+08:00。citation-only。math-research@5fe004831f03759cea63691776302650ee43afb6c03dc74301fecdb38be5f3a9。
- 处置依据。补入独立项目的散存来源索引，保留已核对工具的适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-research@b876dba9091acf402c4af8218adf87cf7e6a83e984f18c144bc989cc096215ee。
- 处置依据。重建专题目录的索引文案，原有调用与来源用途可继续复核。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:37:44+08:00。citation。citation。
- 复核处置。2026-12-01T15:37:44+08:00。citation-only。math-research@51b27337303a2a428bc74be75815aa75c825d34506fb89c4eef2f3dfcf49a628。
- 处置依据。补入本机稿的版本清单，沿用原有来源接口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-research@c381c7481bb47973f37ab52f7a812f489342089708b12d9f1b2713b9012f3215。
- 处置依据。重建专题提示和来源索引，既有审计边界一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-research@314c0cd0cd799f8d8fd58ff813781b124da95422fb22572c14562a3497dacb97。
- 处置依据。重建专题提示和来源索引，既有审计边界一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-research@0ef8272a1e0513c1afa15c5dd6ed0b4ae3ecd9cc4de26803d9f9862aee603f8b。
- 处置依据。新增已核对散存文献索引并更正历史题录。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-research@b793e09cd7544fa5bcd13ccdc9b2b630439400d77a5cfd282ffcde318e08d801。
- 处置依据。新增已核对散存文献索引并更正历史题录。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-research@6ac8a9737870db3c0288da0b58076c89028304f28619fc33d8c9b6390f922e6e。
- 处置依据。更新旧项目候选的精确版本与采用范围，保留旧有已核对的条目。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-research@159f156effbbd661870b3a0fc40b87a43a454c286a4e2b6ae8e71f3019044c1e。
- 处置依据。核对现行预印本版本与引用范围，保留旧已核对的实际依赖。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-research@9ea95be90787b277a7d3c19086254751100f36811927105d57752de6602658bc。
- 处置依据。登记新核对的局部定理与纯引用项，已有文献的方法条件一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-research@01e3a492c5b2dfc3582959af8bf07b17644f652750e2b1c674ec408456a36130。
- 处置依据。登记明确边界的离散 Neumann 方法，已有文献定位与数学用途一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:06:55+08:00。citation。citation。
- 复核处置。2026-12-01T19:06:55+08:00。citation-only。math-research@6bded0d733e0d12d9f432df250678f6be5ea2ce5c92cab260d69b9cc0be8364a。
- 处置依据。登记明确边界的离散 Neumann 方法，已有文献定位与数学用途一致。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-research@c018ade4b227f07a7718ef42b2987a3b814c36d9474056a9aa6370ebfd8b50d7。
- 处置依据。补记两星有限剩余核验，保留来源范围和全局整数刻画的候选状态。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-research@44d1929f9e3c755f476591999528587be802c5c1d828763627e1de544ae65e02。
- 处置依据。核对 V22 所用候选链的局部算术前提，保留已有文献使用范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-research@a706a34007a3b457c9ee2193f251c1b2514a777f2e5781cf2051ad0bc13d2af3。
- 处置依据。给现有预印本增加有限分歧审阅，保留 V22 的全局候选前提。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-research@b0d08e6fee6680d65289d5c7bcde954fd4ec8c1c289c3e2687b9715d689b3f6b。
- 处置依据。补充 763 份公开台账的可移植对照和六次曲线的有理升降接口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-research@e711e91323b3cad06b0da4b91bc52e010c9b160ba7371989317a112947e6a648。
- 处置依据。核对圆周率无理性测度在 Laguerre 相位块的限定用途。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-research@808bee85b97408ee9bffcbf6cfd33c193aefa2b5247ac809bc35c7c0d0e19f38。
- 处置依据。加入已采用构件的复查记录类型，并通过现存来源分类与队列检查。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-research@61e7efd8474b6d24e573c3a98535ed31613e10431fd73de0882071d47db92da0。
- 处置依据。核对旧本机来源登记与实际采用构件的范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-research@94b0e67f44a66de7fcb0344fc85afb892edf2bcdcc3639d221ba2e01a851e950。
- 处置依据。核对 Google 源索引的新旧稿身份和采用状态查询。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-research@9aef584ff24a87ecd5ebf8feb08741978e69f1c22214370c432d379e84e6e829。
- 处置依据。核对本轮按固定版本恢复的原件及实际采用用途。此条沿用该来源既有版本、定位及数学用途。

## G39 · Transcendence of values of logarithms of E-functions

- 原件。Mathematische Annalen 394 (2026), accepted 2025-11-12; local article PDF。PDF 物理页 1, 2。SHA-256 86669c0103d2a589c9a45970734a9ebac47c737382c015fa026b546960c0301d。
- E-functions and logarithmic values。Abstract; Theorem 1 (physical p.2)。对不经有理缩放同构的超越 E-函数，给出其有理点值相交的有限性；摘要还说明在额外严格 E-函数条件下得到对 log f(ξ) 的算术结论。
- 版本与引用。适用需核对具体函数的 E-函数性质、例外集与定理的严格系数条件。 正式发表版本仅作题录/定理范围核对；未证明 γ 或候选生成函数满足这些条件。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第六批定向筛选。adopt。Published Theorem 2 supplies a nonduplicate strict-E logarithm irrationality-measure admission gate, useful for rejecting invalid γ transfers while preserving its hypotheses. 定位。Published abstract p.1; Theorem 2 equation (1.1) and implementation assumptions pp.3--4.。全卷 20 页。 后续条件。A γ candidate must prove an exact ln(f(xi)) representation, strict rational E-function status, regular rational evaluation, positivity, and irrationality.
- 已采用方法。物理页 1, 3, 4。Strict rational E-functions, a nonzero rational regular point with positive value, and an independently established irrational logarithm. [方法说明](../../../math-euler-constant-irrationality/references/supp19-e-function-logarithm-admission.md)。

## G40 · The Unbounded Denominators Conjecture

- 原件。J. Amer. Math. Soc. 38 (2025), 627–702; article published 2025-02-06。PDF 物理页 1, 2。SHA-256 867026fbcc5592728173e5c4d6a87f58d57a55b0d0d8b0109b9774e84290ee1e。
- modular forms and arithmetic holonomicity。Theorem 1.0.1 (physical p.1); contents (p.2)。在文中指定的上半平面全纯、有限指标子群变换及 cusp 亚纯条件下，证明整系数分数 q 幂级数模形式来自 congruence subgroup。
- 版本与引用。定理适用取决于全部模形式/边界假设；与 γ 线性形式没有已核验桥梁。 已核对正式版本和主定理陈述，不外推为任意递推序列的分母结论。
- 第六批定向筛选。citation。The formally published unbounded-denominators theorem concerns modular forms and congruence coverings. No verified bridge connects its hypotheses to γ linear forms. 定位。Published Theorem 1.0.1 p.1 and its modular-lambda reformulation p.2.。全卷 76 页。 后续条件。Need a candidate modular form with the complete upper-half-plane, finite-index transformation, cusp-meromorphy, and integral Puiseux hypotheses.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。The unbounded-denominators theorem is for modular forms satisfying full transformation and cusp hypotheses. No verified bridge connects them to current arithmetic linear forms.。版本 Calegari--Dimitrov--Tang, Journal of the American Mathematical Society 38 (2025), 627--702.。页码或卷页 76。 [主来源](https://doi.org/10.1090/jams/1053)

## G41 · Arithmetic holonomy bounds and effective Diophantine approximation

- 原件。ICM-style preprint/source copy; publication status not established from local PDF。PDF 物理页 1, 2。SHA-256 1b3fe13a89d04c3bc570b78c1130e5a03e33d4c2915ab4b065c3dc248b3eb98f。
- arithmetic holonomy and Diophantine approximation。Abstract; Theorem 1.1 (physical p.1)。对数域、赋值、有限生成乘法群和 ε 的数据，陈述有效高度有界性：满足 |1-Aγ|_v≤H(γ)^{-ε} 的群元素高度受可计算界控制。
- 版本与引用。算术 holonomy 界及其构造/证明未在本次逐项审计；这与现有 γ 技能中另行审计的来源版本不可自动等同。 仅登记陈述与入口；未建立任何 γ 候选满足其全部函数、分母和维数门槛。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第六批定向筛选。existing。The Apéry-limit holonomy and denominator-array interfaces are already captured by math-euler-constant-irrationality's E-operator/holonomy admission route. This local ICM-style copy does not displace the already checked primary preprint version. 定位。Theorem 1.1 pp.1--2; Apéry-limit setup and Theorem 2.1 formulas (2.1)--(2.3) pp.3--4.。全卷 20 页。 后续条件。Use the existing gate with an actual Apéry pair, meromorphic pullback, denominator array, holonomicity, and strict derivative threshold.

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:34:22+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The source gives arithmetic-holonomy methods for Apéry-limit constructions and selected algebraic targets. No gamma generating function, holonomy certificate, denominator control, or remainder estimate meeting its hypotheses is supplied by the current skill.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156, later ICM 2026 proceedings, 20-page archived ICM-style copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The source gives arithmetic-holonomy methods for Apéry-limit constructions and selected algebraic targets. The Gregory additions provide no gamma holonomy certificate, denominator control, or admissible remainder estimate, so this remains scoped context.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156, later ICM 2026 proceedings, 20-page archived ICM-style copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:16:52+08:00。scoped-context-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The source gives arithmetic-holonomy methods for Apéry-limit constructions and selected algebraic targets. The Gregory additions provide no gamma holonomy certificate, denominator control, or admissible remainder estimate, so this remains scoped context. Wave 36 route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156, later ICM 2026 proceedings, 20-page archived ICM-style copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:40:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。The source gives arithmetic-holonomy methods for Apéry-limit constructions and selected algebraic targets. The Gregory additions provide no gamma holonomy certificate, denominator control, or admissible remainder estimate, so this remains scoped context. Wave 37 current-route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156, later ICM 2026 proceedings, 20-page archived ICM-style copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Archive SHA-256 and page count were recomputed. Theorem 1.1 and the Apéry-limit setup are arithmetic-holonomy context. No gamma generating function, holonomy certificate, denominator control, or admissible remainder estimate is supplied by the current skill, including the finite signed or log-free Gregory additions.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156, archived 20-page ICM-style copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 20-page extent recomputed. Theorem 1.1 and the Apéry-limit setup remain arithmetic-holonomy context only. no gamma generating function, denominator control, or admissible gamma remainder is supplied by the present skill.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156, archived 20-page ICM-style copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:01:01+08:00。scoped-context-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Published arithmetic-holonomy bounds remain contextual: no current gamma candidate has the required Apéry pair, holonomic/denominator data, meromorphic map, independence certificate, and strict threshold.。版本 arXiv:2510.04156v1 (2025). published ICM 2026, pp. 356–376, DOI 10.1137/25M1806776。页码或卷页 20。 [主来源](https://doi.org/10.1137/25M1806776)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:19:17+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:12:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:28:51+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:49:26+08:00。scoped-context-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:09:15+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:23:47+08:00。scoped-context-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:55:42+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T15:28:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:05:31+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:29:23+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:47:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:09:43+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:34:30+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:55:33+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:29:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:53:03+08:00。scoped-context-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:25:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:45:39+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。context。
- 复核处置。2026-12-01T20:02:50+08:00。scoped-context-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。context。
- 复核处置。2026-12-02T13:53:41+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:07:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:25:20+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。scoped-reference。context。
- 复核处置。2026-12-02T15:30:32+08:00。scoped-context-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:30:27+08:00。scoped-context-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:54:29+08:00。scoped-context-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T17:21:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。context。
- 复核处置。2026-12-02T18:08:08+08:00。scoped-context-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T19:04:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## G41 · Products of two logarithms and arithmetic holonomy bounds

- 原件。preprint, local text cites arXiv:2611.00703 context。PDF 物理页 1, 2。SHA-256 d567cc1c0acea2b8f0962019e7253747825f14b772731384bd6c7ca78d68fdc2。
- logarithmic linear independence。Abstract; Theorems 1–4 setup (physical pp.1–2)。在所列 holonomy 定理条件下声称若干 q 范围内 1、两个对数及其乘积的 Q-线性无关，并用 Hermite–Padé 形式和区间证书处理一个微分算子。
- 条件或证据待查。作者明确把核心 holonomy 结果及一个算子不可约步骤作为假设/继承项；这些决定性依赖未闭合。 不得采纳四项线性无关或相关无理性结论；仅记录条件性路线。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。hold。The local 2026 preprint makes its logarithm-product conclusions conditional on arithmetic-holonomy and irreducibility inputs. Those decisive inputs were not closed, so no linear-independence claim is reusable. 定位。physical pp. 1-2; 27-page PDF 后续条件。Verify the exact holonomy theorem and the required differential-operator irreducibility for each proposed application.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The source itself makes its logarithm-product independence results conditional on an unrefereed arithmetic-holonomy preprint and an inherited irreducibility step. Its asserted exact/ball certificates are not provided in the PDF bundle, so no independent finite certificate is available.。定位。1, 2。全卷 27 页。后续条件。Pinned certificate data and software, plus a checked version of the holonomy theorem and the order-13 operator irreducibility input.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The local v1 preprint states a finite-q logarithm-product independence theorem under the explicitly named Calegari--Dimitrov--Tang holonomy theorem. The adopted card preserves that upstream premise and excludes the unverified computer-assisted and broader two-parameter claims。定位。Physical pp. 1--6, dependency statement, Theorem 1, Corollary 2, and method outline。全卷 27 页。后续条件。Independently verify Calegari--Dimitrov--Tang Theorem 7.0.1 before using the finite-q conclusion. The source's interval-arithmetic monodromy work needs its own reproducible certificate for any stronger use。
- 已采用构件。物理页 1, 2, 3, 4, 5, 6。Use the finite q logarithm-product conclusion only after independently certifying Calegari--Dimitrov--Tang Theorem 7.0.1. Excludes the source's unverified computer-assisted monodromy and two-parameter assertions. [方法说明](../../../math-integer-linear-form-rates/references/krisman-log-products-conditional.md)。

## G42 · Linear independence of odd zeta values using Siegel's lemma

- 原件。author preprint dated 2026-03-26; publication status not established。PDF 物理页 1, 2, 4。SHA-256 1576b611c8c0771fb63406274faf022898d568a085f243a469dda1c0f7ece7f5。
- zeta linear independence via Siegel lemma。Abstract; Theorem 1 (physical p.2); Section 2 roadmap (p.4)。声称对充分大奇 s，1 与 ζ(3),…,ζ(s) 的 Q-张成维数至少为 0.21√(s/log s)，路线是非显式 Siegel 引理线性形式、精化线性独立判据和 Shidlovskii 型重数估计。
- 条件或证据待查。新判据、重数估计及常数优化的证明链未逐项复核。 不能把渐近维数下界转用于 γ、单个奇 ζ 值或有限 s。
- 第五批定向筛选。hold。This 2026 author preprint's asymptotic odd-zeta span bound depends on its refined Siegel-lemma criterion and Shidlovskii-type multiplicity estimate; neither proof chain was adopted or independently checked. 定位。physical pp. 1-2, 4; 46-page PDF 后续条件。Audit the non-explicit linear forms, multiplicity estimate, and all parameter ranges before using the stated asymptotic bound.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The author preprint explicitly bases its asymptotic odd-zeta span lower bound on a new refined linear-independence criterion and a Shidlovskii-type multiplicity estimate. The local theorem page is not a finite-s certificate and no independently checked proof chain or parameter certificate is supplied.。定位。1, 2, 4。全卷 46 页。后续条件。Audit the non-explicit Siegel forms, multiplicity estimate, criterion, and asymptotic parameter ranges before any selected application.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The local preprint's Theorem 1 agrees with the published 2026 Journal of the London Mathematical Society article. Its asymptotic odd-zeta span lower bound is adopted as a source-scoped conclusion, with no finite cutoff or single-value consequence inferred。定位。Physical pp. 2--4, Theorems 1--2 and proof roadmap。全卷 46 页。后续条件。An effective finite application needs its own linear forms, height and remainder estimates, nonvanishing proof, and a proven numerical threshold。
- 已采用构件。物理页 2, 3, 4。Use only the published asymptotic odd-zeta span lower bound. It provides neither an effective finite cutoff nor a claim about one selected odd zeta value. [方法说明](../../../math-integer-linear-form-rates/references/fischler-odd-zeta-siegel-lemma.md)。

## G42 · Linear independence of values of Dirichlet L-functions

- 原件。arXiv:2512.02612v2 per inventory。PDF 物理页 1, 3, 4。SHA-256 5a4e375dc4a5ee848780175b61d155875d84d7bf0f7db59f45ef90162013b283。
- Dirichlet L-value linear independence。Abstract; introduction remarks and construction roadmap (physical pp.1,3–4)。对 Dirichlet character 的相反奇偶性 L 值，声称在 Q(ζ_{φ(N)}) 上给出约 √(s/log s) 的张成维数下界，并推广 Fischler 的主特征情形。
- 条件或证据待查。依赖精化 Siegel 引理、线性独立判据和 Shidlovskii 型引理，且关联的 Fischler 结果未在本次闭合审计。 不从此推出单个 L 值的无理性，亦不转移到 γ。
- 第五批定向筛选。hold。arXiv:2512.02612v2 is a preprint whose Dirichlet-L span claim imports the same refined Siegel-lemma and multiplicity machinery. It gives neither a direct Euler-constant tool nor a checked standalone finite certificate. 定位。physical pp. 1, 3-4; 36-page PDF 后续条件。Verify the cited Fischler extension, multiplicity lemma, and character/parity assumptions for any selected L-value application.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The local arXiv:2512.02612v2 matches the current record, but its Dirichlet-L span claim rests on non-explicit Siegel forms, a refined criterion, and a Shidlovskii-type lemma. It provides no direct Euler-constant result or standalone finite L-value certificate.。定位。1, 3, 4。全卷 36 页。后续条件。A checked proof of the cited linear-independence and multiplicity steps together with explicit character, parity, and parameter data for a finite application.。
- 复核记录。2026-11-26T19:33:26+08:00。candidate。dependency。
- 本次依据。The local arXiv:2512.02612v2 gives a precise Dirichlet-L span theorem with character and parity restrictions, but the preprint relies on a refined Siegel criterion and a Shidlovskii-type multiplicity lemma that have not been checked in this batch. The theorem is a concrete research route, not a presently verified finite certificate。定位。Physical pp. 1--4, abstract, theorem introduction, and construction roadmap。全卷 36 页。后续条件。Audit the stated linear-independence and multiplicity results and fix the character, conductor, parity, and asymptotic parameters for a selected application。
- 复核记录。2026-11-26T20:08:24+08:00。adopted-local。component。
- 本次依据。The v2 preprint has a precise asymptotic Dirichlet-L span theorem. Its local proof route was followed through the multiplicity condition, linear-independence criterion, and separate odd/even conductor reductions, yielding a useful conditional scope card with no claim of a finite threshold or individual irrationality。定位。Physical pp. 1--3 give the abstract and Theorem 1.0.5; pp. 29--31 prove the multiplicity condition; pp. 31--35 prove and apply the criterion and conductor reductions。全卷 36 页。后续条件。For a quantitative application, supply a specific primitive character/conductor, prove the required parity and coefficient-field identification, and establish an effective sufficiently-large threshold; journal status and independent proof audit remain open。
- 已采用构件。物理页 1, 2, 3, 29, 30, 31, 32, 33, 34, 35。Asymptotic K-linear span lower bound only for opposite-parity values of one character; no individual irrationality, finite threshold, or same-parity claim. [方法说明](../../../math-dirichlet-l-value-span-scope/references/mistiaen-dirichlet-l-span.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-statement-rechecked。math-dirichlet-l-value-span-scope@66765248a8a42efd091578fde7ae36ff66b701df0c5b82e052b977b1dbcbf47b。
- 处置依据。重算 580,239-byte 原件 SHA-256 一致。预印本 arXiv:2512.02612v2 物理页 2--3 的 Theorem 1.0.5 对导数 N 的 Dirichlet character、K=Q(exp(2πi/φ(N))) 及反宇称整数给渐近 L 值张成维数下界；物理页 29--35 的 Shidlovskii 重数与线性独立判据应用位置和现有来源卡相符。它只有 sufficiently-large 阈值，且并非单个 L 值无理性或 Q 上同宇称结论；未重审辅助 Padé 形式、常数估计或完整证明。

## G48 · Computing hypergeometric functions rigorously

- 原件。arXiv:1606.06977v2 (2016-07-05)。PDF 物理页 1, 7。SHA-256 20467d7a2378c13f48b9e8ceb1e6fc330205c26b4a40cf4903a8b462e6764078。
- rigorous hypergeometric interval computation。Abstract; Theorem 1 (physical p.7)。为 pFq 级数首项后的尾部给出在 p≤q+1 与 Re(b_i+N)>0 条件下的几何级数上界，服务于任意精度区间计算。
- 构件候选。完整算法还依赖参数变换、分支选择及 Arb/实现的定向区间保证；本次未运行或审计代码。 可作为带条件的尾界线索；不能把其实现能力等同于本机现有区间 API 已验证。
- 相关入口。[math-l03-rational-and-interval-certificates](../../../math-l03-rational-and-interval-certificates/SKILL.md)。
- 第五批定向筛选。unresolved。The paper describes an Arb-based arbitrary-precision implementation, but its required implementation/library dependency is not part of this input and no bounded self-contained algorithmic certificate was isolated in this screen. 后续条件。Provide the referenced Arb source/version and a target-function test suite with interval outputs; then distill a verified evaluation interface.
- 复核记录。2026-11-26T18:35:59+08:00。adopted-local。component。
- 本次依据。Physical p. 7 states a self-contained ratio-majorant theorem, and its proof reduces the tail to a geometric series. The exact real-rational tail factor is independently replayed locally.。定位。Theorem 1 and proof, physical p. 7。全卷 27 页。后续条件。For a concrete evaluation, supply the exact hypergeometric summand, a certified value/enclosure for T(N), and directed complex arithmetic if parameters are not rational real.。
- 已采用构件。物理页 7。For a supplied hypergeometric summand, the stated p<=q+1, Re(b_i+N)>0, and D<1 hypotheses certify the explicit geometric tail multiplier; no complex interval implementation is adopted. [方法说明](../../../math-l03-rational-and-interval-certificates/references/g48-hypergeometric-tail-bound-wave8.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l03-rational-and-interval-certificates@b11dfaed632590e4c71d49a73d59a3f56c6c7e455faa5d244909f4eca4fd59c0。
- 处置依据。本地原件 SHA-256 与索引一致；arXiv:1606.06977v2。实际读取物理 p.7 Theorem 1：p≤q+1、Re(b_i+N)>0、D<1 时尾和≤|T(N)|/(1-D)，证明为逐项比值的几何级数上界，吻合窄接口。实际运行 `python3 -B skills/math-l03-rational-and-interval-certificates/scripts/hypergeometric_tail_bound_wave8.py --a 1 --b 2,3 --n 2 --z 1` 输出 D=1/4,C=4/3；边界 `--a 1 --b 1 --n 0 --z 1` 以 D=1 拒绝。

## G52 · Transcendence results for Γ^(n)(1) and related sequences of generalized constants

- 原件。arXiv:2511.01849。PDF 物理页 1, 2, 5。SHA-256 d21affc210dfe9ba7d57c6233052be25f165b6ea305ad83f6c4e4cafea49d40b。
- Gamma derivatives and generalized constants。Abstract; identities (5)–(10) (p.2); Theorem 1 (p.5)。定义 γ^(n)、δ^(n)、η^(n) 的 Gumbel 矩序列并陈述偶阶导数的有理张成关系、无穷多 γ^(n) 超越及 γ 与 γ^(2) 的析取超越结论；不推出 γ 自身无理性。
- 条件或证据待查。算术部分使用 Shidlovskii 定理及生成函数论证；其适用和所有外部前提未独立复核。 保留 γ+δ/e=η 型身份的背景，不将析取结论强化为 γ 的结论。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。no-adopt。The arXiv:2511.01849v7 source gives useful Gumbel-moment identities, but its gamma-derivative Bell-polynomial content is already represented by the installed gamma recurrence tooling. Its transcendence claims depend on Shidlovskii applications and do not establish irrationality of gamma. 定位。physical pp. 1-2, 5; 15-page PDF 后续条件。A distinct adoption would need a new, fully specified generalized-constant computation not reducible to the existing Bell/gamma-zeta interface.
- 复核记录。2026-11-26T18:35:59+08:00。scoped-reference。statement。
- 本次依据。Physical pp. 2 and 5--6 give Gumbel-moment identities and derivative/transcendence statements, but the finite gamma/Bell recurrence interface already covers the computable derivative content. Its arithmetic conclusions do not decide irrationality of Euler's constant.。定位。Definitions and identities (5)--(10), physical p. 2; Theorem 1 and proof, pp. 5--6。全卷 15 页。后续条件。A new admission needs a fully specified generalized-constant computation that is not reducible to the installed gamma/Bell interface; preserve any Shidlovskii hypotheses for arithmetic claims.。
- 复核记录。2026-11-30T21:42:14+08:00。adopted-local。component。
- 已采用构件。Exact finite alternating-series enclosure for generalized Eta constants eta(r)=gamma(r)+delta(r)/e. For r=1 it retains delta/e and does not enclose gamma alone or imply gamma irrationality.。 [math-euler-constant-irrationality](../../../math-euler-constant-irrationality/references/gumbel-eta-alternating-interval.md)
- 采用范围。Michael R. Powers, arXiv:2511.01849v7, 13 Apr 2026; no published version located。物理页 physical pp. 1--2: equations (5), (7)--(9)。 [主来源](https://arxiv.org/abs/2511.01849)

## G57 · Special values of derivatives of L-series and generalized Stieltjes constants

- 原件。arXiv:1809.06921v1 (2018-09-18)。PDF 物理页 1, 3, 4。SHA-256 48e3914fd94c437e8a4d78a764cdf2031102f4bc2fce04178a192162daeee70c。
- generalized Stieltjes constants and L-derivatives。Abstract; Theorems 1.1–1.2 and Corollary 2 (physical pp.3–4)。把 L′(1,f) 与广义 Stieltjes 常数联系；对 p>7 的结论明确以 Gun–Ram Murty–Rath 猜想为条件，才得到一批 γ_1(a,p) 的超越性。
- 条件或证据待查。决定性的 Conjecture 1 未证明，且 L′(1,f) 到常数的线性关系须保留其周期函数假设。 不转化为通常 Euler 常数 γ 的无理/超越结论，也不删除条件。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。no-adopt。The formal Acta Arithmetica 2018 paper (DOI 10.4064/aa170615-13-3) derives its generalized-Stieltjes transcendence count conditional on the Gun-Ram-Murty-Rath conjecture. It is not a statement about ordinary gamma and creates no new unconditional local tool. 定位。physical pp. 3-4; 11-page PDF 后续条件。Any use must retain Conjecture 1 and verify periodic-function, parity, and nonvanishing hypotheses for the specified L-series.
- 复核记录。2026-11-26T18:35:59+08:00。citation。citation。
- 本次依据。The L-derivative/generalized-Stieltjes conclusions are explicitly conditional on the Gun--Ram Murty--Rath conjecture and concern generalized constants rather than ordinary Euler gamma.。定位。Conjecture 1, Theorems 1.1--1.2 and L'(0,f) relation, physical pp. 2--5。全卷 11 页。后续条件。Retain and separately establish Conjecture 1, plus the periodic-function, parity, and nonvanishing hypotheses for any specified L-series before using its count.。
- 复核记录。2026-11-30T23:31:48+08:00。citation。citation。
- 复核处置。2026-11-30T23:31:48+08:00。citation-only。math-euler-constant-irrationality@a15f4fc8d86536b7d1d8daa7a3757984d6ef5630118a5f356eede352ed217f57。
- 处置依据。Route is supplied solely by the supplemental citation index (collection-08.md:249-256). the installed skill does not invoke its conditional generalized-Stieltjes result. Archive SHA and 11-page extent were recomputed locally. Published identity/citation rechecked at the primary arXiv record.。版本 arXiv:1809.06921v1 (18 Sep 2018). published as M. R. Murty and S. Pathak, Acta Arith. 184(2) (2018), 69-80, DOI 10.4064/aa170615-13-3。页码或卷页 11。 [主来源](https://arxiv.org/abs/1809.06921)
- 复核记录。2026-12-01T08:40:21+08:00。citation。citation。
- 复核处置。2026-12-01T08:40:21+08:00。citation-only。math-euler-constant-irrationality@86c96982589493c881eb54f06fb0a6266e46b25431daefe0f6a55331f7496af9。
- 处置依据。Citation-index context only. Re-read local physical pp. 2-5: the L-derivative/generalized-Stieltjes conclusions retain the Gun--Ram Murty--Rath conjecture and concern gamma_1(a,p), not ordinary Euler gamma. The current Wave31 skill invokes no conditional generalized-Stieltjes result from this paper.。版本 Local PDF rehashed as arXiv:1809.06921v1 (18 Sep 2018), 11 pages. published as Murty--Pathak, Acta Arithmetica 184(2) (2018), 69-80, DOI 10.4064/aa170615-13-3.。页码或卷页 11。 [主来源](https://arxiv.org/abs/1809.06921)
- 复核记录。2026-12-01T09:17:46+08:00。citation。citation。
- 复核处置。2026-12-01T09:17:46+08:00。citation-only。math-euler-constant-irrationality@74b4525d9f02aa06acabfd3314c9618dc69331f6ce4859ad95e5d4045ffff079。
- 处置依据。Published generalized-Stieltjes/L-derivative result with a conditional conclusion. not a dependency of any gamma-only Wave33 tool.。版本 arXiv:1809.06921v1. M. Ram Murty and S. Pathak, Acta Arithmetica 184(2) (2018), 69-80, DOI 10.4064/aa170615-13-3。页码或卷页 11。 [主来源](https://doi.org/10.4064/aa170615-13-3)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The reread preprint concerns special values of L-series derivatives and generalized Stieltjes constants under its own hypotheses. No installed gamma route invokes its conditional formulas or estimates. it remains a bibliography citation only.。版本 Archived arXiv:1809.06921v1 (2018), 11 pages. No published-version dependency was used.。页码或卷页 11。 [主来源](https://arxiv.org/abs/1809.06921)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The reread preprint concerns special values of L-series derivatives and generalized Stieltjes constants under its own hypotheses. No installed gamma route invokes its conditional formulas or estimates. it remains a bibliography citation only. Wave 36 route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Archived arXiv:1809.06921v1 (2018), 11 pages. No published-version dependency was used.。页码或卷页 11。 [主来源](https://arxiv.org/abs/1809.06921)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。The reread preprint concerns special values of L-series derivatives and generalized Stieltjes constants under its own hypotheses. No installed gamma route invokes its conditional formulas or estimates. it remains a bibliography citation only. Wave 37 current-route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Archived arXiv:1809.06921v1 (2018), 11 pages. No published-version dependency was used.。页码或卷页 11。 [主来源](https://arxiv.org/abs/1809.06921)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Rehashed the archived preprint and reread Theorems 1.1-1.2. The generalized Stieltjes conclusions retain the Gun-Ram Murty-Rath conjecture and concern gamma_1(a,p), not ordinary Euler gamma. No current compiler or finite enclosure invokes them.。版本 Chatterjee and Gun, arXiv:1809.06921v1 (2018), published in Acta Arithmetica 185 (2018), 133-148, DOI 10.4064/aa170615-13-3.。页码或卷页 11。 [主来源](https://doi.org/10.4064/aa170615-13-3)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Published L-derivative/generalized-Stieltjes citation. its conditional generalized-constant result is not a dependency for ordinary Euler gamma.。版本 Archived arXiv:1809.06921v1 (2018-09-18). published Acta Arithmetica 185 (2018), 133–148, DOI 10.4064/aa170615-13-3.。页码或卷页 11。 [主来源](https://doi.org/10.4064/aa170615-13-3)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Rehashed the archived 11-page paper and reread its conditional generalized-Stieltjes/L-derivative result. It retains the Gun–Ram Murty–Rath conjecture and concerns generalized constants, not ordinary Euler gamma. No current gamma procedure invokes it. the exact prime-power detector adds no L-series realization or arithmetic conclusion.。版本 Murty and Pathak, arXiv:1809.06921v1 (18 Sep 2018), published in Acta Arithmetica 184(2) (2018), 69–80, DOI 10.4064/aa170615-13-3.。页码或卷页 11。 [主来源](https://doi.org/10.4064/aa170615-13-3)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## O22 · A gauge-invariant measure for lattice chiral fermions

- 原件。arXiv:2610.09093v1 (2026-10-06), prepared for JHEP。PDF 物理页 1, 2, 3。SHA-256 45c8d3eaecb57f220a444192220464af64f00e3a15cab1d50c4719f62e934382。
- lattice gauge theory。Abstract; contents (physical pp.1–3)。研究四维 Euclidean lattice 上手征费米子的规范不变测度，并将其作为 Standard Model 的非微扰格点定义候选。
- 归档定位。主构造依赖可接受规范场、局部性和全局可积性条件；未核对证明。 仅目录化物理主题与版本；不蒸馏为当前数学工具。
- 第六批定向筛选。adjacent。The preprint's gauge-invariant lattice-fermion construction is a physics-specific nonperturbative model with admissibility, locality, and global-integrability conditions, outside the current mathematical-tool routes. 定位。Abstract p.1 and contents/scope pp.2--3.。全卷 126 页。 后续条件。Any adoption needs a dedicated lattice-gauge workflow with explicit admissible-field and chiral-projector contracts.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。-。
- 处置依据。lattice chiral-gauge construction. no finite interface for current mathematical skills。版本 arXiv:2610.09093v1。页码或卷页 126。 [主来源](https://arxiv.org/abs/2610.09093)

## O24 · Proof by OpenAI of the Existence of Quantum Yang--Mills theory

- 原件。2026-10 shepherding-committee statement (not the proof)。PDF 物理页 1, 2。SHA-256 dbab31f0f954ac8265a3fc1c1a29664c7fa0b7f16c616d58012e65896557bd12。
- quantum Yang--Mills status statement。committee statement, pp. 1--2。委员会仅报告 OpenAI 声称构造含费米子的量子 Yang--Mills 连续极限；同时明确质量隙与禁闭仍未解决，正式证明及 Lean 对应仍待发布和核对。
- 条件或证据待查。该文本本身不含定义、RG 估计或证明；结论依赖尚未公开的 OpenAI 手稿与未来审查。 未阅 OpenAI 原证明、形式化文件或委员会后续评估。
- 第五批定向筛选。no-adopt。This two-page committee statement reports an unreviewed OpenAI claim but supplies neither definitions nor proof artifacts. It explicitly leaves mass gap and confinement unresolved. 定位。physical pp. 1-2; 2-page PDF 后续条件。Wait for a public primary manuscript/formalization and a theorem-level review before any mathematical tool is distilled.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The two physical pages are a shepherding-committee status statement, not a proof: definitions, estimates, primary manuscript, and Lean objects are absent; it expressly leaves mass gap and confinement open.。定位。Committee statement, physical pp. 1--2。全卷 2 页。后续条件。A public primary manuscript or formalization plus theorem-level independent review and replay.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The two-page shepherding statement reports an unreviewed claim and expressly leaves mass gap and confinement unresolved. It provides neither definitions nor a primary proof or formal artifact, so it has no callable mathematical component。定位。Committee statement, physical pp. 1--2。全卷 2 页。后续条件。A public primary manuscript or formalization and theorem-level independent review。

## O27 · A Proof of the Linear Hadwiger Conjecture

- 原件。arXiv:2610.05291 (PDF first page)。PDF 物理页 1, 2, 5。SHA-256 12075e4195b3f3cd899ab0e2bfdf546144aa68fdbffeb5eec48de15330bfd34e。
- graph minors and colouring。Theorems 2--4; §2.1。对 Hadwiger 数 h(G)<t 的图，作者声称存在绝对 C 使 χ(G)≤C h(G)；路线先处理 |V|≤t(log t)^{1/2-ε}，再用既有归约提升到 polylog 规模。
- 条件或证据待查。关键归约显式依赖 Delcourt--Postle 的定理；小图范围的两个关键引理及 bootstrap 尚未逐项核验。 仅核对开篇定理和 §2.1 路线，未核验关键引理、常数或完整 preprint。
- 第五批定向筛选。hold。The 41-page arXiv:2610.05291v1 preprint's Theorems 4-5 give a clear small-order-to-polylog bootstrap, but adoption would rely on the central Theorem 5 proof and Delcourt-Postle reduction; those proof dependencies were not fully checked in this screening pass. 定位。physical pp. 1-2, 5; 41-page PDF 后续条件。Verify Theorem 5's exponent-boost proof and the exact imported Delcourt-Postle reduction before adding a graph-colouring component.
- 复核记录。2026-11-26T18:35:59+08:00。candidate。dependency。
- 本次依据。The 41-page preprint gives a potentially reusable small-order-to-polylog bootstrap, but its asserted linear Hadwiger conclusion depends on central Theorem 5 and an imported Delcourt--Postle reduction not replayed here.。定位。Theorems 2--5 and Section 2.1, physical pp. 1--5。全卷 41 页。后续条件。Verify the exact Delcourt--Postle version and all hypotheses, then replay the exponent-boost proof of Theorem 5 with its constants.。
- 复核记录。2026-11-26T19:04:42+08:00。citation。citation。
- 本次依据。The preprint states a complete route from the small-order theorem and the exponent bootstrap to the linear Hadwiger conclusion. Its resulting graph-colouring theorem is a research result rather than a finite certificate interface in the present inventory.。定位。Theorems 2--5, physical pp. 1--3; Theorem 9 weighted matching premise, physical pp. 9--12。全卷 41 页。后续条件。For a reusable certificate, define finite encodings for clique-minor exclusion, fractional coloring, the augmented hypergraph LP, matching, and the imported Delcourt--Postle small-order reduction.。

## O28 · The occupation time of a random walk generated by the uniform random permutation -- a GPT-6 Astra proof

- 原件。arXiv:2609.25102v1 (20 Sep 2026)。PDF 物理页 1, 2, 3。SHA-256 f23fafe8c40fe263d3158924171a4c8e403a7cf1a8833f5bce7a225db004c78c。
- permutation random walks and arcsine laws。Theorem 0.1; equations (0.3)--(0.7)。对均匀排列诱导的 ±1 路径，奇数时刻正性把占据边数写成 2#{k:T_k>0}；由环形差分构造得到 i.i.d. 连续对称增量 T，遂以 Sparre--Andersen 给出离散 arcsine 分布。
- 构件候选。决定步骤是 U_j 的模一差分 V_j 仍为 i.i.d. Uniform 及由此的路径恒等式；最后调用 Sparre--Andersen。 可作为“排列路径到 i.i.d. 对称增量”的专用转移工具；尚未独立复核变换的测度保持细节和引用定理的适用条件。
- 第五批定向筛选。adopt。The four-page source gives a complete pathwise reduction to i.i.d. continuous symmetric increments and states the final Sparre-Anderson dependency; the adopted scope ends at that reduction and law invocation. 后续条件。For any variant, prove the transformed increments are i.i.d., continuous, and symmetric before invoking Sparre-Anderson.
- 已采用方法。物理页 1, 2, 3。Uniform-permutation ascent walks of even length reduce pathwise to occupation time of an iid continuous symmetric-increment walk. [方法说明](../../../probability-permutation-subset-sums/references/wave5-c08-01-permutation-walk-arcsine.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。probability-permutation-subset-sums@9043d7bc3e8b5950acc35960a8786d836e385c889f7a3ba48af14883e2d34c9f。
- 处置依据。已重算 SHA-256，与收录原件一致。按 OpenAI 稿件默认正确规则，实际阅读库存标为 arXiv:2609.25102v1 的物理页 1--3：式 (0.3)--(0.7) 把均匀排列 ascent walk 的 N_{2n} 化为 i.i.d.、连续、对称增量 T 的正占据数，终点仅调用 Sparre--Andersen。精确枚举 n=1 的 6 个及 n=2 的 120 个排列，均满足路径恒等式 N_{2n}=2#\{k:S_{2k-1}>0\}；这不验证 V_j 变换的独立均匀性或 Sparre--Andersen 定理，变体仍须逐项证明三项增量性质。

## O29 · FrontierMath Erdős

- 原件。arXiv:2609.25050 (PDF first page)。PDF 物理页 1, 8, 9。SHA-256 49a0289087c9378b02e0a85cded14cc0ce9d8b43a814065af2e54895eef6babc。
- AI mathematics benchmark。Abstract; Appendix A benchmark list。这是 68 个截至 2026-08 仍开放的 Erdős 问题的 Lean 基准与评测报告，而非某一数学证明；报告称固定预算评测中 GPT-6 Astra 解决比例为 3%。
- 版本与引用。其数学条目是各题的外部定义与 Lean 任务，论文不提供可迁移的通用证明机制。 未逐题审计 68 个形式化任务、模型运行或基准版本。
- 第六批定向筛选。citation。This is a Lean benchmark/evaluation report for 68 externally specified open problems, rather than a mathematical proof component. 定位。Abstract and benchmark protocol p.1; problem-list appendix pages 8--9.。全卷 12 页。 后续条件。Individual benchmark problems require their own source statements, Lean artifacts, and proof review.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。Version and benchmark-protocol scope checked. This is a Lean evaluation report for externally specified open problems and does not supply a mathematical proof component.。版本 arXiv:2609.25050, 2026. The archived report is 12 physical pages.。页码或卷页 12。 [主来源](https://arxiv.org/abs/2609.25050)

## O30 · GPT, the Counterexample Machine

- 原件。PDF dated Aug. 2026; publication status not established from source。PDF 物理页 1, 3, 19。SHA-256 3e79d9cf748c0589ef4dc9ce68ad37ae6c1085e6c9319c29dee767dc59f3380d。
- counterexample cataloguing。Abstract; case-study sections。论文汇集多个由模型协助发现的反例，并以人类说明和部分机器证书组织；其可迁移价值是“先构造候选、再给可复验反例证书”的工作流，不是统一定理。
- 既有方法覆盖。每个反例都依赖其单独的对象定义、计算与仓库证书；不能从目录摘要迁移为一般反例算法。 现有 L02 已规定候选搜索与独立重算/解析证书边界；未逐个核验该文十五余例及关联仓库。
- 相关入口。[math-l02-adversarial-input-search](../../../math-l02-adversarial-input-search/SKILL.md)。

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-l02-adversarial-input-search@b6305524d42764b8593bea4c95f26ef836c0a7eda5056cb501a020d10f1c2639。
- 处置依据。Version and contextual workflow checked: the paper catalogues source-specific counterexamples and associated certificates. L02 retains only the construct-candidate then independently verify workflow, not a general counterexample theorem.。版本 arXiv:2608.29595v1, 30 Aug 2026。页码或卷页 35。 [主来源](https://arxiv.org/abs/2608.29595)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:19:17+08:00。scoped-context-reviewed。math-l02-adversarial-input-search@b33ea91d0af3d98c81da6a576cf3949980429a1538455678a07f219b0596a5c1。
- 处置依据。原有有限反例和来源约束保留。新增给定支撑单元内的一次合并核验。此条沿用该来源既有版本、定位及数学用途。

## O31 · What the Machine Invented: Mining New Mathematical Instruments from OpenAI's October 2026 Release of AI-Generated Mathematics

- 原件。arXiv:2610.17090 (PDF first page)。PDF 物理页 1, 2, 8, 22。SHA-256 812f9ea9ffdb64dc754a4cf241533a0b08550a3436e96c0fccf3ef4b2afe703e。
- secondary survey of AI-generated mathematics。Abstract; selected family discussions。二次综述尝试把 OpenAI 发布材料拆成引理、构造、不等式和证明机制，并明确把有效性与新颖性留作后续核验；它是线索索引而非独立证明来源。
- 版本与引用。所有“instrument”均依赖被综述的原始论文；作者也未以本文替代原始论证。 未逐项复核其 38 个问题族与原稿之间的对应关系。
- 第六批定向筛选。citation。This is a secondary survey that labels its extracted instruments as requiring later validity and novelty review. It is an index, not an independent proof source. 定位。Abstract p.1; survey organization p.2; family table p.8; Hilbert--Smith survey discussion p.22.。全卷 56 页。 后续条件。Use the original OpenAI manuscript for each claimed instrument; do not adopt survey prose as a theorem interface.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。Version and cited scope checked. This secondary survey expressly leaves validity and novelty of its extracted instruments to the cited original manuscripts.。版本 Archived arXiv:2610.17090. 56 physical pages.。页码或卷页 56。 [主来源](https://arxiv.org/abs/2610.17090)

## O32 · On the proof of Falconer distance conjecture

- 原件。2026 preprint (PDF first page; exact repository version unverified)。PDF 物理页 1, 3, 14。SHA-256 60a892c1f5d0a70d608976e21b88dc232ec68284f385b313072964b3c747e6f3。
- Falconer distance and microlocal energy。Theorem 1.1; §§3--8。声称对紧集 E⊂R^d、dim_H E>d/2 证明距离集有正 Lebesgue 测度；证明组织为距离测度、microlocal Mattila 积分及左右分支区间切割。
- 条件或证据待查。主结论依赖多尺度分支切割、M/E 状态转换及 Proposition 2.2；仅定位章节结构，未核验这些估计。 未检查全部频率分解、端点/紧性处理或与原 OpenAI 证明的实际依赖。
- 第五批定向筛选。hold。This is a third-party explanatory arXiv:2611.13789v1 manuscript, not an OpenAI original. Its Falconer proof depends on Proposition 2.2 and the multiscale M/E transition estimates, which were not checked; existing Frostman preprocessing remains the only admitted local component. 定位。physical pp. 1, 3, 14; 20-page PDF 后续条件。Verify Proposition 2.2 and the full branching-energy induction, or use an audited primary OpenAI source, before extending Falconer tooling.
- 复核记录。2026-11-26T18:35:59+08:00。adjacent。context。
- 本次依据。This is a third-party Falconer exposition. Its source-stated route uses Proposition 2.2 and multiscale M/E transitions that were not verified, while the existing Frostman-energy preprocessing already covers the only local prerequisite isolated here.。定位。Theorem 1.1; Sections 3--8; Proposition 2.2, physical pp. 1, 3, 14。全卷 20 页。后续条件。An audited primary source, or a full replay of Proposition 2.2 and the branching-energy induction including endpoint and compactness conditions.。

## O33 · The satisfiability conjecture for random k-SAT formulas: Human-friendly exposition of the recent OpenAI resolution

- 原件。arXiv:2611.10139v1 (PDF dated 10 Nov 2026)。PDF 物理页 1, 3, 11。SHA-256 c1177271fde645c12e239c4f9b8763143091957c6e925b3c16b1c7ca9fdb820e。
- random k-SAT threshold。Abstract; §3 roadmap and technical propositions。文本阐释随机 k-SAT 的可满足性阈值：固定子句/变量比附近概率急剧转变；其路线讨论条件下解数集中、超可加变体及相变窗口。
- 条件或证据待查。核心阈值论证依赖文中 Proposition 3.7、3.10 及所引用 OpenAI/Carenini 结果，未逐条审计。 未核验一般 k 的定量窗口、原始解析论证或预印本间的版本关系。
- 第五批定向筛选。hold。The arXiv:2611.10139v1 human-oriented k-SAT exposition cites OpenAI/Carenini results and rests on technical Propositions 3.7 and 3.10. It has no independently checked primary threshold proof or finite SAT certificate. 定位。physical pp. 1, 3, 11; 19-page PDF 后续条件。Compare with the cited primary proof, then verify the concentration and superadditivity propositions with all fixed-k and density-window hypotheses.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The human-friendly random k-SAT exposition routes the threshold assertion through cited OpenAI/Carenini work and technical Propositions 3.7 and 3.10; no primary proof or finite certificate is supplied by this source.。定位。Roadmap and technical propositions, physical pp. 1, 3, 11。全卷 19 页。后续条件。Compare the cited primary proof and verify the concentration and superadditivity propositions with fixed-k and density-window hypotheses.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。Physical pp. 4--5 define both clause models and print the no-repeated-underlying-variable conditioning transfer. Its exact finite probability is independently derived as ((n)_k/n^k)^m, and the conditional proper-clause law and both transfer inequalities were checked。定位。Physical pp. 4--5: model definitions, NC conditioning, and transfer; p. 3 identifies the separate technical threshold dependencies。全卷 19 页。后续条件。A caller that wants an actual threshold must separately supply the with-replacement zero--one limit with fixed k>=3 and the stated density regime; this component proves neither Proposition 3.7 nor Proposition 3.10。
- 已采用构件。物理页 4, 5。Exact finite collision probability and conditional-law transfer only; any k-SAT threshold result remains a caller-provided premise. [方法说明](../../../math-l05-csp-sat-smt-encoding/references/with-replacement-k-sat-conditioning.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-l05-csp-sat-smt-encoding@e4169eb9be912a44cdf7433fbabc9eed1165731a790fd765ab3355f790c56578。
- 处置依据。已读页4--5的 with-replacement 抽样、无变量重复事件 NC 及条件化到 proper-clause 模型的推导。仅采用精确恒等式 Pr(NC)=((n)_k/n^k)^m 和由条件化得到的零一事件概率界；它只在固定 k、m=O(n) 的转移中保持适用，未把该展示稿或一次有限计算写成 k-SAT 阈值、超可加性或有限窗宽证明。

## O34 · A Note on OpenAI's Construction of Counterexamples to the Kaplansky Direct-Finiteness Conjecture

- 原件。2026 preprint (PDF dated 21 Oct 2026)。PDF 物理页 1, 2, 19。SHA-256 39b63a11775dde74d822328f4faf738dadb6b93a20f780e27e6eee989144915c。
- group algebras and direct finiteness。Abstract; §1 and construction section。作者给出特征 2 非直接有限群代数的说明，并声称可推广为每个素数 p 存在双曲群 G_p 使 F_p[G_p] 非直接有限。
- 条件或证据待查。必须核验群的演示、元素 a,b 的 ab=1≠ba 计算及双曲性证明；这些不由摘要或历史背景推出。 未逐行复算群环乘法或核查其与原 OpenAI 构造的依赖。
- 第五批定向筛选。exclude。SHA matches the local 32-page preprint dated 21 Oct 2026, bibliographically arXiv:2611.08268v1. Its pp.1--5 state the characteristic-p direct-finiteness construction and matrix reduction, but a reusable witness needs the source-specific group presentation, the explicit group-ring a,b product calculation, and the hyperbolicity proof; no finite generic input contract is supplied. 定位。O34 physical pp.1--5, especially the stated reduction through Mat_nd(F_p[G]). 后续条件。Audit the full presentation and ab=1 != ba computation for a named p, then independently check the group-theoretic/hyperbolicity chain before exposing any witness checker.

## O35 · The geometric case of the Erdős Similarity Conjecture: a human exposition of the OpenAI proof

- 原件。arXiv:2611.02454 (PDF first page)。PDF 物理页 1, 2, 4。SHA-256 19f0529a050ee61878889ff77e69248e59e3f8ab64e7ca2b044d8829d581eb84。
- random covering and geometric similarity。Abstract; construction overview。对固定 q∈(0,1)，文本声称构造测度可任意接近 1 的紧集，避免所有平移缩放的 {q^n}；机制是嵌套网格随机树与有限代表 dilation 的并界。
- 条件或证据待查。决定步骤是每个拷贝的独立命中机会、依赖范围控制以及从有限代表到全部 dilation 的离散化；均需完整估计。 可考虑发展为随机树覆盖工具，但尚未核验网格尺度、常数、可数化和极限传递。
- 第五批定向筛选。exclude。SHA matches the local arXiv:2611.02454 preprint. Proposition 2.1 on p.4 is a useful target statement, but the all-dilation conclusion depends on the nested-grid geometry, finite representative net, tree stopping calculation, and exceptional-base-point repair in later sections. None is a standalone finite interface here. 定位。O35 physical pp.1--4; Proposition 2.1 on p.4. 后续条件。A future extraction must fix q,p, all grid and tree parameters, prove the finite-representative-to-continuum cover transfer, and give the exact stopping probability bound.

## O36 · Deterministic Polynomial-Time Primality Testing with a Single Binomial Congruence

- 原件。arXiv:2611.02280 (PDF dated 30 Oct 2026)。PDF 物理页 1, 2, 5。SHA-256 dfdd6e53577a94fede588a075057377c693483ac18fa756b6507331b07b2e8fa。
- primality testing and binomial congruences。Abstract; Theorem 1.1; main congruence discussion。提出在 C_n[X]/(X^r-b(Y)) 检验单一二项式同余；有限域根计数和格界意在推出接受数是素数幂，再排除完美幂。参数构造依赖 Dedekind ζ 的统一零点自由区。
- 条件或证据待查。算法正确性依赖零点自由定理、参数 b 构造、根计数及格界的量化衔接；并非仅靠同余式。 未复算复杂度、输入编码或外部零点自由定理/Lean 声明；不应作为无条件素性工具部署。
- 第五批定向筛选。exclude。SHA matches arXiv:2611.02280v1. Theorem 2.3 on pp.3--5 gives only the conditional acceptance-to-prime-power algebraic criterion after identities (3)--(5) and size condition (8); the advertised deterministic construction of b and L^(32+o(1)) bound rely on the external uniform Dedekind-zeta zero-free theorem and later Jacobi-sum construction. 定位。O36 physical pp.1--5; equations (3)--(8), Lemmas 2.1--2.2, Theorem 2.3. 后续条件。Check the exact version and proof/formalization status of the cited zero-free theorem, then audit parameter construction, input encoding, perfect-power preprocessing, and all complexity bounds before using as a primality algorithm.

## O37 · A remark on the AI proof of the Deligne--Drinfeld conjecture

- 原件。arXiv:2611.01745 (PDF first page)。PDF 物理页 1, 2, 8。SHA-256 afb6f82b5a6694c3f1708d9a61d97533946c631692194348947886d4b03994f6。
- associators in characteristic two。Abstract; Lemma 1.5 and reconstruction discussion。文章把特征 2 论证中的投影/重构解释为 z↦z^2 双覆盖与填补穿孔，并给出归一化 level-two associator 图像上的显式重构。
- 条件或证据待查。依赖 OpenAI 的约化方程、cabling 恒等式及 pro-2 关联子理论；Lemma 1.5 只覆盖其中的 augmentation-algebra 接口。 未核验 associator 定义、重构逆与完整 Deligne--Drinfeld 结论。
- 第五批定向筛选。exclude。SHA matches arXiv:2611.01745. The arrangement augmentation Lemma 1.5 (p.3) and normalized level-two formulas (p.5) are only interfaces to the cited OpenAI reduced/cabling equations and pro-2 associator framework. The existing operator-algebra skill already holds the narrow finite Lie-lattice interface. 定位。O37 physical pp.1--5, Lemma 1.5 and Proposition 2.1. 后续条件。A new transfer would require the exact associator input, cabling identities, coefficient reconstruction inverse, and compatibility with the claimed Deligne--Drinfeld conclusion.

## O38 · Limits and Constants of OpenAI's Claimed ETH Refutation

- 原件。arXiv:2611.00517 (PDF dated Oct 2026)。PDF 物理页 1, 2, 8。SHA-256 a0ee953196f8d0a359809fbe9a0d809c493b9bc69ec4e4dcf5c12e4f7f58a052。
- asymptotic complexity audit。Abstract; constants analysis。该文审查一项 #k-SAT 亚指数时间声称：区分 tensor-contraction 与 interpolation 指数，并指出隐藏常数下有限规模可能不优于 2^n。
- 版本与引用。结论条件于被审查的 OpenAI 算法及作者抽取的常数；它提供尺度审计而非独立 ETH 定理。 未复核原始算法、常数推导或实验性阈值计算。
- 第六批定向筛选。adjacent。This complexity note audits asymptotic constants of another preprint. It supplies scale estimates conditional on that algorithm, not a standalone proof or general computation certificate. 定位。Abstract p.1; algorithm and scope disclaimer p.2; threshold table p.8.。全卷 29 页。 后续条件。Re-use would require the original tensor-contraction proof, fixed cost model, and independent derivation of every hidden constant.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。-。
- 处置依据。Complexity-theoretic constant extraction and barriers for a claimed #SAT result. outside the mathematical-tool routes in this review.。版本 arXiv:2611.00517v1 (31 Oct 2026)。页码或卷页 29。 [主来源](https://arxiv.org/abs/2611.00517)

## O39 · Proof of the Harary--Hill conjecture: an exposition

- 原件。arXiv:2610.34444 (PDF dated 6 Nov 2026)。PDF 物理页 1, 2, 9。SHA-256 8eb7d67e87163d02a37e32ae18ac3ac7967a4a52255d758576584547351209ea。
- graph crossing numbers。Abstract; introductory reduction discussion。文本声称任意 K_n 绘制的交叉数等于经典 floor-product，并将 OpenAI 论证改写为较短的 exposition，还讨论其他图族的推论。
- 条件或证据待查。完整下界需核验 drawing reductions、关键计数不等式和所有 n 的边界情形；本次未完成。 未核验原 proof、计算辅助小 n 情形或导出图族结论。
- 第五批定向筛选。exclude。SHA matches the local 16-page preprint dated 6 Nov 2026. The headline lower crossing-number statement on p.1 is obtained through drawing reductions and a global crossing-counting argument. The small displayed constructions do not give an input-parameterized finite certificate usable independently of those reductions. 定位。O39 physical pp.1--3, Theorem 1 and start of its proof. 后续条件。Audit the drawing model, reduction lemmas, all-n counting inequality, and boundary cases before extracting a crossing-number tool.

## O40 · On OpenAI's proof of the Nagata conjecture

- 原件。arXiv:2610.30050v1 (PDF first page)。PDF 物理页 1, 3, 9。SHA-256 347c49db68edac09689c18fd5a31ac30fe2ffd726505730258e744c23899a9ce。
- algebraic geometry and interpolation。Abstract; Proposition 2.4 examples。路线把一般点的 fat-point 插值转为退化椭圆曲线/正常锥上的单项式方案，最终到三角晶格点插值；样例将满秩矩阵用于排除指定次数曲线。
- 条件或证据待查。决定依赖 theta 函数结点退化、插值对偶与 Proposition 2.4 的秩结论；图示有限矩阵例子不能替代一般点定理。 未核验退化族、genericity、矩阵秩一般证明或与原稿的对应。
- 第五批定向筛选。exclude。SHA matches arXiv:2610.30050v1. The fat-point interpolation route depends on a degeneration family, theta-function nodes, genericity, dual interpolation, and a general-rank theorem. A finite matrix example cannot certify the generic Nagata step. 定位。O40 physical pp.1, 3, 9; Proposition 2.4 examples. 后续条件。Verify the degeneration family and Proposition 2.4 with its genericity and rank hypotheses, then compare it to the original OpenAI proof before any reusable interpolation interface.

## O41 · Brennan's Conjecture and the Universal Integral Means Spectrum

- 原件。arXiv:2610.23853 (PDF first page)。PDF 物理页 1, 2, 3。SHA-256 415931c428e582ec42c0df3204b93dac57fcb7aaaf022753e2d858ee7b9150a5。
- conformal integral means spectrum。Abstract; equations (4)--(5) and §1.2。作者称在验证两份 OpenAI 预印本时得到更短且更强的谱结果；论证用对数超调和的势、临界点目标映射、Jacobian 符号和加权有向面积不等式。
- 条件或证据待查。主结论依赖势函数构造、临界值计数和 signed-area 不等式；原文也将背景中的 OpenAI 预印本作为前置。 未逐项核验 Brennan 范围、Kraetzer 反例或所有解析边界条件。
- 第五批定向筛选。exclude。SHA matches arXiv:2610.23853. The claimed integral-means spectrum improvement depends on a logarithmic-superharmonic potential, critical-value accounting, Jacobian sign, and signed-area inequality, with OpenAI preprints as inputs. The source does not isolate a finite checkable component with independent scope. 定位。O41 physical pp.1--3; introduction and displayed spectrum equations (4)--(5). 后续条件。Audit the potential construction and every boundary/critical-point hypothesis, then verify the signed-area estimate and the cited OpenAI dependencies at their precise versions.

## O42 · Primes between 8th powers?

- 原件。2026 preprint (PDF first page)。PDF 物理页 1, 4, 5。SHA-256 af0717cf0727451bc842f985e5186521cd2c7fe34799873cc7d7355ecc5d8ba2。
- conditional prime gaps。Abstract; conditional implications。在假定所称 7/8 版 quasi-Riemann hypothesis 成立时，文章推出每个 n 的 (n^8,(n+1)^8) 等区间含素数及更短区间版本。
- 条件或证据待查。所有新结论条件于未在本文证明的 QRH 声称；需要显式公式和误差项才可审计。 未核验 QRH 来源、零点范围、有限 n 检查或不等式常数。
- 第五批定向筛选。exclude。SHA matches the local 11-page preprint. Its p.4 eighth-power interval statement is explicitly conditional on the asserted QRH_7/8 and uses imported explicit Chebyshev-function bounds. It provides no unconditional prime-gap method. 定位。O42 primes preprint physical pp.1--5; QRH assumptions on p.3 and theorem (3.1) on p.4. 后续条件。Verify the QRH source and the explicit-formula/error constants, then separately certify the finite numerical range before using a conditional interval conclusion.

## O42 · Polynomial Separation of a Shared Tensor Leg and Matrix Multiplication in Arbitrary Characteristic

- 原件。2026 preprint (PDF dated 9 Oct 2026)。PDF 物理页 1, 2, 4。SHA-256 b9f5231c18a786b07819150152072c75ddb50caf68453c57538c92b9fe34567f。
- tensor degeneration and polynomial separation。Abstract; §1 replacement; characteristic discussion。对共享第一空间而其余 matched sectors 独立的 M 个 tensor blocks，文章声称以 M+n−1 个和块退化为带 n 维 dot-product 的全直和；构造避免单位根/阶乘分母，并拟将矩阵乘法指数上界延至任意特征。
- 条件或证据待查。核心是多项式插值与截断局部代换的 degeneration 证书；最终 ω≤9/4 另依赖引用预印本的谱/离散增长论证。 未核对 degeneration 的边界项、域中不同元素数量、任意特征转移或引用论文的关键依赖。
- 第五批定向筛选。adopt。SHA matches the local 5-page preprint dated 9 Oct 2026 and identified as arXiv:2610.18914v1. Proposition 2.1 on pp.2--3 is a self-contained, finite shared-leg separation construction using polynomial evaluation and truncated substitution. It replaces the installed Fourier separator when the field has at least M+n-1 elements and avoids roots of unity and factorial denominators. The later omega <= 9/4 claim in pp.4--5 is expressly not adopted because it depends on the cited OpenAI spectral, discrete-growth and detecting-character chain. 定位。O42 polynomial-separation preprint, arXiv:2610.18914v1, physical pp.1--3, Proposition 2.1 and equations (2.1)--(2.4). 后续条件。For a concrete tensor use, provide the matched-sector tensor A, its three-leg spaces, a field with at least M+n-1 distinct elements, and explicit polynomial-multiplication restriction/rank accounting. Independently prove every subsequent character or exponent step.
- 已采用方法。物理页 1, 2, 3。For M matched tensor blocks A_h:X x Y_h x Z_h over a field containing at least M+n-1 distinct elements, degenerate A^(direct sum M+n-1) to direct-sum_h(A_h tensor B_X(n)). Use only with supplied matched Y_h/Z_h sectors, explicit distinct field points, and the polynomial-multiplication rank restriction. It avoids the Fourier separator's root-of-unity and characteristic assumptions. It does not certify the source's spectral inequality, entropy passage, detecting-character argument, or omega <= 9/4 headline. [方法说明](../../../math-l06-tensor-rank-accounting/references/c08-03-polynomial-shared-leg-separator.md)。

## O43 · Finite-Time Blowup for Navier--Stokes with Smooth Forcing, Part I

- 原件。2026 preprint (PDF first page)。PDF 物理页 1, 2, 5。SHA-256 fed9da4bbcdb3deb0c37da1139275db9d97724730d4b4f6c5f4004c9631a6551。
- forced Navier--Stokes similarity construction。Abstract; contents and leading-order construction。Part I 声称构造轴对称近自相似背景场，残差分为散度形式项与在固定 similarity sectors 平坦的余项，并以 admissible stress/shear cone 为接口。
- 条件或证据待查。后续结论依赖 Part II 的振荡脉冲残差校正及长篇 profile/stress 估计；Part I 本身未证明最终 blowup。 未核验全部 182 页构造、PDE 正则性、cone 条件或 Part II 拼接。
- 第五批定向筛选。exclude。SHA matches the local 182-page Part I preprint. The paper supplies a profile/stress construction and cone interface, but its own introduction says the final residual cancellation requires later oscillatory-pulse work. Part I alone is not a blowup proof or a portable PDE certificate. 定位。O43 Navier--Stokes Part I physical pp.1--5 and p.8, especially equations (1.5), (1.13)--(1.15). 后续条件。Audit all profile regularity, moment corrections, uniform cone estimates, and the Part II pulse/gluing construction before considering a scoped PDE interface.

## O43 · Self-similar swirl between contracting porous walls: the GD1998 exact Navier--Stokes solution revisited

- 原件。preprint dated 15 Sep 2026。PDF 物理页 1, 4, 17。SHA-256 a38af23a5873e7671ecf0bcd7f3d4c45851c67689a7551ae0e51203ba166fe95。
- computational fluid comparison。Abstract; §§4--7 roadmap。文章把旧的 porous-wall exact swirl 与所称 OpenAI 强迫爆破相似变量比较，并报告 Chebyshev collocation、continuation、manufactured/resolution checks 与一个负结果。
- 版本与引用。数值比较依赖离散化、Newton/continuation 参数和公开代码；它不能验证强迫 Navier--Stokes 有限时爆破。 未重跑数值、检查误差证书、或核验与 OpenAI profile 的变量字典。
- 第六批定向筛选。candidate。The preprint reports a potentially reusable Chebyshev-collocation/continuation diagnostic, but its own physical pages show unresolved wall-layer eigenvalue nonconvergence, so no validated component is extracted. 定位。Abstract p.1; numerical workflow p.4; unresolved mode variation p.17.。全卷 31 页。 后续条件。Need source code, parameters, residual definitions, convergence criterion, and a numerical error certificate that resolves the stated instability.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The preprint's collocation/Newton/continuation comparison is explicitly numerical and its own wall-layer eigenvalues fail to converge under refinement and mapped grids, so it supplies no validated PDE diagnostic component.。定位。physical p. 1 (preprint objective); p. 4 (numerical workflow); p. 17 (unresolved grid-dependent eigenvalues)。全卷 31 页。后续条件。Obtain code, exact discretization/continuation parameters and residual norms, then supply a directed numerical error certificate resolving the wall-layer mode instability.。
- 复核记录。2026-11-26T19:33:26+08:00。hold。dependency。
- 本次依据。The preprint itself reports nonconvergent, grid-dependent wall-layer eigenvalues at moderate inflow and strong swirl, expressly leaving the spectral-instability question open. The local source supplies no reproducible code or directed numerical error certificate that closes this gap。定位。Physical p. 17: refinement and mapped-grid eigenvalues wander in sign and the source calls the spectral question open; p. 4 introduces the numerical workflow。全卷 31 页。后续条件。Obtain the implementation, collocation/map and continuation parameters, residual norms, and a convergence or interval-error certificate resolving the sonic-line modes。
- 复核记录。2026-11-26T20:08:24+08:00。candidate。dependency。
- 本次依据。The local preprint specifies a GitLab project, named solver/test files and a numerical workflow (physical pp.26--29), while also reports nonconvergent sonic-layer eigenvalues (p.17). The advertised project did not yield a checkout with a resolved HEAD in this review, so no source revision, test execution, or numerical output can be identified. Circulation of a project URL is not a reproducible numerical certificate。定位。Potential numerical-artifact audit only; no Navier--Stokes diagnostic adoption。全卷 31 页。后续条件。An accessible immutable archive or commit, dependency lockfile, reference-run inputs/outputs, and a replay of the named manufactured-solution/operator tests; stability claims further require a directed refinement or interval-error certificate for the sonic-layer spectrum。
- 复核记录。2026-11-26T20:37:23+08:00。candidate。dependency。
- 本次依据。The paper's GitLab link now resolves to public HEAD/master 10377a74f81ab7f6edff0892a379d4937e17fd9b, which gives a concrete retrieval target, but the paper does not name that revision and a source checkout/test replay was not completed. Independently of artifact access, the source itself records nonconvergent sonic-layer eigenvalues whose signs vary under listed refinements and mapped grids (physical p.17); hence its stability conclusion at moderate inflow/strong swirl is expressly unresolved rather than a usable numerical certificate。定位。Exact nonresolution boundary: the p.17 sonic-layer spectral computation remains inconclusive; no PDE/blowup diagnostic adoption。全卷 31 页。后续条件。Obtain a paper-version archive or commit binding, materialize its code and dependency lockfile, replay the named manufactured-solution/operator tests, and produce a directed refinement or interval-error certificate for the sonic-layer generalized spectrum before claiming stability or instability。
- 复核记录。2026-11-26T21:06:57+08:00。hold。dependency。
- 本次依据。GitLab currently resolves to HEAD/master 10377a74f81ab7f6edff0892a379d4937e17fd9b, but the 31-page paper does not bind itself to that revision and no source materialization or test replay was completed. Independently, physical p.17 reports sonic-layer generalized-eigenvalue signs that change under mesh refinement/mapped grids, and leaves moderate-inflow/strong-swirl stability unresolved. It is neither a reproducible artifact nor a bounded numerical certificate。定位。physical p.17 (explicit sonic-layer nonresolution); live GitLab master 10377a74f81ab7f6edff0892a379d4937e17fd9b is an unbound retrieval lead only。全卷 31 页。后续条件。Obtain a paper-version commit/archive, materialize its dependencies, replay manufactured-solution/operator tests, then supply a directed-refinement or interval-error certificate for the sonic-layer generalized spectrum before claiming stability or instability。
- 复核记录。2026-11-26T21:34:47+08:00。adopted-local。component。
- 本次依据。Independently derived and symbolically replayed the exact time and axial differentiation of the implicit similarity coordinates. The branch determinant is L=1-2h eta^2 and the displayed formulas require L nonzero。定位。Physical pp. 4–5, equations (1)–(3); see p. 17 for the spectral limitation。全卷 31 页。后续条件。The proposed leading-order profile, omitted terms and spectral estimates are separate. The manuscript lacks a frozen GitLab artifact binding, and the sonic-layer spectral refinement remains explicitly unresolved on p. 17。
- 已采用构件。物理页 4, 5。Branch-local chain rule for the declared similarity chart. Navier–Stokes profile reductions and spectral claims require separate evidence. [方法说明](../../../math-geometric-pde-reductions/references/swirl-implicit-coordinate-derivatives.md)。

## O43 · The Erdős--Sós Conjecture: A Visual Exposition of the Proof Discovered by GPT-6 Astra

- 原件。preprint dated 25 Sep 2026。PDF 物理页 1, 2, 8。SHA-256 1104c7598fb0102413e87dd0712087d2e7715d538e3e187a270160715b4afc3b。
- extremal tree embedding。Theorem 1; reveal-and-stop exposition。声称平均度大于 t−2 的有限简单图含每棵 t 顶点树；正文以随机顶点序、early neighbors、reveal-and-stop 与交换组织归纳。
- 条件或证据待查。需要核验跳边/期望计数引理到所有树的归纳闭合；视觉化例子不构成一般证明。 未逐步审计归纳、严格阈值与所谓 Lean 对应文件。
- 第五批定向筛选。exclude。SHA matches the local 27-page visual exposition dated 25 Sep 2026. It restates the same Erdős--Sós tree-embedding route as O43 but provides worked visual cases rather than a distinct general-purpose proof interface. The more compact O43 source already contains the formal jumping-edge statement. 定位。O43 visual exposition physical pp.1--3 and worked reveal-and-stop setup. 后续条件。Use the O43 formal theorem route if a finite tree-embedding contract is later created; do not treat visual examples or an asserted Lean correspondence as a general proof certificate.

## O43 · The Erdős--Sós Theorem

- 原件。preprint dated 17 Sep 2026。PDF 物理页 1, 2。SHA-256 65c23edb27fe836023ea27fd6c176c43748a88bffd46d8cc8ef4f057a77b428d。
- extremal tree embedding。Theorem 1; introductory reductions。这是 Erdős--Sós 声称证明的短 exposition；它区分 minimum-degree 贪心结论与平均度严格阈值的真正难点。
- 条件或证据待查。中心证明依赖引用的 GPT-6 Astra/Lean 结果和文中未在本次逐节复核的计数论证。 未核验主证明、Lean 工件或所有 t≥2 的边界情况。
- 第六批定向筛选。hold。The exposition states the Erdős--Sós theorem but attributes the proof and Lean verification to external GPT-6/FrontierMath artifacts not physically available here. Its introductory greedy argument only proves a stronger minimum-degree case. 定位。Theorem 1 and contrast with the greedy minimum-degree reduction p.1; Ramsey consequence p.2.。全卷 7 页。 后续条件。Require the cited primary proof/Lean repository and a theorem-to-artifact replay covering every t>=2 boundary case.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The short Erdős--Sós exposition attributes its claimed proof and Lean verification to unavailable external artifacts. Its elementary greedy discussion addresses only a stronger minimum-degree premise, not the average-degree theorem.。定位。Theorem 1 and minimum-degree contrast, physical pp. 1--2。全卷 7 页。后续条件。The cited primary proof/Lean repository and a theorem-to-artifact replay covering every t>=2 boundary case.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The finite simple-graph average-degree theorem is stated on p. 1, and physical pp. 2--4 contain a complete counting proof: the ordering count, two explicit injections, and the induction. The extracted interface preserves the strict threshold and returns an independently checkable finite embedding。定位。Physical p. 1: theorem and strict threshold; pp. 2--4: M(G), R(T,r), both injection lemmas, and induction。全卷 7 页。后续条件。The interface is limited to finite simple undirected hosts and tree targets. It does not cover equality, multigraphs, directed graphs, or efficient embedding complexity。
- 已采用构件。物理页 1, 2, 3, 4。Finite simple undirected host graphs and finite tree targets under the strict average-degree threshold; the executable search certifies concrete inputs only. [方法说明](../../../math-average-degree-tree-embedding/references/average-degree-tree-containment.md)。

## O43 · A short proof of the Erdős--Sós Conjecture

- 原件。preprint dated 8 Oct 2026。PDF 物理页 1, 2, 5。SHA-256 7c0c00147aef984df69ea90b5c11f71ccf3a1f049cb13c4b463dbf44e9a8427d。
- extremal tree and oriented-tree embedding。Theorems 2, 4--6, 8。以随机排序中的 T-jumping edges 给出树嵌入证明，并扩展到反定向树和 Eulerian 有向树；定理还声称刻画若干极值图。
- 条件或证据待查。关键是随机排序下 jumping-edge 期望下界及额外的 Eulerian 引理；其证明和外部原结果均未完全核验。 未复核全部树方向、极值分类、或与另两篇 exposition 的版本/依赖关系。
- 第五批定向筛选。exclude。SHA matches the local 14-page preprint dated 8 Oct 2026. Theorem 7's jumping-edge expectation proof on pp.3--4 is an interesting self-contained exposition, but a separate tree-embedding skill would overlap the specialized source theorem and needs a clear input contract for host graph, rooted target tree, ordering involution, and induction witness data. No existing target skill owns that contract. 定位。O43 short proof physical pp.1--5; Theorems 7--8 and their proofs. 后续条件。If this becomes a new skill, formalize the finite graph/tree input and exact jump predicate, independently check the induction and involution for all root-degree cases, and retain directed/Eulerian extensions separately.

## P10 · Méthode de Mahler : relations linéaires, transcendance et applications aux nombres automatiques

- 原件。arXiv:1508.07158v2 (28 Oct 2016)。PDF 物理页 1, 8, 9。SHA-256 d44bec7a6c2b016d4a65971e60e583a9d013e8389948c52393911f5b12b7e7dd。
- Mahler functions and specialization。abstract; Proposition 2.1。研究 Mahler 函数在非奇异代数点的代数/线性关系专门化；Proposition 2.1 把小代数点的值关系提升为函数域关系，前提含超越度保持与正则扩张。
- 版本与引用。全局结论依赖 Philippon/Nishioka 型专门化结果与 Mahler 函数方程迭代；并不直接给 E-functions/M-functions 的 2025 结果。 输入目录题名混合了另一来源；未核对期刊版、E/M-function 论文或该方法与 γ 的直接接口。
- 第六批定向筛选。existing。Mahler specialization/relation lifting is already covered by math-euler-constant-irrationality and math-hankel-pade-certificates with a newer published primary route. This French survey/tutorial adds no nonduplicate executable interface. 定位。Abstract p.1; local-to-global transport discussion p.8; Theorem 3.1 relation-lifting statement pp.10--11.。全卷 46 页。 后续条件。Use the existing Mahler admission only after a homogeneous equation, a regular algebraic in-disk point, and full-orbit nonsingularity are proved.

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:34:22+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Mahler-value specialization needs a homogeneous Mahler equation, regular algebraic evaluation point, and orbit nonsingularity. It is background beside the installed narrower Mahler admission, with no gamma realization supplied.。版本 Adamczewski and Faverjon, arXiv:1508.07158v2 (2016), 46 pages. The archived tutorial preprint was read.。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Mahler-value specialization needs a homogeneous Mahler equation, a regular algebraic evaluation point, and orbit nonsingularity. It remains background beside the installed narrower Mahler admission, with no gamma realization supplied. the Gregory interval companion satisfies none of this conditional transfer gate.。版本 Adamczewski and Faverjon, arXiv:1508.07158v2 (2016), 46 pages. The archived tutorial preprint was read.。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:16:52+08:00。scoped-context-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Mahler-value specialization needs a homogeneous Mahler equation, a regular algebraic evaluation point, and orbit nonsingularity. It remains background beside the installed narrower Mahler admission, with no gamma realization supplied. the Gregory interval companion satisfies none of this conditional transfer gate. Wave 36 refresh: the added Farey/Stern--Brocot helper is a finite, constant-agnostic denominator certificate and neither adopts nor changes this source use.。版本 Adamczewski and Faverjon, arXiv:1508.07158v2 (2016), 46 pages. The archived tutorial preprint was read.。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:40:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Mahler-value specialization needs a homogeneous Mahler equation, a regular algebraic evaluation point, and orbit nonsingularity. It remains background beside the installed Mahler admission route, with no gamma realization. signed Gregory intervals satisfy none of these gates.。版本 Adamczewski and Faverjon, arXiv:1508.07158v2 (2016), 46 pages. archived tutorial preprint.。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Rehashed both archived copies and reread its Mahler specialization discussion and Theorem 3.1. The transfer requires a homogeneous Mahler equation, regular algebraic evaluation, and full-orbit nonsingularity. No gamma realization or route from finite log-free forms satisfies those conditions.。版本 Adamczewski and Faverjon, arXiv:1508.07158v2 (2016), 46-page tutorial preprint.。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Both archived copies rehashed to the assigned SHA and 46-page extent. The Mahler specialization discussion and Theorem 3.1 retain only scoped context: no gamma realization has the required homogeneous equation, regular algebraic evaluation and full-orbit nonsingularity.。版本 Adamczewski and Faverjon, arXiv:1508.07158v2 (2016), archived 46-page tutorial preprint.。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:01:01+08:00。scoped-context-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7,math-hankel-pade-certificates@d59f81332a04d16fea70234d3c01f45c7b27eed6b21c1870ae38bc6b17de3831。
- 处置依据。Mahler-specialization background remains bounded by a homogeneous equation, regular algebraic in-disk point, and full-orbit nonsingularity. no gamma realization is supplied.。版本 arXiv:1508.07158v2 (2016)。页码或卷页 46。 [主来源](https://arxiv.org/abs/1508.07158)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:19:17+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。原通用有限 Hankel 接口保留。新增指定多对数 Laurent 特化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:12:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:28:51+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:49:26+08:00。scoped-context-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:09:15+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:23:47+08:00。scoped-context-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:55:42+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T15:28:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:05:31+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:29:23+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:47:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:09:43+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:34:30+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:55:33+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:29:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:53:03+08:00。scoped-context-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:25:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:45:39+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。context。
- 复核处置。2026-12-01T20:02:50+08:00。scoped-context-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。context。
- 复核处置。2026-12-02T13:53:41+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:07:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:25:20+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。scoped-reference。context。
- 复核处置。2026-12-02T15:30:32+08:00。scoped-context-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:30:27+08:00。scoped-context-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:54:29+08:00。scoped-context-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T17:21:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。context。
- 复核处置。2026-12-02T18:08:08+08:00。scoped-context-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T19:04:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6,math-hankel-pade-certificates@0ada0eb8600347edb0747befd7262e824309ddb3d8aea165cb88db0e41521943。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P14 · Open Diophantine Problems

- 原件。arXiv:math/0312440v2 (24 Jan 2004)。PDF 物理页 1, 2, 17。SHA-256 2d3283afda1f3997c1a7a190a7b6a41ace5ca86ad02ab83575ee47c5d363729c。
- Diophantine and transcendence problem survey。Abstract; contents; selected approximation discussion。这是一份 2004 年问题综述，覆盖丢番图方程、逼近、超越、height 等；它可作历史问题定位，不能当作当前状态或新证明工具。
- 版本与引用。各开放问题与结果依赖被引用文献，且二十余年后状态可能已变化。 未做逐题现代文献更新，也未将其开放问题直接用于现有研究路线。
- 第六批定向筛选。citation。Physical pp. 1--2 identify a 2004 open-problem survey; it supplies historical problem taxonomy, not a current theorem or a gamma approximation/linear-form construction. The checked p. 17 discussion concerns Waring and Mahler/Z-number questions, not Euler's constant. 定位。Abstract and contents, physical p. 1; example discussion, physical p. 17.。全卷 58 页。 后续条件。For any listed open problem, use a current primary result and separately verify whether it concerns the target constant.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。2004 survey of open Diophantine and transcendence problems. It provides historical taxonomy rather than a current theorem or executable construction.。版本 Waldschmidt, local arXiv:math/0312440v2.。页码或卷页 58。 [主来源](https://arxiv.org/abs/math/0312440)

## P16 · Galois theory, motives and transcendental numbers

- 原件。arXiv:0805.2569v1 (2008)。PDF 物理页 1, 2, 7, 10。SHA-256 9f6b09cc598dd4e644f3b8c2c3c842794699e76bb3137b83db3f1fcfbad051e5。
- motive-period conjectures。§§2,4.1,5.6–5.7。综述以动机 Galois 群描述周期的预期代数关系；对 log(q)、π 与奇 ζ 值的强独立性结论在文中明确是 Grothendieck 周期猜想的推论。
- 版本与引用。核心等式依赖未证的周期猜想及动机范畴；不是可直接产生 γ 整数线性形式的定理。 未逐章核对其动机形式主义；只核对了与周期猜想和 ζ/log 示例有关的段落。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第六批定向筛选。candidate。The motive-period discussion makes the stated algebraic-independence consequences explicitly conditional on Grothendieck's period conjecture. It treats rational Gamma values, logarithms, and odd zeta values, but gives no realization of Euler's constant as a covered period or any integer linear form for it. 定位。Grothendieck period conjecture, physical p. 7; Gamma/log/zeta consequences, physical p. 10.。全卷 13 页。 后续条件。A proved realization of Euler's constant in the relevant motivic period category plus an unconditional theorem covering it.
- 复核记录。2026-11-26T18:35:59+08:00。citation。citation。
- 本次依据。This survey explicitly presents its period-Galois consequences under Grothendieck's period conjecture and gives no Euler--Mascheroni realization or integer linear form. It is contextual, not an unconditional callable theorem.。定位。physical pp. 7-9 (period torsor and conjecture); p. 10 (Gamma-value examples and conditional consequences)。全卷 13 页。后续条件。Require a proved motivic realization of the target plus an unconditional period theorem; do not route an Euler-constant question through the conjectural discussion.。
- 复核记录。2026-12-01T08:58:10+08:00。citation。citation。
- 复核处置。2026-12-01T08:58:10+08:00。citation-only。math-euler-constant-irrationality@acb93ae46ff0c5ca468d7308827383e3d283273d0b1f94cefb39aa1f2e25b75b。
- 处置依据。Checked arXiv v1 and the local pp. 7–10: its period-Galois consequences are explicitly conjectural and give neither an Euler–Mascheroni realization nor an integer linear form. No installed skill passage invokes it as a theorem, so it remains contextual citation only.。版本 Yves André, arXiv:0805.2569v1 (2008), the archived preprint version.。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T09:34:22+08:00。citation。citation。
- 复核处置。2026-12-01T09:34:22+08:00。citation-only。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The local survey explicitly makes its period-Galois consequences conditional on Grothendieck's period conjecture and gives no Euler–Mascheroni realization or integer linear form. It remains contextual status material.。版本 André, arXiv:0805.2569v1 (2008), 13 pages. No refereed replacement was used for a mathematical claim.。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The local survey makes its period-Galois consequences conditional on Grothendieck's period conjecture and gives no Euler–Mascheroni realization or integer linear form. The Gregory additions do not change that role. it remains a bibliography citation only.。版本 André, arXiv:0805.2569v1 (2008), 13 pages. No refereed replacement was used for a mathematical claim.。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The local survey makes its period-Galois consequences conditional on Grothendieck's period conjecture and gives no Euler–Mascheroni realization or integer linear form. The Gregory additions do not change that role. it remains a bibliography citation only. Wave 36 SHA-256 recheck matched every archived copy. the standalone Farey least-denominator interval does not supply a new use of this source.。版本 André, arXiv:0805.2569v1 (2008), 13 pages. No refereed replacement was used for a mathematical claim.。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Reread the motive/Galois survey: its transcendence implications are explicitly conjectural and it gives no Euler--Mascheroni integer-linear form. The current finite Gregory interval has no motive transfer, so retain citation only.。版本 André, arXiv:0805.2569v1 (2008), 13 pages. no refereed replacement used for a claim.。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Archive SHA-256 and 13-page extent were recomputed. The local pp. 7–10 place period-Galois consequences under Grothendieck’s period conjecture and provide no Euler–Mascheroni realization or integer linear form. The finite Gregory compiler has no motivic-period transfer.。版本 Yves André, arXiv:0805.2569v1 (2008).。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Motivic/Galois-theoretic background citation, not an Euler-gamma approximation or arithmetic-certificate dependency.。版本 Yves André, arXiv:0805.2569v1 (2008-05-16).。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Wave 40 independently rehashed both archived copies and recomputed the common 13-page extent. This remains motivic/Galois-theoretic background, not an Euler-gamma approximation or arithmetic-certificate dependency.。版本 Yves Andre, arXiv:0805.2569v1 (2008-05-16).。页码或卷页 13。 [主来源](https://arxiv.org/abs/0805.2569)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P18 · Transcendence and linear relations of 1-Periods

- 原件。arXiv:1805.10104v8 (2022)。PDF 物理页 1, 2, 17。SHA-256 9a77cbc0c31b4e32f920f7f6dc432e50b89393fa1b4081ef73643f94623f46cd。
- 1-motive periods。Abstract; Chs. 1,9–13。专著给出 Deligne 1-motive 周期的超越性、Q 线性关系和周期空间维数的完整描述，属于 1-周期框架。
- 版本与引用。结论经解析子群定理和 1-motive 比较；适用对象是代数 1-形式沿路径的周期，未给出 γ 的此类实现或整数逼近接口。 未审阅全部 237 页的分类公式；未验证其是否可对 γ 给出新接口。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第六批定向筛选。adjacent。The monograph's abstract and introduction give a complete framework for periods of algebraic 1-forms along algebraic paths, including transcendence and Q-linear relations. The checked source does not identify Euler's constant as such a 1-period or derive an integer approximation interface for it. 定位。Abstract, physical p. 2; Chapter 1 period-integral setup, physical p. 17.。全卷 237 页。 后续条件。A verified 1-motive/relative-period representation of Euler's constant with its path, form, and field of definition.
- 复核记录。2026-12-01T08:13:35+08:00。adjacent。context。
- 复核处置。2026-12-01T08:13:35+08:00。adjacent-reviewed。math-euler-constant-irrationality@6fd18756929e252ab69c61bafc206ee14e79d4b265699f7ee118cbec3e042615。
- 处置依据。The archive SHA and 237-page extent were recomputed. The local v8 abstract, introductory period setup at p. 17, and stated 1-motive framework treat algebraic differential forms on algebraic curves and their paths. No proof realizes Euler's constant as one of those 1-periods, and the book yields no integer linear form for gamma. The book identity and citation were checked, while the actual dependency review used the listed arXiv version.。版本 arXiv:1805.10104v8. published as A. Huber and G. Wüstholz, Transcendence and Linear Relations of 1-Periods, Cambridge Tracts in Mathematics 227, Cambridge University Press, 2022, DOI 10.1017/9781009019729。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T09:34:22+08:00。adjacent。context。
- 复核处置。2026-12-01T09:34:22+08:00。adjacent-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The abstract and Chapter 1 concern periods of algebraic differential 1-forms along algebraic paths and their linear relations. This is a period-theoretic comparison context only. No Euler-constant representation as a covered 1-period or integer linear-form construction is supplied.。版本 Archived arXiv:1805.10104v8 (2022), 237 pages. Final draft near the published monograph Huber and Wüstholz, Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T09:58:09+08:00。adjacent。context。
- 复核处置。2026-12-01T09:58:09+08:00。adjacent-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The source concerns periods of algebraic differential 1-forms and their linear relations. Gregory finite enclosures provide neither a covered 1-period representation nor an integer-linear-form construction, so this remains adjacent context.。版本 Archived arXiv:1805.10104v8 (2022), 237 pages. Final draft near the published monograph Huber and Wüstholz, Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T10:16:52+08:00。adjacent。context。
- 复核处置。2026-12-01T10:16:52+08:00。adjacent-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The source concerns periods of algebraic differential 1-forms and their linear relations. Gregory finite enclosures provide neither a covered 1-period representation nor an integer-linear-form construction, so this remains adjacent context. Wave 36 SHA-256 recheck matched every archived copy. the standalone Farey least-denominator interval does not supply a new use of this source.。版本 Archived arXiv:1805.10104v8 (2022), 237 pages. Final draft near the published monograph Huber and Wüstholz, Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T10:40:04+08:00。adjacent。context。
- 复核处置。2026-12-01T10:40:04+08:00。adjacent-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Reread the 1-period monograph. It treats algebraic differential 1-form periods and their relations. the signed-Gregory finite rational enclosure provides neither a covered period representation nor a compatible integer-form theorem.。版本 Huber and Wüstholz, arXiv:1805.10104v8 (2022), final draft near Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T11:03:19+08:00。adjacent。context。
- 复核处置。2026-12-01T11:03:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Rehashed the v8 monograph and reread its abstract and 1-motive period setup. It concerns algebraic differential 1-form periods along algebraic paths. The current gamma routines provide neither a covered period realization nor a compatible integer-form theorem.。版本 Huber and Wüstholz, arXiv:1805.10104v8 (2022), Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 237-page extent were recomputed. The monograph concerns algebraic differential 1-form periods along algebraic paths. the gamma routines provide neither a covered period realization nor a compatible integer-linear-form theorem.。版本 Huber and Wüstholz, arXiv:1805.10104v8 (2022). Published as Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T12:01:01+08:00。adjacent。context。
- 复核处置。2026-12-01T12:01:01+08:00。adjacent-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。The monograph concerns algebraic differential 1-form periods along algebraic paths. gamma routines provide neither a covered period realization nor a compatible integer-linear-form theorem.。版本 Huber and Wüstholz, arXiv:1805.10104v8 (2022). published Cambridge Tracts in Mathematics 227 (2022), DOI 10.1017/9781009019729.。页码或卷页 237。 [主来源](https://arxiv.org/abs/1805.10104)

- 复核记录。2026-12-01T12:19:17+08:00。adjacent。context。
- 复核处置。2026-12-01T12:19:17+08:00。adjacent-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。adjacent。context。
- 复核处置。2026-12-01T13:12:53+08:00。adjacent-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。adjacent。context。
- 复核处置。2026-12-01T13:28:51+08:00。adjacent-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。adjacent。context。
- 复核处置。2026-12-01T13:49:26+08:00。adjacent-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。adjacent。context。
- 复核处置。2026-12-01T14:09:15+08:00。adjacent-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。adjacent。context。
- 复核处置。2026-12-01T14:23:47+08:00。adjacent-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。adjacent。context。
- 复核处置。2026-12-01T14:55:42+08:00。adjacent-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。adjacent。context。
- 复核处置。2026-12-01T15:28:53+08:00。adjacent-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。adjacent。context。
- 复核处置。2026-12-01T16:05:31+08:00。adjacent-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。adjacent。context。
- 复核处置。2026-12-01T16:29:23+08:00。adjacent-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。adjacent。context。
- 复核处置。2026-12-01T16:47:48+08:00。adjacent-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。adjacent。context。
- 复核处置。2026-12-01T17:09:43+08:00。adjacent-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。adjacent。context。
- 复核处置。2026-12-01T17:34:30+08:00。adjacent-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。adjacent。context。
- 复核处置。2026-12-01T17:55:33+08:00。adjacent-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。adjacent。context。
- 复核处置。2026-12-01T18:29:48+08:00。adjacent-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。adjacent。context。
- 复核处置。2026-12-01T18:53:03+08:00。adjacent-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。adjacent。context。
- 复核处置。2026-12-01T19:25:04+08:00。adjacent-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。adjacent。context。
- 复核处置。2026-12-01T19:45:39+08:00。adjacent-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。adjacent。context。
- 复核处置。2026-12-01T20:02:50+08:00。adjacent-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。adjacent。context。
- 复核处置。2026-12-02T13:53:41+08:00。adjacent-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。adjacent。context。
- 复核处置。2026-12-02T14:07:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。adjacent。context。
- 复核处置。2026-12-02T14:25:20+08:00。adjacent-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。adjacent。context。
- 复核处置。2026-12-02T15:30:32+08:00。adjacent-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。adjacent。context。
- 复核处置。2026-12-02T16:30:27+08:00。adjacent-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。adjacent。context。
- 复核处置。2026-12-02T16:54:29+08:00。adjacent-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。adjacent。context。
- 复核处置。2026-12-02T17:21:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。adjacent。context。
- 复核处置。2026-12-02T18:08:08+08:00。adjacent-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。adjacent。context。
- 复核处置。2026-12-02T19:04:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P19 · Exponential periods and o-minimality

- 原件。arXiv:2007.08280v4 (2025)。PDF 物理页 1, 2, 6。SHA-256 c482d3abac6921cb919c27b626a95dbe0ddd03e55a3874ef13ccf5ec27ee998f。
- exponential periods。Theorem 0.1 / Theorem 12.4。在 k 对 k∩R 代数的条件下，证明 naive、cohomological 与 exponential-Nori 三类指数周期一致，并把实虚部表成相应 o-minimal 可定义集的体积。
- 版本与引用。等价证明依赖快速衰减同调、twisted de Rham 比较和可定义三角剖分；这是对象刻画，不提供 γ 的近似或无理性判据。 仅检查主定理和技术障碍说明，未逐一审计比较定理的所有前提。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第六批定向筛选。adjacent。Theorem 0.1 classifies several notions of exponential period under k algebraic over k intersect R, and the paper explains its rapid-decay/de Rham comparison dependencies. This is an object-characterisation result; no gamma representation, denominator statement, or small linear form follows from it. 定位。Theorem 0.1, physical p. 2; technical comparison dependencies, physical pp. 6--7; Theorem 12.4, physical p. 69.。全卷 72 页。 后续条件。An explicit exponential-period representation of the target and an independent arithmetic approximation/denominator mechanism.

- 复核记录。2026-12-01T09:34:22+08:00。adjacent。context。
- 复核处置。2026-12-01T09:34:22+08:00。adjacent-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The local preprint Theorem 0.1 and Theorem 12.4 identify several notions of exponential periods. It supplies an object-characterisation framework only. No verified Euler-constant exponential-period representation, denominator mechanism, or small integer linear form follows for the installed route.。版本 Archived arXiv:2007.08280v4 (2025), 72 pages. The arXiv record states that the article is to appear in Annales de l'Institut Fourier.。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T09:58:09+08:00。adjacent。context。
- 复核处置。2026-12-01T09:58:09+08:00。adjacent-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。Theorem 0.1 and Theorem 12.4 classify exponential-period notions only. No verified exponential-period representation of gamma, denominator mechanism, or small integer linear form is present. the newly added Gregory enclosure is independent finite-interval machinery and does not satisfy those arithmetic gates.。版本 Archived arXiv:2007.08280v4 (2025), 72 pages. The arXiv record states that the article is to appear in Annales de l'Institut Fourier.。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T10:16:52+08:00。adjacent。context。
- 复核处置。2026-12-01T10:16:52+08:00。adjacent-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。Theorem 0.1 and Theorem 12.4 classify exponential-period notions only. No verified exponential-period representation of gamma, denominator mechanism, or small integer linear form is present. the newly added Gregory enclosure is independent finite-interval machinery and does not satisfy those arithmetic gates. Wave 36 refresh: the added Farey/Stern--Brocot helper is a finite, constant-agnostic denominator certificate and neither adopts nor changes this source use.。版本 Archived arXiv:2007.08280v4 (2025), 72 pages. The arXiv record states that the article is to appear in Annales de l'Institut Fourier.。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T10:40:04+08:00。adjacent。context。
- 复核处置。2026-12-01T10:40:04+08:00。adjacent-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。The reread source classifies exponential-period notions, but the current gamma route has no verified exponential-period representation, denominator mechanism, or small integer linear form. The signed Gregory enclosure is finite interval machinery and does not bridge those gates.。版本 Archived arXiv:2007.08280v4 (2025), 72 pages. the arXiv record says the article is to appear in Annales de l'Institut Fourier.。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T11:03:19+08:00。adjacent。context。
- 复核处置。2026-12-01T11:03:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Rehashed the preprint and reread Theorems 0.1 and 12.4. It compares notions of exponential period through rapid-decay and de Rham constructions. No verified exponential-period realization, denominator mechanism, or small integer linear form for gamma is supplied.。版本 Commelin, Habegger and Huber, arXiv:2007.08280v4 (2025), 72-page preprint.。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Exponential-period/o-minimality framework adjacent to Euler gamma. it supplies no gamma approximation or arithmetic linear-form construction.。版本 Commelin, Habegger and Huber, arXiv:2007.08280v4 (2025-03-28).。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T12:01:01+08:00。adjacent。context。
- 复核处置。2026-12-01T12:01:01+08:00。adjacent-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Rehashed the 72-page preprint and reread Theorems 0.1 and 12.4. It compares notions of exponential period through rapid-decay and de Rham constructions, but supplies no verified exponential-period realization of gamma, denominator mechanism, or small integer linear form. The finite prime-power detector does not bridge those gates.。版本 Commelin, Habegger and Huber, arXiv:2007.08280v4 (2025), 72-page preprint. arXiv records it as to appear in Annales de l’Institut Fourier.。页码或卷页 72。 [主来源](https://arxiv.org/abs/2007.08280)

- 复核记录。2026-12-01T12:19:17+08:00。adjacent。context。
- 复核处置。2026-12-01T12:19:17+08:00。adjacent-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。adjacent。context。
- 复核处置。2026-12-01T13:12:53+08:00。adjacent-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。adjacent。context。
- 复核处置。2026-12-01T13:28:51+08:00。adjacent-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。adjacent。context。
- 复核处置。2026-12-01T13:49:26+08:00。adjacent-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。adjacent。context。
- 复核处置。2026-12-01T14:09:15+08:00。adjacent-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。adjacent。context。
- 复核处置。2026-12-01T14:23:47+08:00。adjacent-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。adjacent。context。
- 复核处置。2026-12-01T14:55:42+08:00。adjacent-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。adjacent。context。
- 复核处置。2026-12-01T15:28:53+08:00。adjacent-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。adjacent。context。
- 复核处置。2026-12-01T16:05:31+08:00。adjacent-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。adjacent。context。
- 复核处置。2026-12-01T16:29:23+08:00。adjacent-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。adjacent。context。
- 复核处置。2026-12-01T16:47:48+08:00。adjacent-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。adjacent。context。
- 复核处置。2026-12-01T17:09:43+08:00。adjacent-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。adjacent。context。
- 复核处置。2026-12-01T17:34:30+08:00。adjacent-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。adjacent。context。
- 复核处置。2026-12-01T17:55:33+08:00。adjacent-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。adjacent。context。
- 复核处置。2026-12-01T18:29:48+08:00。adjacent-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。adjacent。context。
- 复核处置。2026-12-01T18:53:03+08:00。adjacent-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。adjacent。context。
- 复核处置。2026-12-01T19:25:04+08:00。adjacent-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。adjacent。context。
- 复核处置。2026-12-01T19:45:39+08:00。adjacent-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。adjacent。context。
- 复核处置。2026-12-01T20:02:50+08:00。adjacent-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。adjacent。context。
- 复核处置。2026-12-02T13:53:41+08:00。adjacent-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。adjacent。context。
- 复核处置。2026-12-02T14:07:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。adjacent。context。
- 复核处置。2026-12-02T14:25:20+08:00。adjacent-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。adjacent。context。
- 复核处置。2026-12-02T15:30:32+08:00。adjacent-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。adjacent。context。
- 复核处置。2026-12-02T16:30:27+08:00。adjacent-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。adjacent。context。
- 复核处置。2026-12-02T16:54:29+08:00。adjacent-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。adjacent。context。
- 复核处置。2026-12-02T17:21:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。adjacent。context。
- 复核处置。2026-12-02T18:08:08+08:00。adjacent-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。adjacent。context。
- 复核处置。2026-12-02T19:04:19+08:00。adjacent-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P21 · Algebraic independence of the exponential and Weierstrass ℘-functions

- 原件。arXiv:2609.15294v1 (2026-09-14)。PDF 物理页 1, 2, 3。SHA-256 8ababca8ca341314e929a25f4b89030bbafe8935356a6329349b4cbb014423f8。
- semi-elliptic algebraic independence。Theorem 0.1; §§1–2。对具有代数不变量且有 CM 的格，若 t_i 在 Q 上、p_j 在端同态域上分别线性无关且均代数，则 e^{t_i} 与 ℘(p_j) 合在一起代数无关。
- 条件或证据待查。预印本证明诉诸相应 1-motive 的幂零根 Lie 代数的 Tannakian 描述，并且 CM 与输入的代数性不可删去。 仅检查 v1 的主定理和开头证明路线；未独立复核所引 1-motive Lie 代数结果，也与 γ 无直接连接。
- 第六批定向筛选。adjacent。The preprint states algebraic independence of selected exponential and Weierstrass values under algebraic invariants, CM, and linear-independence hypotheses. The target constants and hypotheses are disjoint from Euler's constant, and its proof route is through the stated 1-motive/Tannakian decomposition plus imported classical results. 定位。Theorem 0.1 and hypotheses, physical pp. 1--3; imported Philippon--Wüstholz and Lindemann--Weierstrass inputs, physical p. 2.。全卷 12 页。 后续条件。A target-specific bridge to the allowed exponential/elliptic values, or a separately checked theorem for a representation of Euler's constant.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。-。
- 处置依据。adjacent context. no finite reusable component for the installed mathematics-skill contracts。版本 arXiv:2609.15294v1。页码或卷页 12。 [主来源](https://arxiv.org/abs/2609.15294)

## P25 · Sur la nature arithmétique des valeurs de fonctions modulaires

- 原件。Astérisque 245 (1997), pp. 105–140。PDF 物理页 1, 2, 3。SHA-256 b59b4644da9387d5144bb357609c0c656518bf37fd032be6af24fb7e293d0eb0。
- modular-function transcendence survey。Introduction; Théorème 1。综述 Schneider 的代数点 j 值定理、Mahler 型问题与 Ramanujan Eisenstein 级数值的超越度结果。
- 版本与引用。它主要转述 Schneider、Barré-Sirieix–Diaz–Gramain–Philibert 与 Nesterenko 的定理；没有 γ 的线性形式或误差尺度。 目标读段为引言与第一定理；未核对全部历史引文版本。
- 第六批定向筛选。citation。The checked pages are a Bourbaki survey introduction and a statement of Schneider's algebraic-point j-value theorem. Its modular-function results are attributed to the cited primary works and provide no Euler-constant approximation or linear-form tool. 定位。Survey identity, physical p. 1; introduction and Schneider theorem, physical pp. 2--3.。全卷 37 页。 后续条件。If modular-function transcendence is needed, use the cited primary theorem with matching hypotheses.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。Published survey identity and Schneider-theorem citation scope checked. It does not provide an Euler-constant linear-form or approximation procedure.。版本 Astérisque 245 (1997), 105–140. The archived survey is 37 physical pages.。页码或卷页 37。 [主来源](https://www.numdam.org/item/AST_1997__245__105_0/)

## P27 · On the criteria for linear independence of Nesterenko, Fischler and Zudilin

- 原件。arXiv:0912.4904v1; Chamchuri J. Math. 1 (2009)。PDF 物理页 1, 2, 3。SHA-256 3afe3013c605a88ac90c5b8b7d6e2df25b08f139c19ffc9fbea2593aa92e0e5e。
- integer linear-form criteria。Theorems 1.1–1.2; §2。给出 Siegel、Nesterenko 及 Fischler–Zudilin 型整数线性形式判据：系数高度与非零值的双侧指数控制可推出目标数的 Q 线性维数下界。
- 构件候选。应用必须对同一无穷序列证明整系数、下界和上界，以及 σ(n+1)/σ(n)→1；仅有数值小余项或有限秩不能代入。 尚未把任一 γ 构造验证为满足该判据；后续应只蒸馏明确版本及必要量词。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。adopt。Published article; its proof gives a concrete Minkowski convex-body bound on coefficient/linear-form parameters. The adopted interface records only this finite-dimensional criterion. 后续条件。For a new instance, provide integer coefficient forms, nonvanishing values, growth bounds A_n,B_n,Q_n, and the rank/number-of-forms parameters.
- 已采用方法。物理页 1, 4, 5, 6, 7。Integer linear forms with the source's A_n, B_n, Q_n and rank hypotheses yield the stated quantitative coefficient lower bound via a Minkowski body. [方法说明](../../../math-integer-linear-form-rates/references/wave5-c08-01-nesterenko-fischler-zudilin.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。citation。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b,math-integer-linear-form-rates@c180d8768d13fb8115d9bdedf1a1f43d40b2781aacf78cebbc1ded39438552f6。
- 处置依据。原件哈希与 13 个物理页一致。正式版本为 Chamchuri J. Math. 1 (2009) 1–13，arXiv:0912.4904v1；仅核对线性形式判据的版本与引文，不将其作为 γ 构造或已复核的维数结论。 原件哈希与 13 个物理页一致。正式版本为 Chamchuri J. Math. 1 (2009) 1–13，arXiv:0912.4904v1；仅核对线性形式判据的版本与引文，未把有限数值余项或有限秩误作其无穷序列假设。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6,math-integer-linear-form-rates@c180d8768d13fb8115d9bdedf1a1f43d40b2781aacf78cebbc1ded39438552f6。
- 处置依据。R73 rehashed the recovered 13-page PDF; its front page identifies arXiv:0912.4904v1 and Chamchuri Journal of Mathematics 1 (2009), 1--13. The current index records it only as a source for named integer-linear-form criteria, so the prior version/bibliographic citation remains citation-only and does not certify a gamma construction or a dimension conclusion.

## P28 · A geometric introduction to transcendence questions on values of modular forms

- 原件。arXiv:2011.14401v1 (2020)。PDF 物理页 1, 2, 8。SHA-256 bf3017cb71ede0c21b94c0774ccc7a2009d9a43ab335df6bff9f8706ae2adb37。
- modular-form transcendence survey。Theorems 1.1, 3.1–3.2。讲解 Ramanujan 微分方程、Nesterenko 的代数独立性及其对 j 值和椭圆周期的解释。
- 版本与引用。主结论是对既有 Nesterenko 与 Mahler 型结果的说明，D-property/zero lemma 路线要求专门微分系统；未构造 γ 的所需对象。 未审计该讲义的完整证明草图和全部参考文献。
- 第六批定向筛选。citation。This is an expository source for Nesterenko, Mahler, and modular-form transcendence. The displayed results concern q, Eisenstein-series and modular values; the paper points readers to the primary source and supplies no target-specific gamma construction. 定位。Theorem 1.1 and exposition status, physical pp. 1--2; Theorems 3.1--3.2, physical p. 8.。全卷 27 页。 后续条件。Use the underlying primary theorem only after matching a target object to its differential-system hypotheses.

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。-。
- 处置依据。expository account of modular-form transcendence results whose differential-system and zero-lemma hypotheses have no instantiated Euler-constant object。版本 arXiv:2011.14401v1 (2020)。页码或卷页 27。 [主来源](https://arxiv.org/abs/2011.14401v1)

## P29 · Linear independence measures for Chowla–Selberg periods

- 原件。4-page author addendum; formal publication/version unverified。PDF 物理页 1, 2, 3。SHA-256 6c378e7a1b03e0f1be1018a2110621af4a7395bbdd49fd2dc8f9504079862d0c。
- simultaneous hypergeometric Padé。Abstract; Theorem 1。对四组特定 (D,d)，由 3F2 的同时 Padé 逼近给出 1、π√d、Ω_D/π、π/Ω_D 的整数线性形式下界，指数 μ_{D,d} 明确。
- 版本与引用。论证实质依赖作者早先论文的 Ramanujan 型 1/π 公式、显式同时 Padé 构造和 Chowla–Selberg CM 评价；参数表不是一般模板。 未复核所引旧论文的 Padé 系数和渐近估计；与 γ 仅有方法类比。
- 相关入口。[math-gamma-multiple-laguerre-approximants](../../../math-gamma-multiple-laguerre-approximants/SKILL.md)。
- 第六批定向筛选。adjacent。Theorem 1 gives an explicit four-constant linear-independence measure for four listed (D,d) pairs, from simultaneous Pade approximants to 3F2. The note declares itself an addendum to its 2005 source and says its arithmetic proof must be adapted for f2, so the present four pages do not independently establish a reusable general Pade/integrality interface. Its constants are Chowla--Selberg periods and pi, not Euler's constant. 定位。Abstract and dependence on [10], physical p. 1; Theorem 1 and denominator caveat, physical p. 2; explicit CM evaluations, physical p. 3.。全卷 4 页。 后续条件。Read and verify the cited 2005 Pade construction, its modified denominator proof for f2, and a separate Euler-constant specialization before adoption.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@65596530c0ef9f7484363c9594a39d0ac59f413b07d74f135ff1f674d66620f1。
- 处置依据。Specific Chowla-Selberg Padé measure. cited denominator proof is not a Gamma specialization.。版本 arXiv:2508.17738 (local four-page author addendum)。页码或卷页 4。 [主来源](https://arxiv.org/abs/2508.17738)

- 复核记录。2026-12-01T19:25:04+08:00。adjacent。context。
- 复核处置。2026-12-01T19:25:04+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@adc4e3a13a713d061f418cbd08089e71c3357f0def4e77dae74b9f15eda25593。
- 处置依据。对已发表的有限和补入明确的素数单位、进位与实际约分检验，保留已有归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。adjacent。context。
- 复核处置。2026-12-01T19:45:39+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@fe685736aac5c5078efb9aef119ae2ebb8356babea2f1d2ac4b410c142e59104。
- 处置依据。补入未乘阶乘的余项插值及固定素数幂平移的实际赋值，保留发表版有限和归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。adjacent。context。
- 复核处置。2026-12-01T20:02:50+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@42306431a44bfef716f12ff68607d66d5bf5b3ccf44b7c33351d36ab19518a21。
- 处置依据。补入可验尾的阶乘系数和四项倒数修正，保持有限 type-I 对的已发表归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。adjacent。context。
- 复核处置。2026-12-02T13:53:41+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@8f427d874ef47944c2db84739b75ddcabf2b975236009f6839ae5f8854917c5e。
- 处置依据。验证共同素数筛的实际模证书及高高度尾项，已发表有限和归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。adjacent。context。
- 复核处置。2026-12-02T14:07:19+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@c6269e01792e94f88956f2493b42a8b104c41116247a4bb76e5cdaf2856897f7。
- 处置依据。实际复算两高度行列式和相位块，保留在用的已发表 Laguerre 归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。adjacent。context。
- 复核处置。2026-12-02T14:25:20+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@1424cb96f88ddac376ece9b922de0f5d65353ab423eee81a4032fde798e95ec3。
- 处置依据。复算导数格的本原化、完整素数幂预算与有限整数形式，原逼近归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:44:09+08:00。adjacent。context。
- 复核处置。2026-12-02T14:44:09+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@03bc7ff9582829960602df4147260f2f87a98d1e51d74ca8fd79c20e1b975f22。
- 处置依据。核对斜率最小提升和两指标的整数格求和，保留既有有理逼近与余项归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。adjacent。context。
- 复核处置。2026-12-02T16:30:27+08:00。adjacent-reviewed。math-gamma-multiple-laguerre-approximants@c525871cf8b3563b5ed0065a2d7a93644925179c6a47090abe7ed5be5db1b9af。
- 处置依据。从已提供的相邻和格计算双向嵌入与最近整数，核对已有有限和接口及假设。此条沿用该来源既有版本、定位及数学用途。

## P31 · La fonction zêta de Riemann prend une infinité de valeurs irrationnelles aux entiers impairs

- 原件。arXiv:math/0008051v1 (2000)。PDF 物理页 1, 2, 3, 4。SHA-256 f9921534f4a2fc32b4579ed01e9791db3b8b2b8545f669385efd4957eaf927c6。
- odd-zeta hypergeometric linear forms。Lemme 1; §3 proof of Théorème 1。构造 S_n(1) 的有理函数级数并利用对称性消去偶 ζ，清分母后得到奇 ζ 的整数线性形式；结合 Nesterenko 判据给出维数至少按 log(a) 增长。
- 构件候选。结论同时需要偏分式恒等式、积分/鞍点渐近、LCM 整性和判据的两侧尺度；该论文不涉及 γ。 尚未提取可执行的通用参数化或复核所有引理的渐近常数。
- 第五批定向筛选。adopt。The four-page preprint contains the stated linear-form construction, integrality normalization, and the Nesterenko-criterion deduction. The adoption is limited to its displayed lower-dimension-bound parameter transfer. 后续条件。For reuse, independently provide the rational functions, integer normalization, asymptotic alpha/beta bounds, and a valid linear-independence criterion invocation.
- 已采用方法。物理页 1, 2, 3, 4。The supplied normalized zeta linear forms and asymptotic alpha/beta estimates feed a Nesterenko-style lower bound for the rational span dimension. [方法说明](../../../math-integer-linear-form-rates/references/wave5-c08-01-rivoal-odd-zeta.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-statement-rechecked。math-integer-linear-form-rates@c180d8768d13fb8115d9bdedf1a1f43d40b2781aacf78cebbc1ded39438552f6。
- 处置依据。重新计算 SHA-256 后一致。实际读取 arXiv:math/0008051v1 全 4 页：第 1 页为奇 ζ 值无穷多个无理的定理摘要，第 3 页给出偶 ζ 消去的对称性，第 4 页给出 d_n 幂次的整性推导。路线卡仅记录这一来源的规范化奇 ζ 线性形式、整数化、渐近参数与 Nesterenko 判据接口；不把形状本身视为任意新线性形式的结论。

## P32 · Irrationalité d’une infinité de valeurs de la fonction zêta aux entiers impairs

- 原件。2002 scan; authors Keith Ball and Tanguy Rivoal; formal publication/version unverified。PDF 物理页 1, 2。SHA-256 53b13a8f8c6db6fe97085f92e8c6831060e970ff61124e858ff85c10f0a10a57。
- odd-zeta simultaneous Padé linear forms。Introduction; Théorèmes 1–2。证明 δ(a)=dim_Q⟨1,ζ(3),…,ζ(a)⟩ 至少为 (1/3)log a，并渐近达到 log(a)/(1+log 2)；还给出某奇 j≤169 使 1、ζ(3)、ζ(j) 线性无关。
- 构件候选。路线以 Nikishin 型多对数第一类 Padé、奇偶消去、分母控制与 Nesterenko 判据组成；每项缺失都不能推出维数下界。 只核对扫描件引言和两条主定理；尚未逐页复核后续 Padé 系数和渐近优化。
- 第五批定向筛选。unresolved。The assigned supplement's text encoding is not reliably extractable with the available bundled reader, so its difference from the preceding zeta source and its internal dependency chain cannot be established from this pass. 后续条件。Provide a searchable/OCR-clean copy or a publisher PDF; compare theorem statements, normalization, and proof dependencies against P31 before adoption.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The 17-page scanned Ball--Rivoal supplement is not reliably machine-readable in the available source copy, so neither its precise theorem normalization nor the Padé/integrality/asymptotic dependency chain was verified.。定位。Scan identity and stated introductory theorems; physical pp. 1--17。全卷 17 页。后续条件。A searchable authoritative copy or a manual page-verified transcription, followed by comparison with P31 and replay of the Padé coefficients, denominator control, and Nesterenko criterion.。
- 复核记录。2026-11-26T19:33:26+08:00。scoped-reference。statement。
- 本次依据。The author-hosted authoritative copy identifies the Ball--Rivoal Inventiones article and its odd-zeta dimension theorem. Its reusable rational-form, integer-normalization, asymptotic-rate, and Nesterenko-criterion interface is already exactly scoped in math-integer-linear-form-rates/references/wave5-c08-01-rivoal-odd-zeta.md。定位。Author PDF physical pp. 1--3: introduction and Theorem 1; published version Keith Ball--Tanguy Rivoal, Invent. Math. 146 (2001), 193--207. Existing installed reference gives the checked form and criterion scope。全卷 17 页。后续条件。For a new odd-zeta dimension claim, supply the source-specific rational forms, common-denominator/integrality proof, nonzero asymptotic bounds, and the exact Nesterenko parameters; the existing interface does not infer them from the theorem statement alone。

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-integer-linear-form-rates@c180d8768d13fb8115d9bdedf1a1f43d40b2781aacf78cebbc1ded39438552f6。
- 处置依据。Published citation/scope only: the introduction and Theorems 1-2 give odd-zeta span bounds. its simultaneous Pade, integrality and asymptotic interface is already scoped by wave5-c08-01-rivoal-odd-zeta.md.。版本 Invent. Math. 146 (2001), 193-207. Ball-Rivoal。页码或卷页 1-3 (of 17)。 [主来源](https://doi.org/10.1007/s002220100163)

## P36 · The Unbounded Denominators Conjecture

- 原件。arXiv:2109.09040v4 (2024-09-16)。PDF 物理页 1, 2, 3。SHA-256 9bffb12953db37d237e75451ed659219d955bf57d55da8dbc09ad888f62956ad。
- noncongruence modular forms。Theorem 1.0.1; Introduction。证明：具有整数 q^{1/N} 展开、有限指标群变换律且尖点亚纯的上半平面全纯函数必为某同余子群的模形式；等价地排除非同余模形式的有界分母。
- 版本与引用。证明需要算术 holonomicity、Nevanlinna 第二主定理、SL2(Z[1/p]) 同余子群性质及 Fuchsian 一致化；与 γ 的逼近对象不同。 未逐节审计 v4 的长证明或正式发表版本与 v4 的差异。
- 第六批定向筛选。adjacent。The checked preprint theorem proves the unbounded-denominators conjecture for functions with the exact modular transformation, q-expansion integrality, and cusp-meromorphic hypotheses. The arithmetic-algebraisation mechanism is tied to modular forms; no target gamma q-series satisfying those hypotheses is supplied. 定位。Theorem 1.0.1 and contrapositive, physical p. 2; arithmetic-algebraisation discussion, physical p. 3.。全卷 62 页。 后续条件。A concrete target q-series with all Theorem 1.0.1 hypotheses and a proof that its conclusion yields a relevant arithmetic statement.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。-。
- 处置依据。Treats the unbounded-denominators conjecture for modular forms and associated arithmetic geometry. it provides no certified Euler–Mascheroni approximation or transcendence step.。版本 arXiv:2109.09040v4。页码或卷页 62。 [主来源](https://arxiv.org/abs/2109.09040)

## P40 · Zur Approximation der Exponentialfunktion und des Logarithmus I

- 原件。K. Mahler, J. reine angew. Math. 166 (1931)。PDF 物理页 1。SHA-256 9396946fb3a6dad9c6ef85a4957c15cb0aa0a64636f692fb87596aecd7c639f5。
- classical exponential-logarithm approximation。title page。Mahler 关于指数函数与对数逼近的第一部分，扫描首页确认论文身份与期刊卷年。
- 版本与引用。本轮只核对身份，未提取定理及其假设；不能据此把经典逼近法转写为 γ 的无理性工具。 扫描文字不可机器提取，未审阅正文公式和版本关系。
- 第六批定向筛选。hold。The physical PDF is a scan. Visual inspection of physical p. 1 verifies Mahler's 1931 Part I bibliographic identity, but no theorem, auxiliary function, error estimate, or hypotheses were transcribed and checked from the actual scan. 定位。Title page, physical p. 1 (image scan).。全卷 20 页。 后续条件。A searchable authoritative text or a manually transcribed, page-verified theorem and proof segment with its approximation and integrality conditions.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The 20-page Mahler Part I source is an image scan. Physical p. 1 establishes bibliographic identity only; no theorem, auxiliary function, error bound, or integrality condition was transcribed and checked.。定位。Title page, physical p. 1。全卷 20 页。后续条件。A searchable authoritative text or manually transcribed, page-verified lemma chain with approximation and coefficient-arithmetic hypotheses.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The official EMS reprint makes the original Part I legible: original printed p. 118 (the assigned scan physical p. 1) states the exponential/logarithm--Liouville algebraic-independence theorems. The adopted interface preserves every input restriction and makes no Euler-gamma inference。定位。Assigned original physical p. 1 = printed p. 118; authoritative EMS reprint p. 282 reproduces that page, and p. 281 gives the editorial statement summary. Original: J. Reine Angew. Math. 166 (1931), 118--136; reprint: Documenta Math. Mahler Selecta (2019), 281--314。全卷 20 页。后续条件。A caller must prove algebraicity and Q-linear independence of the exponent parameters and prove the Liouville property; no arbitrary logarithm or Euler constant is admitted。
- 已采用构件。物理页 1。Qualitative algebraic independence only for the stated algebraic/Q-linearly independent exponent parameters or the stated real rational logarithm/pi, together with a proven Liouville number. [方法说明](../../../math-exponential-logarithm-algebraic-independence/references/mahler-part-i-independence.md)。

## P40 · Zur Approximation der Exponentialfunktion und des Logarithmus II

- 原件。K. Mahler, J. reine angew. Math. 166 (1932)。PDF 物理页 1。SHA-256 1f366a2b5f4f23504dd60143087fab95784aa6380ffa4b61530a79afea9f120f。
- classical exponential-logarithm approximation。title page / §IV opening。Mahler 第二部分；扫描首页确认其为同题第二篇及期刊来源。
- 版本与引用。本轮没有逐式核对该部分的辅助函数或误差界，故不能采用为可复用构造。 仅核对可见首页；正文 OCR 不可用，定理编号与适用范围未验证。
- 第六批定向筛选。hold。The physical PDF is a scan. Visual inspection of physical p. 1 verifies Mahler's 1932 Part II identity and the opening of Section IV, but the displayed definitions have not been fully transcribed, and no applicable error/integrality theorem has been verified. 定位。Part II title and Section IV opening, physical p. 1 (image scan).。全卷 14 页。 后续条件。A searchable authoritative text or a manually transcribed and checked lemma chain, including coefficient arithmetic and asymptotic hypotheses.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。The 14-page Mahler Part II source is an image scan. Its title and Section IV opening are visible, but definitions and an applicable error/integrality theorem have not been completely transcribed.。定位。Title and Section IV opening, physical p. 1。全卷 14 页。后续条件。A searchable authoritative text or manually transcribed and checked lemma chain, including coefficient arithmetic and asymptotic hypotheses.。
- 复核记录。2026-11-26T19:33:26+08:00。adopted-local。component。
- 本次依据。The official EMS reprint makes the original Part II legible. Its preceding proof (original p. 149) gives a lower bound with exponent lambda_0 and derives lambda_0<=K^q; hence the adopted statement is |R|>=C(q)H^(-K^q) for nonzero integer-coefficient polynomials at a real rational logarithm or 2pi i. It does not copy the ambiguous/reversed displayed inequality glyph in Satz 5。定位。Assigned original physical p. 14 = printed p. 150; authoritative EMS reprint p. 313/original p. 149 derives lambda_0<=K^q, and p. 314/original p. 150 displays Satz 5. Original: J. Reine Angew. Math. 166 (1932), 137--150; reprint: Documenta Math. Mahler Selecta (2019), 281--314。全卷 14 页。后续条件。A caller must provide a permitted exact z and a nonzero integer-coefficient polynomial; denominator clearing must be separately tracked. This theorem supplies no numerical values for K or C(q), no general logarithm interface, and no Euler-gamma application。
- 已采用构件。物理页 13, 14。Non-effective lower bound |P(z)|>=C(q)H^(-K^q) only for integer-coefficient P and exactly a real rational logarithm or 2pi i; constants remain existential and it is not a finite numerical certificate. [方法说明](../../../math-exponential-logarithm-algebraic-independence/references/mahler-part-ii-polynomial-lower-bound.md)。

## P40 · On the approximation of π

- 原件。K. Mahler, Proc. Koninkl. Nederl. Akad. Wetensch. Ser. A 56 (1953)。PDF 物理页 1。SHA-256 d5de265eef39bf88389041f65e84e29b9e084ee10462507c16795c81ea10108f。
- classical irrationality-measure approximation。Theorem 1。定理在有理或代数 α 的条件下，构造有整数系数的多项式并由关于 log(z) 的恒等式导出 π 的近似/无理性测度型界。
- 版本与引用。其结论依赖该多项式族的非零性和明确高度、余项估计；论文对象为 π/对数而非 γ。 只核对首页定理陈述，未复核后续常数和完整证明。
- 第六批定向筛选。adjacent。Visual inspection of physical p. 1 confirms Mahler's pi-approximation setup: under its displayed logarithmic-size condition it constructs integer-coefficient polynomials and an identity involving log z to obtain pi bounds. It is a pi/log construction, and no Euler-constant analogue or its required nonzero/height/remainder proof is supplied. 定位。Opening lemma and log-identity setup, physical p. 1 (image scan).。全卷 13 页。 后续条件。A target-specific construction with verified determinant nonvanishing, coefficient heights, and remainders after replacing the logarithm/pi identity.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。-。
- 处置依据。Mahler's pi/logarithm approximation construction. no Euler-constant analogue, determinant nonvanishing, height, or remainder transfer is provided.。版本 Mahler, Proc. Ser. A 56=Indag. Math. 15 (1953), 30–42. authorized EMS reprint (2019)。页码或卷页 13。 [主来源](https://doi.org/10.4171/DMS/8/31)

## P42 · The Irrationality Measure of Pi is at most 7.103205334137...

- 原件。arXiv:1912.06345v2 (2020-01-08)。PDF 物理页 1, 2, 3, 13。SHA-256 b922ee68a427ad5b74617bd2ac6b6a549824eb2d5a8c97eed0d34b2de984155f。
- π irrationality measure via complex integrals。Abstract; Part I strategy; final bound。以 Salikhov 型复路径积分、偏分式与鞍点估计构造 A_n+B_nπ，并在整数化后得到 μ(π)≤7.103205334137…；末页给出该常数计算。
- 版本与引用。严格结论依赖积分恒等式、整数性、LCM 增长和所有鞍点/系数界，Maple 仅用于发现而非替代证明。 未复核 Maple 包或全文鞍点分析，且没有 γ 的直接迁移。
- 相关入口。[math-openai-arithmetic-determinants](../../../math-openai-arithmetic-determinants/SKILL.md)。
- 第65轮限定用途。用正式发表的圆周率无理性指数上界排除稀疏 Laguerre 相位的坏区间。[Laguerre 入口](../../../math-gamma-multiple-laguerre-approximants/SKILL.md) · [相位构件](../../../math-gamma-multiple-laguerre-approximants/references/wolfs-power-phase-r115.md)。
- 第六批定向筛选。adjacent。The paper's checked pages give a pi-specific Salikhov complex-integral strategy, its LCM/integrality scaling, and the final asymptotic ratio. Its computer-generated discovery route is explicitly distinguished from the human proof; no Euler-constant integral, arithmetic scaling, or saddle analysis is present, so it is not a nonduplicate gamma tool. 定位。Abstract and scope, physical p. 1; general linear-form strategy, p. 2; Salikhov integral/integrality scheme, p. 3; final integral forms and asymptotics, p. 13.。全卷 13 页。 后续条件。A gamma-specific contour/integral identity and fully verified coefficient integrality, common-divisor, nonzero, and saddle/remainder bounds.

- 复核记录。2026-12-01T11:36:25+08:00。adjacent。context。
- 复核处置。2026-12-01T11:36:25+08:00。adjacent-reviewed。math-openai-arithmetic-determinants@d3b3870aeaf4a7841a0dbc842b0a6f9ace2f8e99448dfdc0401f33a1de993eef。
- 处置依据。adjacent context only. the pi irrationality-measure paper is not a new determinant component beyond the installed arithmetic-determinant contract。版本 arXiv:1912.06345v2。页码或卷页 13。 [主来源](https://arxiv.org/abs/1912.06345)

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:07:19+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@c6269e01792e94f88956f2493b42a8b104c41116247a4bb76e5cdaf2856897f7,math-openai-arithmetic-determinants@d3b3870aeaf4a7841a0dbc842b0a6f9ace2f8e99448dfdc0401f33a1de993eef。
- 处置依据。Zeilberger–Zudilin，Moscow Journal of Combinatorics and Number Theory 9 (2020), 407–419, DOI 10.2140/moscow.2020.9.407。作者稿 v2 对应正式版。只用已发表的 \(\mu(\pi)<8\)，核对换元、缩放与指数 9 的矛盾，未重做原论文的复积分。 [正式版](https://doi.org/10.2140/moscow.2020.9.407)

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:25:20+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@1424cb96f88ddac376ece9b922de0f5d65353ab423eee81a4032fde798e95ec3,math-openai-arithmetic-determinants@d3b3870aeaf4a7841a0dbc842b0a6f9ace2f8e99448dfdc0401f33a1de993eef。
- 处置依据。复算导数格的本原化、完整素数幂预算与有限整数形式，原逼近归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:44:09+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:44:09+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@03bc7ff9582829960602df4147260f2f87a98d1e51d74ca8fd79c20e1b975f22,math-openai-arithmetic-determinants@d3b3870aeaf4a7841a0dbc842b0a6f9ace2f8e99448dfdc0401f33a1de993eef。
- 处置依据。核对斜率最小提升和两指标的整数格求和，保留既有有理逼近与余项归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:30:27+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@c525871cf8b3563b5ed0065a2d7a93644925179c6a47090abe7ed5be5db1b9af,math-openai-arithmetic-determinants@d3b3870aeaf4a7841a0dbc842b0a6f9ace2f8e99448dfdc0401f33a1de993eef。
- 处置依据。从已提供的相邻和格计算双向嵌入与最近整数，核对已有有限和接口及假设。此条沿用该来源既有版本、定位及数学用途。

## P44 · Arbeitsgemeinschaft: Arithmetic Holonomy Bounds and Applications to Irrationality

- 原件。Oberwolfach Report 14/2026。PDF 物理页 1, 7, 43, 49, 65。SHA-256 d62c6e89a2ee8afc7bd2dbc4a5f78f16c0e010f352fdcc08e9baaa0148998c9c。
- arithmetic holonomy bounds。Introduction; C.4 Theorem 0.1; C.6; D.1 Proposition 2.3。研讨报告说明 CDT 的 holonomy bound：在整数系数、φ 合成后单位圆内亚纯且 Q(x) 线性无关时，函数数目受边界重排积分/|φ′(0)| 控制；其具体应用是 1、ζ(2)、L(2,χ−3) 线性无关。
- 既有方法覆盖。报告的核心界和 L 值应用依赖其所引 Calegari–Dimitrov–Tang arXiv:2408.15403v2；把界移植到 γ 仍须另有 Apéry 数据、分母型、延拓、独立性和严格阈值。 核对的是报告的讲义版陈述与其明确预印本依赖，未独立验证 2408.15403v2 或为 γ 建立任一门槛。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:34:22+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The report studies the holonomy-bound proof for 1, zeta(2), and L(2, chi_-3). It has no gamma-specific construction and retains dependencies on the underlying arithmetic-holonomy work.。版本 Oberwolfach Report 14/2026, DOI 10.4171/OWR/2026/14, 70 pages. The archived report is the workshop exposition.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The report studies arithmetic-holonomy bounds for 1, zeta(2), and L(2, chi_-3), while relying on underlying arithmetic-holonomy work. It has no gamma-specific construction. the Gregory companion does not supply the required Apery data, continuation, or independence hypotheses.。版本 Oberwolfach Report 14/2026, DOI 10.4171/OWR/2026/14, 70 pages. The archived report is the workshop exposition.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:16:52+08:00。scoped-context-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The report studies arithmetic-holonomy bounds for 1, zeta(2), and L(2, chi_-3), while relying on underlying arithmetic-holonomy work. It has no gamma-specific construction. the Gregory companion does not supply the required Apery data, continuation, or independence hypotheses. Wave 36 refresh: the added Farey/Stern--Brocot helper is a finite, constant-agnostic denominator certificate and neither adopts nor changes this source use.。版本 Oberwolfach Report 14/2026, DOI 10.4171/OWR/2026/14, 70 pages. The archived report is the workshop exposition.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:40:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Published report citation/version checked. It treats arithmetic-holonomy bounds for 1, zeta(2), and L(2, chi_-3), with no gamma construction. signed Gregory intervals provide none of the needed Apéry data, continuation, or independence hypotheses.。版本 Oberwolfach Report 14/2026, DOI 10.4171/OWR/2026/14, 70 pages. archived workshop exposition.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Reread the introduction, C.4 Theorem 0.1, C.6 and D.1 Proposition 2.3. The report explains the 1, zeta(2), L-value argument while retaining its underlying arithmetic-holonomy dependencies. No gamma-specific construction is supplied by the current route.。版本 Arbeitsgemeinschaft: Arithmetic Holonomy Bounds and Applications to Irrationality, Oberwolfach Report 14/2026.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Published workshop exposition scoped to its 1, zeta(2), and L(2, chi_-3) argument. it supplies no gamma-specific construction and retains the cited arithmetic-holonomy dependencies.。版本 Arbeitsgemeinschaft: Arithmetic Holonomy Bounds and Applications to Irrationality, Oberwolfach Report 14/2026, DOI 10.4171/OWR/2026/14.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:01:01+08:00。scoped-context-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Published workshop exposition scoped to its 1, zeta(2), and L(2,chi_-3) argument and cited arithmetic-holonomy dependency. it supplies no gamma-specific construction, and the prime-power detector does not alter that boundary.。版本 Arbeitsgemeinschaft: Arithmetic Holonomy Bounds and Applications to Irrationality, Oberwolfach Report 14/2026, DOI 10.4171/OWR/2026/14.。页码或卷页 70。 [主来源](https://doi.org/10.4171/OWR/2026/14)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:19:17+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:12:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:28:51+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:49:26+08:00。scoped-context-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:09:15+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:23:47+08:00。scoped-context-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:55:42+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T15:28:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:05:31+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:29:23+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:47:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:09:43+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:34:30+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:55:33+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:29:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:53:03+08:00。scoped-context-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:25:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:45:39+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。context。
- 复核处置。2026-12-01T20:02:50+08:00。scoped-context-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。context。
- 复核处置。2026-12-02T13:53:41+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:07:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:25:20+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。scoped-reference。context。
- 复核处置。2026-12-02T15:30:32+08:00。scoped-context-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:30:27+08:00。scoped-context-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:54:29+08:00。scoped-context-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T17:21:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。context。
- 复核处置。2026-12-02T18:08:08+08:00。scoped-context-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T19:04:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。
