---
name: math-l04-mathematical-programming-workflow
description: 组织数学规划软件的建模与结果核验，检查求解器、容差、可行性和界方向。
---

# L04 · 数学规划软件

从输入模型、求解状态和独立核验建立可复现记录。按 [数学工具引导](../math-tool-router/SKILL.md) 选择本轮实际可用的求解器。

## 输入与产出

决策变量及其取值域、目标函数、完整约束、优化方向、求解器与容差、原/对偶或不可行证书。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. 将数学问题逐项翻译成变量、目标和约束；记录每个放松及其界的方向。
2. 检查单位、定义域、凸性或整数性，并在手算可验证的小例子上检查可行性。
3. 运行适用的 LP、凸规划、混合整数或非线性求解器，保存状态、容差和见证。
4. 独立计算返回见证的目标值，并按问题类型核验对偶界、整数性或不可行证书。
5. 无法精确验证时，将结果称为数值候选，不要把求解器状态改写成定理。

## 有限整数盒的 Graver 增广

给定整数核方向与可分离凸目标，用 [Graver 增广证书](references/graver-augmentation.md) 验证可行步长和最优整数线搜索。全局结论需要完整方向基或独立穷举。

## 有界整数规划的边界可达性

对小型有界整数盒，用[边界可达性证书](references/bounded-mip-reachability.md)精确计算每个负系数或正系数行的辅助最大值，验证向下或向上替换是否保持可行。目标系数方向满足时，再核对边界固定保留最优值。

## 配置 LP 的物品口径

遇到装箱或切割的配置 LP，先按[类型配置与实物配置](references/bin-packing-configuration-lp.md)核对列是否可使用输入中不存在的额外份数。

## 证据与失败处理

求解器只处理输入的模型。约束放松、方向写反、容差或局部最优都可能改变数学结论。

需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

度量设施选址的代理数量与 LP 舍入建模，读[设施质量拆分与阈值预算](references/metric-facility-audits.md)。

## 分割容量和最小生成树

对给定有理边容量，使用[分割容量证书](references/partition-mst-separation.md)找出最小分割比值，或给出违反分割及对应的最小生成树长度。

## 文献复核采用的构件

- [有理原对偶与基证书](references/exact-rational-lp-basis-verification.md)直接核对标准等式形式的原问题可行性、对偶可行性与零间隙。若给出基，再用精确消元复算。

- [Combination guard for probing and dual fixing](references/probing-dual-fixing-combination-policy.md)
- [Layer window for a transitive-symmetry integer program](references/transitive-ilp-layer-window.md)
