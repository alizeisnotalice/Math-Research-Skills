---
name: math-c01-semidefinite-lifting
description: 审查半定提升的建模、秩约束与松弛方向，区分 SDP 界和原问题可行解。
---

> **本轮审核状态（2026-10-07）**：Burer 主文已逐页阅读，Wang–Guo 作为相邻 SOS/矩背景也已逐页阅读；C-D 题录的逐项相关性筛查仍在进行。两球特定精确性只在下列条件内可用，不能由这些阅读状态推出更广的 Shor 提升精确性。
> 外部文献证据由第二证据包提供，是独立数据输入，不随单个 Skill 安装。合并交接包中 `EVIDENCE_ROOT` 指向完整包根（同时含 `workspace_revised/`、`audit_current/` 与 `evidence/`）；单独安装时由调用方传入该包根，按本地[证据索引](references/handoff-evidence-index.csv)中的 `portable_path` 查找。无需全局安装，也不要把外部 PDF 当作 Skill 内文件。


# C01 · 半定提升（SDP lifting）

当前证据状态：**条件化可用**。已读主源支持特定两球 Beta 提升定理；剩余题录筛查、外引极射线引理及实际模型逐项验证仍须完成。此状态不表示整组来源覆盖已结束。

## 证明类型与交接

本 Skill 是[证书类型分类](../probability-optimization-certificates/references/proof-type-taxonomy.md)的 **B 类**：从二次/秩一模型到 PSD 外松弛或经证明的精确提升。有限有理残差或原/对偶数据可由 [L03](../math-l03-rational-and-interval-certificates/SKILL.md)复核，但 L03 不提供提升、rank-one 恢复或 SDP 精确性。未知概率测度的矩问题转 [B03](../math-b03-generalized-moments/SKILL.md)，有限 Boolean/count 矩 LP 转 [有限矩多项式对偶](../probability-moment-polynomial-duality/SKILL.md)。

## 输入与产出

实/复二次型、全部原约束、变量域、优化方向、归一化条件，以及要证明的外松弛或精确性声明。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. 先把原模型写清并验证可行性；对每个二次项用X=xxᵀ（复数用共轭转置）提升，使二次式成为trace线性式。
2. 保留PSD、锚定/归一化、原约束的矩阵化版本与rank-one等价条件；若删去秩约束，明确得到的是外松弛：最小化时松弛最优值是原最优值下界，最大化时是上界。原问题可行点只提供相反方向的可行界。
3. 仅加入可由原约束逐项推出的Shor、RLT或SOC-RLT等有效约束；写出每条蕴含，不因更紧就声称等价。
4. 需要简化多个锥约束时，可尝试辅助变量与同次化；逐项核实缩放可逆、变量投影不改变原可行目标，并处理可能的互补/边界面。
5. 精确性须来自适用定理条件或极射线/秩一证明；近似求解时分开报告可行原变量值、SDP界、gap和矩阵秩/特征值比。

## 精确提升与奇异边界

审查含参数 Gram 分解、有限测试函数或奇异 Schur 补的精确提升时，使用[有限测试空间与奇异边界](references/exact-lift-boundary.md)。逐项核对原坐标 LMI、含辅助变量的投影及投影的边界恢复。

## 证据与失败处理

PSD和归一化不自动推出rank-one；丢弃秩约束通常只给界。变量提升必须逐项保留原可行像。Burer 的两球 Beta 精确性只针对其模型 `min xᵀQx+2qᵀx`、`Q=Qᵀ`、半径 `ρ_i>0`、非空球交（因此最优值可达），并可不失一般性归一化首球 `c₁=0, ρ₁=1`；Theorem 1 仅在 `m=2` 对文中精确定义的凸包 `H₀` 与松弛 `R₀` 给出 `H₀=R₀`，矩阵提升必须保留 `ℓ₁ᵀWℓ₂=0`。不能将该结论外推到 `m≥3`、不同约束/目标或删掉该等式的基础 Beta 松弛。数值小gap或大特征值比不是符号精确证明。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

已有有限 PSD 因式分解而需要控制因子尺度时，用[最大行列式归一化](references/psd-factor-normalization.md)。

## SDP 与秩一切平面 LP 的同值证书

对给定有理 SDP、已列出的秩一切以及原可行点，用[同值证书](references/roux-carr-ravi-rank-one-cut-certificates.md)核验对偶松弛分解和共同目标值。先分别核对 SDP 的可行性与 LP 切的方向。

## 有限二次规划与 Shor 松弛的共同最优值

给定有理秩一可行点与非负乘子时，用[齐次化 QCQP 证书](references/arima-kim-kojima-finite-qcqp-certificate.md)检查锚点、目标同值和精确 PSD 松弛。

## 有理 SOC 支撑切的有限外逼近

对于二维 SOC \(L_3=\{(x,s):\|x\|_2\le s\}\) 的有限 polyhedral OA，先要求每个
方向是**精确有理单位向量**，并逐条写出 \(u^Tx\le s\)。使用
[有限 SOC 支撑切比较](references/dai-2026-misocp-outer-approximation.md)中的
`verify_soc_outer_approximation.py` 枚举单位切片的全部两线交点：它独立确认有界性、
外半径平方、面积，以及加入候选切后的非冗余性和面积削减。只在此有限二维切集内使用
输出；不把切片半径、一次面积削减或“候选切切掉旧顶点”说成一般 MISOCP 收敛或全局最优。

## OpenAI 原稿中的方法

- [Coulomb Gram and IMS finite-mode contracts](references/openai-coulomb-gram-ims-2026.md)

- [Kernel-gap second-order energy contract](references/openai-kernel-gap-perturbation-2026.md)
