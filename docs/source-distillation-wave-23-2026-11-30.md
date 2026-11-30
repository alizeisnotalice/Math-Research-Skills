# 多面体关联室与几何、概率证书

本批采用 12 份现行 OpenAI 原稿、3 份历史文献、1 份欧拉常数来源及 1 份 Google 原稿的有限构件。另有 2 份 OpenAI 原稿保留限定参考。本批采用原件均复算 SHA-256。OpenAI 的 763 份归档中，500 份关联已验收构件，187 份为限定参考。 [OpenAI 来源索引](../skills/math-research/references/openai-sources/README.md) · [历史来源索引](../skills/math-research/references/historical-sources/verified-components-wave23.md)

## 多面体右端项、面关联与最短步行

将原来归入行列式表示的右端项扰动独立为多面体技能。给定有理半空间、严格可行点及正行权重证书后，逐一解独立基。程序给出关联保持的有理开区间，自动选择一般化的小扰动，也可直接按允许面维数求有限步行距离。单位方形例的首个正边界为 \(1\)，对角两点用维数 1 的步长相距两步。方锥正例的尖顶原由四个侧面共同确定，扰动后分成两个简单顶点，最大右端项位移为 \(1/200\)。

独立的行列式枚举和图搜索对照了 136 个扰动截面和 136 个步行，并复核了 134 次边界拒绝和 23 个退化输入的一般化。论文中关于水平集的穿越代价及渐近直径继续按其构造和论证使用。 [多面体证书](../skills/math-polytope-incidence-chambers/SKILL.md)

## OpenAI 原稿中的有限方法

- 双扭曲几何工具精确复算指定的标量曲率式，正例为 \(73/4\)，另以符号算术核对 Ricci-flat cone 的消去。BFSS 振子门核对严格分支权重与给定层的下界，正例为 \(91/3\)。 [标量曲率式](../skills/math-geometric-pde-reductions/references/openai-wave23-warped-scalar-curvature-identity.md) · [振子权重](../skills/math-operator-algebra-certificates/references/openai-bfss-transverse-oscillator-cutoff.md)
- Gale 特征标检查给出满支撑秩 \(6\) 和投影支撑秩 \(3\) 的精确例。群环工具在 \(C_2\) 上复算非单位共轭类系数 \(1/2\)。相对主化整倍数工具按给定仿射记录核查基底抵消。 [Gale 支撑](../skills/math-cohomological-transfer/references/gale-character-support-ranks.md) · [共轭类系数](../skills/math-f2-group-ring-cancellation/references/hattori-stallings-coefficient-certificate.md) · [相对倍数技能](../skills/math-ag-divisor-intersection-ledger/SKILL.md)
- 六片蜂窝切口给出有限通量的精确代数检查。平面两点测度工具复算易感量、平方长度及幅值，正例归一化后的质量和二阶矩均为 \(1\)。 [蜂窝切口](../skills/math-honeycomb-finite-boundary-flux/references/openai-slit-flux-six-tile.md) · [两点归一化](../skills/probability-measure-convergence/references/finite-planar-two-point-normalization.md)

- Foulkes 构件核验六坐标差向量与整除条件，在给定种子重数为正时调用引理 2.2。Auslander–Reiten 构件用 \(\mathbf F_2\) 消元核验 \(\delta^0\) 满射且核非零，以及指定正次数的同构；示例覆盖次数 1、2。 [过滤线性代数](../skills/math-l17-filtered-linear-algebra-certificates/SKILL.md)
- 有限移位 Poisson 混合用精确有理数控制截断尾部和 \(L^1\) 残差。示例的传递上界为 \(0.0240479281557107788281771583611893733<1/20\)。MATLAB 的独立近似计算复核了残差数量级。 [移位 Poisson 混合](../skills/probability-markov-spectral-mixing/SKILL.md)

## 历史文献、欧拉常数与 Google 原稿

- 活跃梯度工具核查给定凸权的最小范数投影，正例严格分离，零投影按预期拒绝。可数广义矩的有限截断证书在给定严格正性条件时计算误差预算，\(\ell=16\) 的示例得到 \(3/256\)。 [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave23.md)
- 三维二阶锥的有理候选支撑切面使单位截面面积从 \(4\) 降至 \(23/6\)，并检测最大旧顶点违反量 \(2/5\)。 [二阶锥外逼近](../skills/math-c01-semidefinite-lifting/references/dai-2026-misocp-outer-approximation.md)
- 欧拉常数 \(N=3\) 的有限 Bernoulli 包络给出 \(2897/5040<\gamma<1459/2520\)。函数按下一项的符号排列端点，来源账本登记了 2017 年正式勘误。 [包络公式与复现](../skills/math-euler-constant-irrationality/references/blagouchine-bernoulli-enveloping-interval.md) · [正式勘误](https://doi.org/10.1016/j.jnt.2016.11.002)
- Google Log-Rank 原稿的布尔行列去重构件给出精确实秩及代表元映射。示例从 \(4\times4\) 缩成 \(2\times2\) 且保持秩 2，测试覆盖 656 个小矩阵。 [布尔矩阵去重](../skills/math-logrank-rectangle-rank-halving/references/boolean-matrix-deduplication.md)

Python 3.13.18 复跑 38 项数学命令行用例，检查数值、精确代数、拒绝情况和部分原入口。全仓结构、修改技能的入口与仓库单元测试均通过。
