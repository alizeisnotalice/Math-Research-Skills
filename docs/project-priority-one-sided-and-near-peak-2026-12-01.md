# 单侧正整数余项与欧式球近峰并集

## 欧拉常数第 69–73 轮

- 平方型 Sondow 核的任意次数及系数高度满足同一门槛。若 \(L/B\le1/256\)，正积分满足 \(I/B>1/2430\)。精确消对数的秩二例输出 \(B=16,A=7\)。 [平方核间隙工具](../skills/math-euler-constant-irrationality/references/sondow-gram-gap.md)
- 改用带符号的插值单元，可同时证明半轴核为正、所有素数对数行消去，以及原始余项指数小。工具区分原始插值分母的素数幂与 Todd 网格修正，实际重建了整数修正权重。 [单元插值与 Todd 修正](../skills/math-euler-constant-irrationality/references/sondow-cell-todd-corrections.md)
- 给定严格夹逼 \(A<\gamma<A+E\)，用 Farey 向量求 \(q(A+E)-\lfloor qA\rfloor\) 在所有正整数 \(q\) 上的最小值。次数 384 的原始证书和新工具均核对了 764 个压缩权重，给出 \(0<q\gamma-a<2^{-177}\)。这排除一段有限分母。要推出无理性，仍需证明一条无穷子列上的余项趋零或排除最终稳定。 [单侧全局最优](../skills/math-euler-constant-irrationality/references/sondow-one-sided-optimum.md)

5 份原始验证器用 CPython 3.13.18 运行，输出逐字节匹配。第 73 轮另用 15 个小输入穷举对照最优性。

## 中心欧式球第 252–263 轮

- 半径带内可用均方团簇半径与标签后验熵支付临界球外体积。大均匀平台说明这个分解预算可以随维数增长。给定耦合或逐源方向二阶矩时，运输工具保留半径膨胀和同一观察点上的误差。 [标签熵和均方预算](../skills/math-euclidean-ball-maximal/references/cluster-label-entropy-budget.md) · [运输半径带](../skills/math-euclidean-ball-maximal/references/transport-radius-band.md)
- 球核与热核之间加入高斯平滑球核时，两个最佳逐点损失的乘积仍至少为 \(D_n\asymp\sqrt n\)。若研究的是接近这一极值的严格见证球，改用同尺度热核缺额的完整并集界。 [两步逐点比较](../skills/math-euclidean-ball-maximal/references/ball-smoothing-heat-comparison.md)
- 对任意 Borel 概率和全部半径，固定维数的近峰并集费用在缺额趋零时趋于 1。最新高维充分条件是 \(\varepsilon^{1/(2n)}\sqrt{n\log(n+1)}\to0\)。参数检查器核对显式薄壳、方向积分和抽样项。证明中的绝对常数仍保留为符号。 [全尺度热近峰并集](../skills/math-euclidean-ball-maximal/references/near-peak-all-scale-budget.md)

12 轮原始验证器全部通过，包含有限抽样、几何恒等式与概率比较。一般弱型端点的维数无关估计仍是开放问题。

## 正式文献依赖

V22 H3 的同源度界已核对到 Gaudron–Rémond 正式版定理 1.9(1)。实际使用的对象是同一数域上的等维同源曲面，专门化得到指数 16。该匹配保留了上游模型实现及 Faltings 高度迁移作为独立依赖。 [V22 应用对照](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)

## Lean 增量回放

固定工具链的单目标构建新增 873 个 Mathlib 模块产物及两个 OAI 模块产物。本次增量运行按设定时间停在依赖构建阶段，公理、Comparator 和内核回放仍待目标模块生成。 [目标与回放证据](../skills/lean-formal-proof/references/openai-cm-hodge-upstream.md)
