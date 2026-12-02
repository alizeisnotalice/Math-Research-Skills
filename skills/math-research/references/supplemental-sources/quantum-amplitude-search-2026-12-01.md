# 量子检索与振幅估计的本机文献

两组本机资料计 35 个原件路径。G02 和 Q20 的字节一致，以一条记录登记，所以共有 34 个原件身份。另有 22 个中文译本与对应原件配对。译本的字节与原件不同，单独保留译本关系。这里的页码采用本机 PDF 的物理页，文中另给印刷页时保留原标注。

采用的方法注明具体模型与限制。正式发表资料核对刊本身份与实际引用。调用本机预印本证明时查对应论证。硬件结果按实际实验条件用于引用。 [工具入口](../../../math-quantum-amplitude-search/SKILL.md)

## 算法和适用条件

### Q01 · Quantum Mechanics Helps in Searching for a Needle in a Haystack

- 原件。Lov K. Grover, “Quantum Mechanics Helps in Searching for a Needle in a Haystack,” *Physical Review Letters* 79 (1997), 325–328, [DOI](https://doi.org/10.1103/PhysRevLett.79.325). The local file is the published PRL layout. SHA-256 `b49aa04b015912a5e1a4d8cecfa0ac5eb70a8ecbd048dae81ae5b17734b52147`。
- 定位。pp. 1–2 define one marked item among (N) unstructured entries and the phase-oracle iterate.
- 用途与条件。The two-dimensional marked/unmarked rotation gives (O(\sqrt N)) oracle calls for one marked item. Black-box query complexity. A real application must count the reversible oracle and state-preparation costs.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#精确成功率)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-citation-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 4 页 PDF SHA-256 重算一致。作为正式发表版，仅核对题名、作者、期刊版式、卷 79 期 2（1997-07-14）、页 325--328 与 DOI 10.1103/PhysRevLett.79.325；首页的一标记无序表问题及 O(sqrt(N)) 查询表述与来源卡一致。未重审正式论文的完整证明，也不外推为门数或状态制备成本结论。

### Q02 · Tight Bounds on Quantum Searching

- 原件。Michel Boyer, Gilles Brassard, Peter Høyer, Alain Tapp, “Tight Bounds on Quantum Searching,” *Fortschritte der Physik* 46 (1998), 493–505, [DOI](https://doi.org/10.1002/(SICI)1521-3978(199806)46:4/5%3C493::AID-PROP493%3E3.0.CO;2-P). Local file is `quant-ph/9605034v1`. SHA-256 `badd64e3db8079ee2428fc9f869e202d584412b0a003be64464437019d252fde`。
- 定位。pp. 1–4 give the (t)-solution rotation and randomized exponential schedule. Theorems 3, 7 and 8 occur on pp. 4, 7 and 8 of the local PDF.
- 用途与条件。Exact success formula for a chosen iteration count, expected (O(\sqrt{N/t})) search when the positive (t) is unknown, approximate counting, and oracle lower bounds. The theorem needs a Boolean oracle and a promise that solutions exist for the search branch. The local preprint proof was read for these claims. The journal text was matched bibliographically, without byte comparison.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#未知标记率与定点放大)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 8 页 PDF SHA-256 重算一致，实际依赖的预印本为 quant-ph/9605034v1（首页 23 May 1996）。重读物理页 2--4 的二维迭代、t=N/4 单步成功和随机 j<m 的未知 t 调度（Theorem 3），页 7--8 的黑箱下界 Theorems 7--8；正式刊版只按 Fortschritte der Physik 46 (1998), 493--505、DOI 10.1002/(SICI)1521-3978(199806)46:4/5<493::AID-PROP493>3.0.CO;2-P 核对题录。实际运行现有精确脚本：p=1/4、j=1 得成功率 1，预算 [0,4] 的最早最优 j=1。仅适用于 Boolean 黑箱且搜索分支有解。

### Q03 · Quantum Amplitude Amplification and Estimation

- 原件。Gilles Brassard, Peter Høyer, Michele Mosca, Alain Tapp, “Quantum Amplitude Amplification and Estimation,” *Contemporary Mathematics* 305 (2002), 53–74, [DOI](https://doi.org/10.1090/conm/305/05215). Local file is `quant-ph/0005055v1`. SHA-256 `badedce80b0fe53e6cd93f915ce79c9680e375bb6565f83d2f572bc4114b0278`。
- 定位。pp. 1–5 formulate (A\lvert0\rangle), its good probability (a), and Theorems 2–3. The amplitude-estimation theorem is Theorem 12 on pp. 14–15.
- 用途与条件。Measurement-free (A) and (A^{-1}) support amplification in (O(1/\sqrt a)). Phase estimation of the Grover iterate estimates (a), supporting approximate counting. The statements require coherent access to (A,A^{-1}), and the good-state predicate. Finite-shot and noisy estimates require their own error model. The local preprint proof is the reviewed source.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#振幅估计与最小值)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 32 页 PDF SHA-256 重算一致，实际依赖的预印本为 quant-ph/0005055v1（首页 15 May 2000）。重读物理页 7--9 的 Q^j 二维旋转、Theorems 2--3 的无测量 A 与 A^{-1} 条件，及物理页 19--20 的 Theorem 12：M 次评估下的振幅估计误差界和 k=1 时至少 8/pi^2 的成功率；正式刊版仅按 Contemporary Mathematics 305 (2002), 53--74、DOI 10.1090/conm/305/05215 核对题录。有限 p=1/4,j=1 的精确成功率脚本输出为 1；不把该理想相干访问结果替代有限 shots 或噪声误差模型。

### Q04 · Grover’s Quantum Searching Algorithm Is Optimal

- 原件。Christof Zalka, “Grover’s Quantum Searching Algorithm Is Optimal,” *Physical Review A* 60 (1999), 2746–2751, [DOI](https://doi.org/10.1103/PhysRevA.60.2746). Local file is the published PRA layout. SHA-256 `3b90485fece653088120a6764d1c1c8d218a167ed52dfee7d999face33a50556`。
- 定位。pp. 1–2 state exact success optimality up to approximately (\pi\sqrt N/4) queries. pp. 4–5 treat measurements and parallel resources.
- 用途与条件。A sharp black-box benchmark for unique marked-item search and the standard parallelization limitation. The exact result is for the stated oracle model and a unique marked item. It does not compare implementation costs of structured oracles.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q05 · Opening the Black Box inside Grover’s Algorithm

- 原件。E. M. Stoudenmire, Xavier Waintal, “Opening the Black Box inside Grover’s Algorithm,” *Physical Review X* 14 (2024), 041029, [DOI](https://doi.org/10.1103/PhysRevX.14.041029). Local file is the published PRX layout. SHA-256 `2332ce7542e5ed1a83905c07c5275628c6bd00e74d435f9aa85c1adf32cd0f20`。
- 定位。pp. 1–3 distinguish abstract-oracle, source-code, and instance-information models.
- 用途与条件。A routing warning. Query-optimality concerns an opaque oracle. Structure exposed by an oracle circuit can permit a different classical algorithm, with a cost determined by simulating that circuit. This is neither a general classical simulation theorem nor a refutation of Grover query lower bounds. Retain the information-model qualification with every use.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q06 · Grover Algorithm with Zero Theoretical Failure Rate

- 原件。G. L. Long, “Grover Algorithm with Zero Theoretical Failure Rate,” *Physical Review A* 64 (2001), 022307, [DOI](https://doi.org/10.1103/PhysRevA.64.022307). Local file is the published PRA layout. SHA-256 `5759f997cb87c3fe2a6ce51cf60e8566c4999645d19320a75fb6a36a07074cf9`。
- 定位。pp. 1–2 give the equal phase rotation and its explicit angle in equation (7).
- 用途与条件。For a known single-target database size and integer iteration choice, matched selective phase rotations can hit the marked state with probability one. The exact phase requires the stated (N), target promise, and ideal gates. It does not solve the unknown marked-fraction problem.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q07 · Fixed-Point Quantum Search with an Optimal Number of Queries

- 原件。Theodore J. Yoder, Guang Hao Low, Isaac L. Chuang, “Fixed-Point Quantum Search with an Optimal Number of Queries,” *Physical Review Letters* 113 (2014), 210501, [DOI](https://doi.org/10.1103/PhysRevLett.113.210501). Local file is the published PRL layout. SHA-256 `59d2ee88ae2dfeb2bb295238f1234d60cb12e1ec9bc844c6b3e171b71f7d5ba8`。
- 定位。p. 1 gives the Chebyshev success expression and the width/query bounds in equations (1)–(3).
- 用途与条件。Given a lower bound on (\lambda) and a target failure tolerance (\delta^2), phased amplification supplies (P\ge1-\delta^2) with (O(\log(2/\delta)/\sqrt\lambda)) queries and a fixed-point guarantee over an expanding range. This is a bounded-error, lower-bound-on-λ construction. It does not promise monotonic success for every fixed λ at every prefix.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#未知标记率与定点放大)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-citation-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 5 页 PDF SHA-256 重算一致。作为正式发表 PRL 版，仅核对 Yoder--Low--Chuang、Physical Review Letters 113, 210501（2014-11-18）、DOI 10.1103/PhysRevLett.113.210501；首页摘要及式 (1)--(3) 的固定点、可调失败界和给定下界 lambda 的查询宽度叙述与来源卡一致。未重审全文证明。现有路由仍须输入可信 p 下界和完整配对相位序列，不能把它解释成每一前缀均单调成功。

### Q08 · A Quantum Algorithm for Finding the Minimum

- 原件。Christoph Dürr, Peter Høyer, “A Quantum Algorithm for Finding the Minimum,” `quant-ph/9607014v2`, [arXiv record](https://arxiv.org/abs/quant-ph/9607014). No final journal version was identified from the local source. SHA-256 `ff5c2ff71415e22f0ddf799b31e9b82d1990db9c1fc9d62ea2aabea5907e06cf`。
- 定位。pp. 1–2 state Theorem 1 and the threshold-update algorithm.
- 用途与条件。A minimum of (N) distinct ordered oracle values can be found with constant success probability in (O(\sqrt N)) value-oracle probes by repeatedly calling unknown-count search for a lower value. Ties need a specified tie rule. The local v2 proof is the actual reviewed source, and the result remains an oracle-query statement.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#振幅估计与最小值)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-statement-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 2 页 PDF SHA-256 重算一致，实际依赖的预印本为 quant-ph/9607014v2（首页 7 Jan 1999）。重读物理页 1 的严格较小阈值更新与 Theorem 1，和页 2 的 Lemmas 1--2：秩 r 的访问概率 1/r 及 O(sqrt(N)) 总期望查询。仅采用不同有序值、可逆比较及有解子搜索的 oracle-query 结论；并列、寄存器宽度、比较器、验证和截止重试必须由调用方另列。

### Q17 · Quantum speedup of Monte Carlo methods

- 原件。Ashley Montanaro, “Quantum speedup of Monte Carlo methods”, *Proceedings of the Royal Society A* 471, 20150301 (2015), DOI [10.1098/rspa.2015.0301](https://doi.org/10.1098/rspa.2015.0301). Local text matches the published article and arXiv `1504.06987`. SHA-256 `6e28168f33902c2c635e3cdc734cc1ecaad6f9837dabecd1221183edc52e816b`。
- 定位。Full local text inspected, Theorem 2.2 on PDF p. 5 and Theorems 2.5--2.6 following it.
- 用途与条件。Reusable theorem-level backend. Given coherent access to a unitary preparation algorithm `A`, its inverse, and a bounded-variance output transformation, the paper estimates a mean to additive error `epsilon` with soft-`O(sigma/epsilon)` uses, versus `O(sigma^2/epsilon^2)` independent samples. Amplitude estimation requires reflections, preparation and inverse access. Treat its Markov-chain and partition-function corollaries as separately conditional on their mixing and coherent-walk assumptions. Installable scoped reference for a future `quantum-monte-carlo-estimation` route.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#振幅估计与最小值)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-citation-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 20 页 PDF SHA-256 重算一致。作为正式发表版，仅核对 Montanaro、Proceedings of the Royal Society A 471 (2015), 20150301、DOI 10.1098/rspa.2015.0301 与首页刊物信息和标题；不以本机 PDF 的后改元数据代替版本证据。来源卡所保留的振幅估计后端仍严格要求可逆相干制备及其逆、方差/值域及截断条件，不能直接推广为任意经典 Monte Carlo 的端到端加速。

### Q18 · Grover Adaptive Search for Constrained Polynomial Binary Optimization

- 原件。Gilliam, Woerner and Gonciulea, “Grover Adaptive Search for Constrained Polynomial Binary Optimization”, *Quantum* 5, 428 (2021), DOI [10.22331/q-2021-04-08-428](https://doi.org/10.22331/q-2021-04-08-428), published form of arXiv `1912.04088v3`. SHA-256 `2f2713786dfe7d5490333b3cf6f8987dcb241684ef6628a4c983144de06fa129`。
- 定位。Full local text inspected, pp. 1--11. Sections 2--3 describe threshold oracles and the value-register construction.
- 用途与条件。A scoped oracle-compilation contract. For an explicitly encoded finite binary polynomial and constraints, build a reversible value register, compare with a current threshold, flag feasible improvements, then use adaptive amplitude amplification. Gate count depends on the monomial representation and arithmetic precision. The quadratic claim is relative to brute-force oracle queries and assumes efficient reversible oracle construction and fault-tolerant depth. Installable scoped reference for finite binary polynomial optimisation, subject to an explicit oracle-resource ledger.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#振幅估计与最小值)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-citation-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 11 页 PDF SHA-256 重算一致。作为正式发表的 Quantum 排版版，仅核对 Gilliam--Woerner--Gonciulea、Quantum 5, 428 (2021)、DOI 10.22331/q-2021-04-08-428；PDF metadata 的 quantumarticle 类与 2021-04-07 生成时间相符，来源卡关联的 arXiv:1912.04088v3 只作版本来源标识。未重审论文证明。路由仅保留有限二进制多项式的可逆值寄存器、严格阈值比较、反计算和资源账本接口，绝不把相对暴力枚举的查询二次优势写成无条件门级优势。

### G04 · Error tolerance in an NMR implementation of Grover’s fixed-point quantum search algorithm

- 原件。Li Xiao and Jonathan A. Jones, *Error tolerance in an NMR implementation of Grover’s fixed-point quantum search algorithm*, Phys. Rev. A 72, 032326 (2005), DOI [10.1103/PhysRevA.72.032326](https://doi.org/10.1103/PhysRevA.72.032326). SHA-256 `6b0924664ae76d31e6720226ad00baea7d4435594a00ee2f1cad4e3245c4ce06`。
- 定位。The local source declares arXiv `quant-ph/0504054v2`, 22 July 2005. Pages 1–2 give a recursive fixed-point operator on a four-item database. For one and two marked items it reports \(P_r=1-(3/4)^{3^r}\) and \(P_r=1-(1/2)^{3^r}\), while \(Q_r=(3^r-1)/2\). Pages 2–4 describe the two-spin NMR implementation and systematic pulse errors.
- 用途与条件。A fixed-point mode can encode the explicit recurrence and its query cost when the marked count is unknown. It cannot be routed as ordinary optimal Grover search when the marked count is known. Hardware data stay restricted to the two-qubit NMR experiment.
- 已采用方法。保留该来源的指定模型、误差和调用条件。 [调用说明](../../../math-quantum-amplitude-search/references/search-models.md#未知标记率与定点放大)
- 复核记录。2026-12-01T16:27:47+08:00。adopted-local。component。
- 本次依据。已绑定上列实际原文页。采用范围限于调用说明列出的理想模型和符号或算法接口。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-statement-rechecked。math-quantum-amplitude-search@8a88ad2295487f5833b77fd652e45b3520d26f8883662b62b5910db0a9eed2c8。
- 处置依据。实物 5 页 PDF SHA-256 重算一致。它是实际采用的预印本 quant-ph/0504054v2（首页明确 22 Jul 2005），已重读物理页 1--2：四项数据库的 π/3 递归定点算子、失败率的三次递推及查询数 Q_r=(3^r-1)/2。精确有限代数重算给出 p=1/4,r=1 时失败率 27/64、成功率 37/64、Q_r=1，p=1/2,r=2 时失败率 1/512、Q_r=4。范围仅为该递归构造和两量子比特 NMR 实验，不把它写成已知标记数时的最优 Grover 搜索。

## 门、工作比特与资源条件

### Q09 · Advantages of Using Relative-Phase Toffoli Gates

- 原件。Dmitri Maslov, “Advantages of Using Relative-Phase Toffoli Gates with an Application to Multiple Control Toffoli Optimization,” *Physical Review A* 93 (2016), 022311, [DOI](https://doi.org/10.1103/PhysRevA.93.022311). Local file is the published PRA layout. SHA-256 `080d63237a0689a9e4b4b617ffc436ea0ca8fb0723b6553e0f8809efa7a94d7a`。
- 定位。p. 1 fixes the relative-phase notion and resource objective. Propositions 1–3 are on pp. 4–5.
- 用途与条件。Circuit identities permit particular multiple-control Toffoli patterns to be replaced by relative-phase versions while preserving the enclosing unitary, reducing specified CNOT, (T), or ancilla costs. A relative-phase replacement is valid only in the identities’ stated surrounding circuit context. It is not a free substitute for every Toffoli occurrence.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q10 · Applying Grover’s Algorithm to AES: Quantum Resource Estimates

- 原件。Markus Grassl, Brandon Langenberg, Martin Roetteler, Rainer Steinwandt, “Applying Grover’s Algorithm to AES: Quantum Resource Estimates,” *PQCrypto 2016*, LNCS 9606, 29–43, [DOI](https://doi.org/10.1007/978-3-319-29360-8_3). Local file is `arXiv:1512.04965v1`. SHA-256 `67d70b60601ea51631aaf2fbdb45a804180689724211896e52eef9023e305de4`。
- 定位。pp. 1–3 specify the reversible AES oracle and fault-tolerant logical resource accounting.
- 用途与条件。A model for exposing an application oracle as a reversible Clifford+(T) circuit and reporting qubits, gate counts, and depth separately from Grover iteration count. Resource tables are tied to the chosen AES circuit, gate library, connectivity and logical model. Retain it as a resource-accounting example only.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q19 · Focus beyond Quadratic Speedups for Error-Corrected Quantum Advantage

- 原件。Babbush, McClean, Newman, Gidney, Boixo and Neven, “Focus beyond Quadratic Speedups for Error-Corrected Quantum Advantage”, *PRX Quantum* 2, 010103 (2021), DOI [10.1103/PRXQuantum.2.010103](https://doi.org/10.1103/PRXQuantum.2.010103). Local PDF is the published perspective. SHA-256 `3f3dd8cf848cb94abf23698ac37f54e54129724b437856d3ceac54f69249f873`。
- 定位。Full local text inspected, pp. 1--11, especially the runtime-model discussion and conclusion.
- 用途与条件。A feasibility screen, not an algorithm theorem. It models error-correction and classical parallelism overhead and concludes that quadratic speedup alone can be impractical in the tested early fault-tolerant regimes. Inputs are cost-model assumptions and a specified classical baseline. It cannot certify that a given Grover or Monte Carlo application lacks advantage. Published scope/reference card only.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

## 有限实验与平台条件

### Q11 · Implementation of a quantum search algorithm on a quantum computer

- 原件。Jones, Mosca and Hansen, “Implementation of a quantum search algorithm on a quantum computer”, *Nature* 393, 344--346 (1998), DOI [10.1038/30687](https://doi.org/10.1038/30687), with preprint `quant-ph/9805069`. The local scan begins after an unrelated auroral letter on printed p. 344, then contains the title and opening paragraphs on that same page and the complete article through printed p. 346. SHA-256 `c4a9b461fe4be01281b35087f23d0f00150e49a771485bd990f3ce40f9fda44c`。
- 定位。Full three-page local scan rechecked. The search article begins late on local PDF p. 1 or printed p. 344, continues on local p. 2 or printed p. 345, and ends on local p. 3 or printed p. 346.
- 用途与条件。A two-qubit cytosine NMR demonstration of the unique-marked-item (N=4) case. It implements one function evaluation and reports pulse-selectivity distortion. The ensemble effective-pure-state preparation and fixed two-qubit experiment do not provide a scalable oracle, fault-tolerance theorem or asymptotic performance evidence. Published implementation context only.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q12 · Demonstration of two-qubit algorithms with a superconducting quantum processor

- 原件。DiCarlo et al., “Demonstration of two-qubit algorithms with a superconducting quantum processor”, *Nature* 460, 240--244 (2009), DOI [10.1038/nature08121](https://doi.org/10.1038/nature08121). Local metadata and first page identify the version of record. SHA-256 `a692a87c82e3f973061eda5d5828d60eb9cbc6821ac6396d536ebd94c1f77db7`。
- 定位。Full local text inspected, especially p. 1 and reported algorithm results on pp. 3--4.
- 用途与条件。A two-qubit device demonstration of Grover and Deutsch--Jozsa. It is evidence about one fixed hardware/circuit regime, including conditional-phase gates and readout. It does not supply a scalable Grover oracle, asymptotic query bound, or a reusable mathematical proof. Published implementation context only.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q13 · Complete 3-Qubit Grover search on a programmable quantum computer

- 原件。Figgatt et al., “Complete 3-Qubit Grover search on a programmable quantum computer”, *Nature Communications* 8, 1918 (2017), DOI [10.1038/s41467-017-01904-7](https://doi.org/10.1038/s41467-017-01904-7). Local PDF identifies the published open article. SHA-256 `ae4715e941e96d6322d783fea08a5340f4e8645e5cfe0b2b6998d5eb8d73d206`。
- 定位。Full local text inspected, p. 1 gives the phase-oracle and Boolean-oracle distinction, pp. 2--5 give the all-oracle experiment.
- 用途与条件。The useful contract is experimental comparability. A phase oracle and an ancilla Boolean oracle have different resources. Only the Boolean marking construction is directly comparable with a classical list-query model. The finite (N=8) data do not establish asymptotic speedup. Published implementation/context reference.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q14 · Better-than-classical Grover search via quantum error detection and suppression

- 原件。Pokharel and Lidar, “Better-than-classical Grover search via quantum error detection and suppression”, *npj Quantum Information* 10, 23 (2024), DOI [10.1038/s41534-023-00794-6](https://doi.org/10.1038/s41534-023-00794-6). Official publisher record matches local title, authors and DOI. SHA-256 `ed91ed789b50f9ae256d1b7c5eb0d920090b3a20651ee1a92bf6561e44bd4756`。
- 定位。Full local text inspected, pp. 1--5 and conclusion. The version-of-record reports `[[4,2,2]]` error detection, dynamical decoupling, measurement mitigation and algorithmic error tomography.
- 用途与条件。A hardware-validation card. The paper defines its comparison against specified bounded-query classical strategies and reports finite-(n) success probabilities. It supports neither an ideal-oracle complexity theorem nor a scalable fault-tolerance threshold claim. Published implementation context only.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q15 · Grover’s algorithm in a four-qubit silicon processor above the fault-tolerant threshold

- 原件。Thorvaldson et al., “Grover’s algorithm in a four-qubit silicon processor above the fault-tolerant threshold”, *Nature Nanotechnology* 20, 472--477 (2025), DOI [10.1038/s41565-024-01853-5](https://doi.org/10.1038/s41565-024-01853-5). Local first page is the published version. SHA-256 `9536f7bf581fd969bee48d60517ff6afd7a9d1ed065854bab132ae9a34ce5d26`。
- 定位。Full local text inspected, pp. 472--477.
- 用途与条件。A three-logical-search-qubit, fixed-device demonstration. The source uses a phase-marking oracle and a particular electron-mediated connectivity construction. Per-gate fidelities above a conventional threshold do not prove a logical-error-scaling theorem. Published implementation context only.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q16 · Grover’s search algorithm: an optical approach

- 原件。Kwiat, Mitchell, Schwindt and White, “Grover’s search algorithm: an optical approach”, *Journal of Modern Optics* 47, 257--266 (2000), DOI [10.1080/09500340008244040](https://doi.org/10.1080/09500340008244040). Local first page matches the journal record. SHA-256 `a0fcac0a5b70f9cf8932e592ad13f9ee3e9a1d7ea6c2a36d848ddcdfb9da07cc`。
- 定位。Full local text inspected, pp. 257--266.
- 用途与条件。It compiles the (N=4) search circuit into optical modes and explicitly warns that the optical elements grow exponentially with the represented qubit count. This is a negative scalability condition, not an algorithmic resource improvement. Published implementation context and counterexample to treating mode-encoded experiments as scalable register implementations.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### Q20 / G02 · Demonstration of measurement-free universal logical quantum computation

- 原件。Butt et al., “Demonstration of measurement-free universal logical quantum computation”, *Nature Communications* 17, 995 (2026), DOI [10.1038/s41467-026-68533-x](https://doi.org/10.1038/s41467-026-68533-x). Local metadata and article text identify the version of record. SHA-256 `9d75eac4adb76e22228d3064ac6f749c3edbe74becc528bba143494e9b5f2016`。
- 定位。Full local text inspected, pp. 1--12. It includes a three-logical-qubit Grover experiment within a measurement-free, error-detecting-code toolbox.
- 用途与条件。Hardware/logical-operation evidence only. Measurement-free execution here relies on its specific encoded architecture, state injection and coherent operations. It supplies no general theorem that a Grover oracle or amplitude-estimation procedure can be made measurement-free at the same asymptotic cost. Published implementation context only.
- 同字节路径。G02 与 Q20 使用同一 PDF。
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G01 · Experimental NMR Realization of A Generalized Quantum Search Algorithm

- 原件。G. L. Long, H. Y. Yan, Y. S. Li, C. C. Tu, J. X. Tao, H. M. Chen, M. L. Liu, X. Zhang, J. Luo, L. Xiao, X. Z. Zeng, *Experimental NMR Realization of A Generalized Quantum Search Algorithm*, Phys. Lett. A 286, 121–126 (2001), DOI [10.1016/S0375-9601(01)00416-9](https://doi.org/10.1016/S0375-9601(01)00416-9). SHA-256 `f9c53e8963ab35ce86f08688b29bd6c67dc6ed60fbc1ee6e4a6275db752a9ab1`。
- 定位。The local source declares arXiv `quant-ph/0009059v2`, 13 June 2001. Pages 1–3 state a two-qubit heteronuclear NMR realization with equal \(\pi/2\) phase rotations and the phase-matching condition. Publication metadata match the title and authors.
- 用途与条件。For a two-dimensional marked/unmarked invariant subspace, attach a phase-matching gate to the search specification. Equal phase rotations give the tested small-step behavior. The result is an NMR two-qubit demonstration, so it cannot certify a scalable query improvement.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G03 · Implementing Grover’s Quantum Search on a Para-Hydrogen based Pure State NMR Quantum Computer

- 原件。M. S. Anwar, D. Blazina, H. A. Carteret, S. B. Duckett and J. A. Jones, *Implementing Grover’s Quantum Search on a Para-Hydrogen based Pure State NMR Quantum Computer*, Chem. Phys. Lett. 400, 94–97 (2004), DOI [10.1016/j.cplett.2004.10.078](https://doi.org/10.1016/j.cplett.2004.10.078). SHA-256 `b85f6a3cc45cfe43f952360f5a62a108e285084916378b452d78e1aa4d75c2be`。
- 定位。The local source is arXiv `quant-ph/0407091v1`. Its page 1 gives the five authors, a two-qubit liquid-state NMR device and an essentially pure singlet initial state, reported as \(\epsilon=1.06\pm0.04\). The journal identity was verified independently from the authors’ publication list and DOI metadata.
- 用途与条件。Use only as a state-preparation and two-qubit demonstration constraint. The observed four-item search is conditioned on the para-hydrogen preparation and does not support a scalable NMR search claim.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G05 · Experimental one-way quantum computing

- 原件。P. Walther, K. J. Resch, T. Rudolph, E. Schenck, H. Weinfurter, V. Vedral, M. Aspelmeyer and A. Zeilinger, *Experimental one-way quantum computing*, Nature 434, 169–176 (2005), DOI [10.1038/nature03347](https://doi.org/10.1038/nature03347). SHA-256 `7264e76450490db59cdfcc06bf3e668dbd6caf22475741be0dc3236a796b52f9`。
- 定位。The local 36-page manuscript has the same title and author list. Pages 1–4 state the four-photon polarization-cluster setting, single-qubit measurement pattern and classical feed-forward. It explicitly says this proof-of-principle used fixed single-port polarizers, making its computations probabilistic.
- 用途与条件。Measurement-based routing must distinguish an ideal deterministic cluster computation from this local probabilistic demonstration. A valid implementation contract needs the cluster resource, the adaptive measurement pattern and a feed-forward mechanism.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G06 · Counterfactual quantum computation through quantum interrogation

- 原件。Onur Hosten, Matthew T. Rakher, Julio T. Barreiro, Nicholas A. Peters and Paul G. Kwiat, *Counterfactual quantum computation through quantum interrogation*, Nature 439, 949–952 (2006), DOI [10.1038/nature04523](https://doi.org/10.1038/nature04523). SHA-256 `8faf9e644cdcabaa5a7ffa56b8d5d24e74806c4534315e68cbab874baa0063ca`。
- 定位。The four-page local article and the verified publisher record agree on title, authors, venue and pages. Its opening page and methods describe an optical Grover demonstration with a chained quantum-Zeno construction.
- 用途与条件。This is a postselected/interrogation protocol boundary. A model may record the claimed conditional success mechanism only with the required optical loss and absorption conditions. It is not a generic way to eliminate oracle calls or decoherence.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G07 · High-speed linear optics quantum computing using active feed-forward

- 原件。Robert Prevedel, Philip Walther, Felix Tiefenbacher, Pascal Böhi, Rainer Kaltenbaek, Thomas Jennewein and Anton Zeilinger, *High-speed linear optics quantum computing using active feed-forward*, Nature 445, 65–69 (2007), DOI [10.1038/nature05346](https://doi.org/10.1038/nature05346). SHA-256 `3ad7efaf7af6821148662f78041739b8f8756e691dec5d3ad6f6cde885ed83aa`。
- 定位。The local author manuscript has the title and authors. Pages 1–3 specify a four-qubit cluster resource, fibre delays, active basis selection, Pauli correction and a stated sub-150 ns feed-forward cycle. The published page confirms the same method, venue and bibliographic metadata.
- 用途与条件。The reusable interface is a causal measurement dependency graph. Each later basis or Pauli-frame correction must be keyed to earlier outcomes. The stated timing applies to detected photons and its ideal deterministic statement assumes a perfect cluster state and no photon loss.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G08 · Experimental Realization of One-Way Quantum Computing with Two-Photon Four-Qubit Cluster States

- 原件。Kai Chen, Che-Ming Li, Qiang Zhang, Yu-Ao Chen, Alexander Goebel, Shuai Chen, Alois Mair and Jian-Wei Pan, *Experimental Realization of One-Way Quantum Computing with Two-Photon Four-Qubit Cluster States*, Phys. Rev. Lett. 99, 120503 (2007), DOI [10.1103/PhysRevLett.99.120503](https://doi.org/10.1103/PhysRevLett.99.120503). SHA-256 `23abe22540ed31b2832c7cc1c84296dd47f5818344f9a6345f3a4f0603a27800`。
- 定位。The local source is arXiv `0705.0174v2`, 18 September 2007. Pages 1–3 use polarization and spatial modes of two photons as four qubits, give an entanglement-witness construction, and report a four-item one-query Grover demonstration. The reported Grover readout is \(96.1\pm0.2\%\) with feed-forward and \(24.9\pm0.4\%\) without it. APS verifies title, authors, DOI and publication date.
- 用途与条件。A compact photonic resource can encode four logical modes across two photons, but only under the stated hyperentangled-state and measurement/readout model. The result gives a finite experimental benchmark, not a general search or fault-tolerance bound.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G09 · One-way quantum computation with two-photon multiqubit cluster states

- 原件。Vallone, Pomarico, De Martini and Mataloni, *One-way quantum computation with two-photon multiqubit cluster states*, *Phys. Rev. A* 78, 042335 (2008), DOI [10.1103/PhysRevA.78.042335](https://doi.org/10.1103/PhysRevA.78.042335). The local 12-page PDF identifies the published edition. SHA-256 `63e96a1cc5ccc7626ba1035b659c6be8886351bb35cdf28017daee0e9d0c9204`。
- 定位。PDF pp. 1–3 specify the two-photon, four-qubit cluster and the measurement-based primitives. Pages 9–10 give the four-item Grover measurement pattern and output relabelling.
- 用途与条件。A measurement-based implementation may realize the four-item ideal Grover oracle plus inversion about the average using a box cluster.  Pauli byproducts can be corrected by classical output relabelling when the output is measured in the computational basis. This is a four-item, postselected photonic demonstration.  It supplies neither a query lower bound nor a scalable resource claim.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G10 · Demonstrating quantum speed-up in a superconducting two-qubit processor

- 原件。Dewes *et al.*, *Demonstrating quantum speed-up in a superconducting two-qubit processor*, [arXiv:1110.5170v1](https://arxiv.org/abs/1110.5170v1). Published as *Quantum speeding-up of computation demonstrated in a superconducting two-qubit processor*, Phys. Rev. B 85, 140503(R) (2012). [APS final issue](https://journals.aps.org/prb/issues/85/14) · [Authors' publication list linking v1](https://iramis.cea.fr/spec/gq/publications-gq-2/) SHA-256 `ed7482fbe0ccbcde4522dabe2e8842bb61acec40bc63a71e41c488e4573eb7de`。
- 定位。PDF pp. 1–3 define the four-item phase oracle and decoding circuit.  Page 4 reports single-shot output probabilities 0.52–0.67.
- 用途与条件。A hardware benchmark card may use the reported comparison with a uniform one-query classical guess of 0.25 for this fixed four-item task. The preprint is a two-transmon proof of concept.  It does not demonstrate asymptotic Grover speed-up or provide an ideal-algorithm theorem.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G11 · Demonstration of Blind Quantum Computing

- 原件。Barz *et al.*, local [arXiv:1110.1381v1](https://arxiv.org/abs/1110.1381v1), published as *Demonstration of Blind Quantum Computing*, *Science* 335, 303–308 (2012), DOI [10.1126/science.1214707](https://doi.org/10.1126/science.1214707). SHA-256 `2b02df2ae9039612fca4c123ee608099d31c7b4b2df8322323e1844480d287eb`。
- 定位。PDF pp. 1–3 state the blind-cluster encoding and measurement-angle mask.  Page 6 contains the blind four-item Grover demonstration.
- 用途与条件。For a specified measurement-based delegated circuit, the client-side random angle and outcome bit mask the target measurement angle from the server under the source's stated protocol assumptions. The local file is an arXiv v1 with appendices, while the journal edition is a separate version.  This is a protocol/privacy result and an experimental demonstration, not a replacement for Grover query analysis.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G12 · Operating Quantum States in Single Magnetic Molecules: Implementation of Grover's Quantum Algorithm

- 原件。Godfrin *et al.*, *Operating Quantum States in Single Magnetic Molecules: Implementation of Grover's Quantum Algorithm*, *Phys. Rev. Lett.* 119, 187702 (2017), DOI [10.1103/PhysRevLett.119.187702](https://doi.org/10.1103/PhysRevLett.119.187702). SHA-256 `08fb2d86101eac0a222fda55a627273ccb882021378922c4564db9773a97f7ed`。
- 定位。PDF pp. 1–2 define the four-level nuclear-spin qudit and unequal transition frequencies.  Pages 3–4 give the multilevel-Hadamard preparation and driven evolution selecting a state.
- 用途与条件。A four-level qudit can encode a finite demonstration in which a calibrated driven Hamiltonian replaces the usual circuit-level oracle/diffusion presentation. The paper explicitly separates its multilevel construction from the standard oracle model.  It cannot establish an oracle-query claim for arbitrary database size.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G13 · A programmable two-qubit solid-state quantum processor under ambient conditions

- 原件。Wu *et al.*, *A programmable two-qubit solid-state quantum processor under ambient conditions*, *npj Quantum Information* 5, 9 (2019), DOI [10.1038/s41534-019-0129-z](https://doi.org/10.1038/s41534-019-0129-z). SHA-256 `f92948cb4d2248f521035c345e47efd27d8a453fa36e3aef4437639dd52d8a18`。
- 定位。PDF p. 1 describes a 15-parameter realization of arbitrary two-qubit unitaries.  Pages 3–4 report the four-oracle Grover experiment and its populations.
- 用途与条件。The source supports a two-qubit compilation interface with the stated 15 parameters and a finite experimental Grover regression. It is an NV-center hardware record.  Its reported average success rate does not prove a universal error bound or scalability.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G14 · Efficient Implementation of a Quantum Algorithm in a Single Nitrogen-Vacancy Center of Diamond

- 原件。Zhang, Hegde and Suter, local [arXiv:1911.06371v3](https://arxiv.org/abs/1911.06371v3), published as *Efficient Implementation of a Quantum Algorithm in a Single Nitrogen-Vacancy Center of Diamond*, *Phys. Rev. Lett.* 125, 030501 (2020), DOI [10.1103/PhysRevLett.125.030501](https://doi.org/10.1103/PhysRevLett.125.030501). SHA-256 `23317845289eb7dada646003cb9e220ba1fbc13ac675c92d812971423de6cf76`。
- 定位。PDF p. 1 gives the ideal operator (D I_t) and the indirect-control model.  Pages 2–3 specify the electron–carbon two-qubit subsystem and optimized microwave sequence.
- 用途与条件。Conditional on the measured hyperfine Hamiltonian and supplied pulse calibration, indirect electron-only pulses plus free precession implement the stated two-qubit Grover circuit. The local preprint was checked against the final publication for title and application.  The hardware result is not a new asymptotic query theorem.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。

### G15 · Distributed quantum computing across an optical network link

- 原件。Main *et al.*, *Distributed quantum computing across an optical network link*, *Nature* 638, 383–388 (2025), DOI [10.1038/s41586-024-08404-x](https://doi.org/10.1038/s41586-024-08404-x). SHA-256 `ee637d59d1230a6328b8f2bb297ab826a6ddc89623948db7bab8a16d5052676f`。
- 定位。PDF pp. 1–4 specify heralded Bell-pair generation, gate teleportation of CZ, and the distributed two-qubit Grover circuit.  The reported teleported-CZ fidelity is 86.2(9)% and the four-item Grover average success is 71(1)%.
- 用途与条件。A distributed-circuit backend may model a non-local CZ as consuming an already heralded Bell pair, local gates, two mid-circuit measurement outcomes, and conditional local corrections. The result has two modules and a fixed small circuit.  It does not give an asymptotic distributed-Grover resource theorem.
- 版本与引用。保留上列版本关系、物理页和适用范围。
- 复核记录。2026-12-01T16:27:47+08:00。citation。citation。
- 本次依据。已核对该 PDF 的实际题名、版本身份与用途，引用范围限于上列模型或固定实验。
