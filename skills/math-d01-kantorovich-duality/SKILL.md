---
name: math-d01-kantorovich-duality
description: 核验 Kantorovich 输运对偶及势函数，检查代价、可积性和原始对偶可行性。
---

> **本轮审核状态（2026-10-07）**：Ciosmak 向量测度论文与 Hou–Liu 跳跃半鞅论文均已逐页阅读；结论仅适用于各自模型。标准正耦合、向量中性计划、路径律之间的接口不可互换；其余候选来源筛查仍在进行。
> 外部文献证据由第二证据包提供，是独立数据输入，不随单个 Skill 安装。合并交接包默认将 `EVIDENCE_ROOT` 设为包内 `evidence/`；单独安装时由调用方传入 `EVIDENCE_ROOT`，按本地[证据索引](references/handoff-evidence-index.csv)中的 `portable_path` 查找。无需全局安装，也不要把外部 PDF 当作 Skill 内文件。


# D01 · Kantorovich 输运对偶

当前证据状态：**条件化可用**。来源定理中的等距对偶、紧性和过程存在性依赖已标出；有限案例仅校验接口/方向，不证明一般强对偶。历史审核记录保存在 `references/verification-log-20261006.md`。

## 输入与产出

选择静态正测度OT、度量向量测度KR或带跳半鞅SOT；给定各自边缘/中性约束、代价、可积性、底空间与额外因果/特征限制。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. 先选择实际模型。静态正测度OT检总质量匹配及耦合；P-04672953a3d2f1c1的向量模型是Γ(μ)={π:P₁π−P₂π=μ}，π为向量测度，不能当两个概率边缘的正耦合。
2. 向量KR来源限Polish度量X、有限维欧氏靶、μ(X)=0与一阶矩有限，成本∫d(x,y)d||π||；1-Lipschitz u给∫<u,dμ>≤成本。Theorems1–2以两点差测度、稠密性与Hahn–Banach得等距对偶及达值势，不自动给达值计划。
3. Theorem3的最优计划与势要求局部配对饱和；向量叶质量平衡另需存在两总变差边缘均AC的最优计划。m>1一般失败，不能删其正则性前提。
4. 普通静态OT最小化中φ+ψ≤c给下界，可行耦合给上界；一般c的强对偶/势达到需另列匹配定理，度量向量KR定理不覆盖任意c或熵正则化。
5. 带跳SOT来源P-6c8f421db0f3d713要求Θ 闭凸、`sup_Θ [|b|+|c|+∫ (|z|²∧|z|) F(dz)] < ∞` 及 `sup_Θ∫_{|z|≤δ}|z|²F(dz)→0`；L非负、可测、在(ω,θ)下半连续并对θ凸。仅在这些条件下调用值下半连续/凸及有限值最优律存在。
6. SOT对偶保留sup_{λ₁∈C_b}[∫λ₀^{λ₁}dμ₀−∫λ₁dμ₁]，λ₀^{λ₁}(x)=inf_P E[∫Ldt+λ₁(X₁)]。Markov投影只保一维边缘，不保路径联合律，降成本另需当前状态成本与特征凸性。
7. HJB另需Markov成本的时间状态一致连续与非局部比较；FPK返回过程律需superposition条件，真鞅另需一阶矩与b+∫(z−h(z))F=0。中心立方体共同捕获/因果约束的对偶与可实现耦合须独立证明。

## 证据与失败处理

普通正耦合、向量中性计划与路径半鞅律不能互换。向量KR对偶势达到不证明正则最优计划存在或普遍叶质量平衡；SOT紧性、HJB比较与FPK superposition各有额外假设和引用依赖，阅读全文不等于全证明认证。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

处理有限个分离胞腔上的 Monge 选择、或固定质量的 Laguerre 胞腔时，另读[有限胞腔选择与截距证书](references/finite-monge-selection.md)。该页只给出明确的有限分区与正质量条件下的局部工具。

## 有限加权树的输运证书

输入本身为加权树时，按 [树度量证书](references/tree-metric-transport.md) 构造精确耦合并核对子树切割失衡和对偶势。一般图的距离和最优生成树条件须另证。

## 有限实轴概率律的 Wasserstein–1

给定两个有限支撑的实轴概率律时，按[一维 Wasserstein–1 证书](references/finite-scalar-wasserstein.md)构造单调耦合和匹配的 1-Lipschitz 势。它只处理精确有理原子和质量为一的输入。弱收敛本身不控制 W1，涉及极限时另列一阶矩尾部条件。

## 带附加线性等式的有限输运

给定有理多边缘耦合、逐格代价和附加期望等式时，用 [有限原始对偶证书](references/finite-constrained-transport.md)核验势函数、自由符号乘子、松弛与最优值。

## 带基点有限度量的系数符号检验

使用[带基点有限度量的系数符号检验](references/coefficient-sign-test.md)。用精确度量表和符号函数见证有限 Lipschitz-free 系数界。

## 条件层与路径因果约束

给定层标签或有限时间网格上的路径时，使用[有限信息约束输运](references/finite-information-transport.md)生成层匹配、单向因果或双向因果等式，并核对精确原始与对偶见证。
给定有限标量条件律及已经构造的有理联合计划时，使用[有限条件鞅耦合证书](references/finite-conditional-martingale-coupling.md)逐层核对边缘、条件均值和 stop-loss 诊断。它只从明确计划推出条件凸序；不代替一般可测参数空间上的选择定理，也不从不等式自动构造耦合。

## 有限提升计划与普通耦合的区分

给定有限的 \(X\times\mathcal P(Y)\) 提升计划时，使用[提升图条件审计](references/finite-lifted-plan-graph-audit.md)核对首边缘、强度和是否确为某个普通耦合的 \(J(\pi)\)。强度正确本身不足以重建普通耦合的条件分布图像。

## 文献复核采用的构件

- [Finite overflow order implies convex-divergence order](references/finite-overflow-convex-order.md)

- [凸弱最优输运的普通耦合对偶](references/wave9-convex-weak-transport-duality.md)
