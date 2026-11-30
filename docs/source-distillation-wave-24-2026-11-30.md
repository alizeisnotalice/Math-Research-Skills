# 鞅穿越合并、模型中偏差与有限拟阵证书

本批接入 15 份原件的有限构件。其中 OpenAI 原稿 10 份、历史文献 3 份、欧拉常数专题 1 份、Google 原稿 1 份。对采用原件逐份复算 SHA-256。OpenAI 逐篇索引的 763 份原件中，510 份关联已安装工具，177 份为限定参考。 [OpenAI 索引](../skills/math-research/references/openai-sources/README.md) · [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave24.md)

## 概率技能合并与模型中偏差

- 时间一致的鞅穿越与最大值界归入鞅与停止技能，Freedman 的可预测方差、Fan–Grama–Liu 的各类截断和平方预算及 Howard 等人的次 \(\psi\) 直线穿越共用一份前提说明。浓缩与链式法仍保留原来源编号和兼容入口。固定终点 Bernstein 界、鞅相对正态尾展开和鞍点近似沿各自入口调用。 [鞅穿越](../skills/probability-martingale-stopping/references/time-uniform-crossing.md) · [偏差路由](../skills/probability-concentration-chaining/references/deviation-regime-routing.md)
- 对有限支撑 Galton–Watson 繁殖律，检查 Lotka–Nagaev 的中心化、条件方差和所有阶的规定矩条件。\(p_1=p_3=1/2\) 且本代有两个个体时，下一代 \(2,4,6\) 个个体的概率为 \(1/4,1/2,1/4\)。 [条件分布证书](../skills/math-h01-uniform-cramer-moderate-deviations/references/lotka-nagaev-gw-moderate-deviation.md) · [正式版](https://doi.org/10.1016/j.spl.2022.109711)
- 标量 Milstein 工具复算指定步长与局部系数下的修正项、主鞅和方差账本。Euler 对照重用 Milstein 路径上的系数。样例终点分别为 \(5\) 和 \(4\)，精确重放也拒绝了中间状态不同而终点相同的路径。 [Milstein 局部计算](../skills/probability-sde-discretization-deviations/SKILL.md) · [原稿](https://arxiv.org/abs/2510.03053v1)
- 两样本 U 统计量工具逐对检查给定有限支撑上的核支配，并精确计算 Hoeffding 投影与 jackknife。样例两项投影方差为 \(25/16\) 和 \(9/16\)，Studentized 统计量的平方为 \(3/16\)。 [两样本技能](../skills/probability-two-sample-u-statistics/SKILL.md) · [正式版](https://doi.org/10.1214/15-AOS1375)

## 离散结构与其他精确计算

- 有限二元拟阵工具核对同标签自对偶、限制张成和收缩独立性，再把给定混合装填及覆盖划分转换为独立覆盖。独立枚举得到 2,880 个有效六元见证、4,680 个拒绝例及 56 个无平行列的八元基。无穷拟阵的极大延拓和序数下降仍使用原稿表述。 [二元拟阵证书](../skills/math-binary-matroid-certificates/SKILL.md)
- 方形差集的反射正核工具验证给定 Gram 表示下的两槽折叠。立方平坦三环面的面积账本在所列几何假设下给出 \(2639/5500\) 的正例。两个 CM 来源共用精确的全共轭符号与行列式平衡检查。 [反射折叠](../skills/math-l22-arithmetic-progression-certificates/references/square-difference-reflection-fold.md) · [环面面积账本](../skills/math-geometric-pde-reductions/references/openai-cubic-torus-flux-floor-wave24.md) · [CM 平衡](../skills/math-cohomological-transfer/references/openai-cm-balance-switch-wave24.md)
- 概率与几何部分新增完整频带的 \(O(n)\) 有理下界、秩一格点 Gaussian theta 比率的严格余项、FK 立方骨架细分、有限边界着色磁化尾界及原子 \(L^1\) 截断。相应原稿的全局极限与统一估计仍保留各自假设。 [频带账本](../skills/probability-percolation-renormalization/references/openai-on-multiscale-frequency-ledger.md) · [theta 比率](../skills/probability-logconcave-moment-geometry/references/lattice-gaussian-theta-ratio-certificate.md) · [FK 骨架](../skills/probability-measure-convergence/references/finite-cubic-skeleton-lifting.md) · [磁化尾界](../skills/math-operator-algebra-certificates/references/boundary-colouring-magnetization-tail.md) · [原子截断](../skills/math-asymptotic-midpoint-moduli/SKILL.md)
- 由 Gauss 有理 digamma 公式精确得到 \(\psi(1/4)+\gamma=-\pi/2-3\log 2\)，有限分解与所引超越性结果保留原命题中的常数组合。欧拉常数本身的无理性仍未解决。 [有理 digamma](../skills/math-euler-constant-irrationality/references/rational-digamma-gauss-admission.md) · [正式版](https://doi.org/10.1016/j.jnt.2006.09.017)
- Google 边重构原稿的有限生成树工具分别枚举保树边的双射和递归树像，再核对度乘积上界。四环上两种计数都是 8，上界为 32，自检覆盖 770 个连通标号图。 [度乘积证书](../skills/math-edge-deck-reconstruction-audit/references/spanning-tree-degree-product.md)

本批通过 41 项数学命令行回放，覆盖正例、拒绝例和迁移前的浓缩及 e-process 入口。另复跑独立拟阵枚举及仓库单元测试，并检查修改技能、目录与来源索引。
