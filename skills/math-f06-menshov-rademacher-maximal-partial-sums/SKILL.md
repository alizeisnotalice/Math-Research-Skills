---
name: math-f06-menshov-rademacher-maximal-partial-sums
description: 核验 Rademacher–Menshov 最大部分和估计，检查正交性、索引与对数损失。
---

> **生产修订（2026-10-07）**：当前断言与证据等级记录位于 `audit_current/f/production_audit_20261007.md`（包内路径）；独立安装时按[包级审计访问说明](references/portable-audit-access.md)解析。此前交接状态和追加修订历史位于 `audit_current/f/history/pre-audit-20261007/`。示例运行只检验具体输入，不作为一般定理证明。

来源索引路径及便携解析方式见[来源访问说明](references/source-access.md)；解析器会校验单项来源 SHA，不能替代阅读与数学核验。


# F06 · Rademacher–Menshov 最大部分和

当前断言与等级以原子账本为准；本条 Skill 不因某一基础引理通过就整体标记为已验收。

## 输入与产出

L² 空间中的有限正交系 (fₙ)、可选系数、固定次序及前缀个数 N。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. 核对两两L²正交及能量Σ_j||f_j||²；定理针对有序正交系，不要求随机Rademacher符号。
2. N≥1取m=ceil(log₂N)，补零至2^m；每个前缀分成至多m+1个互不交标准二进区间，层为0,…,m。
3. 对每个前缀的二进分解，点态 Cauchy–Schwarz 给出平方≤(m+1)乘该分解各块和的平方和。取所有标准二进区间上的非负平方和支配每个前缀；每个固定长度层分割补零后的索引集，因此由正交性，该层块积分总和恰为Σ_j||f_j||²₂。
4. 一共有 m+1 层，故独立推出 `||max_{k≤N}|Σ_{j≤k}f_j|||²₂ ≤ (m+1)²Σ_j||f_j||²₂`，其中 `m=ceil(log₂N)`；这是有限有序正交系的充分界，不声称最优。此证明不依赖随机采样，也不把数值检查当一般证明。
5. 点态max先于积分；固定次序、前缀max与任意重排max分开。无限级数需独立可和条件及极限，不由每个有限N界自动得到。
6. 调用二维原点直角三角形 P-69017c5aad080b2f 或连续正交积分 P-bae82db430fb1568 时，先读[分模型来源与定位](references/frozen-source-locators.md)。前者 Lemma 1.10 对原点直角三角形族给 `||M_N||²₂≲N^δ`，`δ=ln(2+√3)/ln2`，不要求有界偏心率；其 Theorem 1.9 的几乎处处收敛才另要求截距比有界及相应加权系数和。后者 Theorem 1.2 要求连续正交系统与 `∫|f(r)|²log²(2+r)dr<∞`，Theorem 1.3 另要求归一化系统控制。两者对象都不同于上述一维有限前缀。

## 证据与失败处理

对数最大估计要求有限有序正交系，界依赖 N；同名 Rademacher 可微定理不是 Menshov–Rademacher 部分和结论。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

## 加权弱型聚合

已分别证明非负算子的弱 \(1,1\) 界时，用[阈值预算证书](references/weighted-weak-aggregation.md)精确核对加权阈值、并集上界和可数求和的条件。

## Mukeru 的有限 Hermitian 块预算

当输入是有限有序随机变量及其绝对 Hermitian 二阶矩
\(\lvert\mathbb E[X_i\overline{X_j}]\rvert\) 时，先读
[有限块预算](references/mukeru-hermitian-block-budget.md)，并运行
`scripts/check_mukeru_hermitian_blocks.py` 计算 dyadic 块能量和两个精确
有限上界。不得以复数情形的双线性 \(\mathbb E[X_iX_j]\) 替代 Hermitian
二阶矩。该证书只覆盖有限块内最大量，不能推出文献的 \(8L\)、协方差推论
或无限级数收敛。

## 中四分 Cantor 测度的终端失配权重

当输入是中四分 Cantor 测度的有限数字圆柱、给定末端长度 \(r\) 和源式中的失配权重时，先读[终端失配权重](references/tang-wu-cantor-terminal-mismatch.md)。用 `scripts/check_terminal_mismatch_weights.py` 核对子集权重的二项归一化以及 \(p=(1+b)/4\) 的系数恒等式。示例位于 `examples/cantor-terminal-mismatch-weights.json`。

该计算只适用于有限数字翻转与给定权重表。Dirichlet 核界、终端移位极大引理、弱型 \((1,1)\) 与几乎处处收敛仍需对应的解析和测度论步骤。

## OpenAI 原稿中的方法

- [OpenAI: `L log L` Fourier-layer assembly](references/openai-wave4-algebra3-llogl-assembly.md)

### 有界密度选择下的有限高度层账本

当对象确为单位圆上一个带符号非负分量的高度层
`q_j`，且已经由原稿 Theorem 10.1 为每个归一化密度给出同一常数的
`G_rho` 选择时，运行
`scripts/check_llogl_height_layer_ledger.py`。它核对
`m_j`、`d_j=2j+1+log^-(m_j)`、归一化密度上界和有限的
`sum m_j d_j` 账本，并把好集补集及极大积分的逐层代价显式列出。

它**不**构造 `G_rho`，不证明 Theorem 10.1，也不从有限层推出几乎处处
Fourier 收敛或弱型界。无限层的点态结论还须分别给出可和性、
Borel--Cantelli、Tonelli、每个有界层的 Proposition 10.2 与固定 `N` 的
逐项 Fourier 恒等式。完整输入格式、数值证据边界及正/拒绝案例见
[高度层账本](references/openai-wave25-height-layer-ledger.md)。

- [Finite block oscillation and Hilbert van der Corput](references/openai-direct-wave-2.md)
