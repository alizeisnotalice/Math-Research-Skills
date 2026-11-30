---
name: math-i02-filtration-projections-compensators
description: 处理滤过、可选或可预测投影及补偿子，核对适应性、可积性和版本。
---

# I02 · 滤过、可选、可预测投影与补偿子

> 便携证据定位见[本Skill证据索引](references/handoff-evidence-index.csv)。读取外部文献时，将 `EVIDENCE_ROOT` 设为单独提供的数据包根目录，再按索引的 `resolved_portable_path` 定位文件。文献文件属于额外数据输入，不是本Skill目录内的必需文件。

当前证据状态：**部分可用：定义核对与有限例子已检查，通用投影/补偿定理需按目标过程另行选定和核验**。本 Skill 是滤过条件、可测性、补偿子与停时条件的核验清单，不会仅凭输入对象自动产出可选投影、可预测投影或 Doob–Meyer 分解。现有论文卡只支持已定位的模型例子；每次实际应用须注明滤过、过程类别及所用定理。

## 输入与产出

带滤过概率空间、可选/渐进/可预测过程、随机测度或计数过程、可积性及停时。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. 声明滤过完备右连续与时间约定；把对象标明为适应、可选、渐进或可预测，不能相互替换。
2. 先按目标投影定理核对联合可测性、滤过及所需停时上的可积或局部条件。可选投影在定理规定的停时上按 \(\mathcal F_T\) 核对。可预测投影在对应可预测停时上按 \(\mathcal F_{T-}\) 核对。对偶投影要用其积分恒等式。
3. 对计数过程 \(N\)，按定理核对可预测增过程 \(A\) 及 \(N-A\) 的局部鞅性质。对随机测度 \(\mu\)，用可预测测试函数识别补偿测度 \(\nu\)，在积分条件成立时验证 \(f*(\mu-\nu)\) 的局部鞅性质。记录滤过、停时或局部化以及补偿对象。
4. 应用可选抽样、随机积分或 Doob–Meyer 分解前，核验一致可积、局部化与期望有限条件。

## 证据与失败处理

补偿子依赖滤过；可选投影与可预测投影不同，局部鞅也未必是真鞅。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

H–I 操作步骤与来源定理的逐项证据、证明状态及未覆盖接口见[H–I 操作证据与共享审计文件定位说明](references/portable-audit-access.md)。

## 文献复核采用的构件

- [Canonical p-variation stability for compensator integrals](references/kennerberg-compensator-pvariation.md)
- [Finite predictable-atom compensator ledger](references/finite-predictable-atom-compensator-ledger-wave21.md)
