# 指数对精确搜索与历史文献构件复核

本批采用 9 份现行 OpenAI 原稿、7 份历史原件的局部构件，并增补 1 份欧拉常数正式论文中的计算方法。OpenAI 逐篇索引共 763 份，本轮后的已验收构件与限定参考数分别为 473 和 214。本批采用的原件均重算 SHA-256。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md) · [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave21.md)

## 指数对的精确分支定界

新增独立技能，用有理数实现 Lelechenko 的射影矩阵、三角覆盖与回溯构想，并给出可重放的分支证书。原约束用来筛选可行点，闭半平面裁切确定下界。具有严格约束的示例在 15 次分支展开后得到区间 [19907/129834, 22960/149741]，达到 1/100000 的容差。

独立的直线交点法对照 960 个射影节点界，再用直接递推生成 30,480 个轨道点核对已证下界，拒绝四类篡改。界针对输入种子的离散 A/BA 轨道。凸包及更广指数对族的最优性需要相应覆盖。 [新技能](../skills/math-exponent-pair-search/SKILL.md) · [分支证书](../skills/math-exponent-pair-search/references/lelechenko-projective-orbit-search.md)

## OpenAI 原稿中的有限接口

| 方向 | 可运行构件与实际验收 |
| --- | --- |
| 离散匹配 | 两候选端点的 Hall 条件化为每个连通分量的边数至多为点数。剥叶与环定向给不同代表。验收含 1,100 个小图、9,999 条边的链、10,000 条边的环及平行边。 [端点匹配](../skills/math-discrete-proof-transfer/references/two-endpoint-hall-certificate.md) |
| 代数与算子 | 环面角色正例给出轨道阶 5 和次数 18 的零角色乘积。toroidal 校正例给出系数 1、0。规范化 cobar 核对三相邻次数与稀疏微分长度。算子工具精确核对耦合 purity 更新，以及单模 CAR 损失信道的 3/5、3/5、9/25 乘子。 [轨道角色](../skills/math-ag-divisor-intersection-ledger/references/orbit-character-product-wave21.md) · [体积校正](../skills/math-ag-divisor-intersection-ledger/references/toroidal-volume-correction-wave21.md) · [cobar](../skills/math-cohomological-transfer/references/normalized-cobar-screen.md) · [算子](../skills/math-operator-algebra-certificates/references/openai-finite-spectral-blocks-2026.md) |
| 几何与分析 | 给定局部图度量数据核对二次余量。截断端点工具按给定逐项包围汇总误差，正例为 71/50。硬核占据工具在给定形式域和切片条件下汇总有序占据对，正例下界为 √3/1536。 [图度量](../skills/math-geometric-pde-reductions/references/openai-graph-quadratic-reserve-wave21.md) · [端点余量](../skills/math-n03-oscillation-and-geometric-remainder/references/cubic-gauss-sharp-cutoff-envelope-wave21.md) · [硬核占据](../skills/math-d02-gibbs-entropy-duality/references/hardcore-cube-occupancy-energy.md) |

## 历史来源与欧拉常数

- 单调外逼近工具核对严格阈值与望远镜预算。正例允许深度 7、节点上界 127。有界混合整数模型的边界固定例保持最优值 −2。 [外逼近](../skills/math-a02-outer-relaxation-budget/references/delta-relaxed-tree-trace.md) · [边界可达](../skills/math-l04-mathematical-programming-workflow/references/bounded-mip-reachability.md)
- 弱输运增加有限提升计划的图像判别。占用测度的额外积分约束正例精确给出经典值 1、松弛可行值 1/10。有限补偿子账本核对可预测原子的分解和尾量。 [提升计划](../skills/math-d01-kantorovich-duality/references/finite-lifted-plan-graph-audit.md) · [占用测度](../skills/math-e01-occupation-measure-flow-lp/references/finite-integral-constraint-gap.md) · [补偿子](../skills/math-i02-filtration-projections-compensators/references/finite-predictable-atom-compensator-ledger-wave21.md)
- Poisson–binomial 来源保留平方指数矩这一步的反例。用 Bin(16,1/8) 的单一端点严格推出标准化后 E exp(W²) > 2⁶⁴。其局部极限定理需另给能替代该估计的论证。 [历史依赖记录](../skills/math-research/references/historical-sources/verified-components-wave21.md)
- 欧拉常数新增带几何误差的调和数及对数变换区间。n=1 的来源误差上界为 64/531441。对数的有理区间与余项叠加后，结果排除候选 1/2。欧拉常数无理性仍开放。 [调和变换区间](../skills/math-euler-constant-irrationality/references/transformed-harmonic-gamma-interval.md)

Python 3.13.18 复跑 45 项数学命令行用例，包括正例、预期拒绝与兼容命令。全仓结构检查、修改技能的入口校验及仓库单元测试均通过。
