# 逆矩修正与欧式球完整见证并集

## 欧拉常数第 57–62 轮

- 在 \([L,4L]\) 的普通整数指标上构造指定 \((B,A)\)，同时消去全部素数对数。短窗口可精确输出四项修正的有理步长。\(L=256\) 的本机证书重建了 1,478 位二进制分母对应的最小正步长。 [远端调和输出](../skills/math-euler-constant-irrationality/references/harmonic-bulk-output.md)
- 保持指定逆幂矩与二进整除时，按奇素数幂和中国剩余定理构造整数修正。最大原始回放 \(M=2047\) 的奇数最小公倍数有 2,934 位二进制数。由网格存在性走向无理性仍需同时控制无穷多个非零形式的实际余项。 [逆矩修正格](../skills/math-euler-constant-irrationality/references/harmonic-inverse-grid.md)
- 对指定 \(A,E,S\) 求奇数乘数最优化，并核对相邻尺度的候选是否相同。回放包含一次相邻候选相等的情形。严格的全局有限极小值可用于筛选研究尺度。 [奇数乘数及候选稳定](../skills/math-euler-constant-irrationality/references/harmonic-odd-minimum.md)

## 中心欧式球第 234–242 轮

- 对每个观察点允许选择任意合格的低方差或近点对见证。核验器直接给出完整观察并集的维度无关上界，包括可能已经被其他见证覆盖的点。临界距离下的提取反例另有确切假设。 [完整见证并集预算](../skills/math-euclidean-ball-maximal/references/full-witness-union-budgets.md)
- 临界距离可用局部对数凹形状、方向质量或近邻势函数。中心对称和等权立方体的有限例分别给出 \(2\) 和 \(32/3\)。有向环控制维持给定近邻图所需的半径，负环用于拒绝。 [凸核心与方向质量](../skills/math-euclidean-ball-maximal/references/critical-convex-core-and-direction.md) · [势函数和有向环](../skills/math-euclidean-ball-maximal/references/critical-neighbor-potential.md)
- 球面各向次高斯概率可按所捕获质量和半径上限控制实际观察并集。该上界同时保留模型、最小质量门槛和半径条件。普通全维弱型端点仍开放。 [球面大质量见证](../skills/math-euclidean-ball-maximal/references/spherical-large-mass-budget.md)

原始项目的上述核验器用本机 Python 重跑。欧拉常数六份原始 JSON 均逐字节匹配。欧式球九轮原始检查均通过，第 237 轮包含 3,072 个加权图和 98 个连续样例，第 241 轮包含 299,592 个有理三元检查。

## 依赖验收

固定 OpenAI CM Hodge Lean 目标补录了实际源码语义核对和官方工作流范围。该目标公开工作流只处理 PR 锁定，未找到目标构建收据。本机目标的实际声明、公理和内核仍待验收。 [Lean 回放范围](../skills/lean-formal-proof/references/openai-cm-hodge-upstream.md)

OpenAI 历史索引的 28 份未归类旧稿已逐篇对照本机原件和固定的现行目录。27 份有同题名现行候选，字节身份全部不同。另 1 份保留未匹配。 [旧稿与现行稿对照](../skills/math-research/references/openai-sources/archive.md)
