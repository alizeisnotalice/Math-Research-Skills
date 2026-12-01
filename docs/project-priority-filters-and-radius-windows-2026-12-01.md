# 几何调和滤子与欧式球半径窗口

## 欧拉常数第 63–68 轮

- 标准几何滤子可同时消去实逆幂和二进正幂。工具计算精确端点、原始和既约误差、实际分母以及首个二进项。在 \((h,s,k)=(8,3,3)\) 的回放中，既约逼近分母为 94,453 位，二进赋值为 82。 [标准几何滤子](../skills/math-euler-constant-irrationality/references/harmonic-two-place-filters.md)
- 对这一个规范族，沿每个 \(T\to\infty\) 的参数序列，实际调和分母、既约逼近分母和整数线性形式绝对值的对数均渐近于 \(T\)。这包括阶数增长情形。若加入新的整数修正，其实际分母和带符号实位移需要联合估计。
- 保持逆矩的修正格工具新增首次损失门槛。例 \(M=239\) 在 \(r=80\) 保留完整奇分母，\(r=81\) 首次损失因子 3。完整网格是算术结论。 [逆矩修正格](../skills/math-euler-constant-irrationality/references/harmonic-inverse-grid.md)

6 份原始核验器在 CPython 3.13.18 重跑，输出逐字节匹配固定 JSON。原始第 66 轮检查了 443 组门槛和 3,644 个部分分式实例，第 68 轮检查 756 个整段符号。

## 中心欧式球第 243–251 轮

- 固定非退化紧支撑同分布输入，在整个 \([a\sqrt n,b\sqrt n]\) 半径区间的弱型比为 \(\Theta(n^{-1/2})\)。非同分布独立有界坐标的大半径结果保留各自的方差条件。等权符号立方体的指数捕获质量门槛由二元高斯信道互信息给出。 [连续半径乘积界](../skills/math-euclidean-ball-maximal/references/product-input-radius-bounds.md)
- 小半径工具计算给定一维加权原子的真实捕获与条件熵预算。有限混合工具把标签条件熵与各分量支撑扩张共同计入，适用于已给定的半径上下限。 [小半径捕获](../skills/math-euclidean-ball-maximal/references/small-radius-capture-bounds.md) · [团簇标签熵](../skills/math-euclidean-ball-maximal/references/cluster-label-entropy-budget.md)

9 轮原始核验器全部通过。数值比较与抽样承担回归核验，解析上界使用相应报告中的理由和假设。一般欧式球的维数无关弱型端点仍为开放研究问题。

## 调用入口归位

Dobiński 有限模型由有限系数递推入口提供。q 对数的区间和无理性判据由 q 级数入口提供。两个旧命令通过兼容入口执行同一计算，实现共享。

## 文献依赖

V22 所用 Tao–Ziegler 的正式版定位是 Appendix A, Theorem 15, pp. 57–58。Cambridge 同时提供带预印本编号 A.1 的排版。已核对正式条件和 V22 用于乘积权重与二阶矩的参数换算，V22 的整体几何和算术依赖仍待验证。 [依赖对照](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)
