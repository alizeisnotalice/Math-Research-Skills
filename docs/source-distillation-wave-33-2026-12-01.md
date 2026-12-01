# 欧拉常数多尺度消对数与欧式球同半径转移

## 欧拉常数

对每个正整数尺度分别截断调和数的 Euler–Maclaurin 展开，用相邻截断夹住 \(\gamma+\log n\)。线性组合允许每个尺度采用不同的截断阶数。用整数权重和素数指数精确验证对数抵消，再约分并给出 \(q\gamma-p\) 的有理区间。 [调和数展开](https://dlmf.nist.gov/5.11.E2) · [有限区间](../skills/math-euler-constant-irrationality/references/euler-maclaurin-harmonic-envelope.md) · [消对数阶数搜索](../skills/math-euler-constant-irrationality/references/log-cancelled-em-order-grid.md)

用 SymPy 1.14.0 独立核对 72 个有限区间。在 \(\log 5+\log 7-\log 35=0\) 的算例中，每个尺度的截断阶取 1 至 4。用独立的 Brent–McMillan 区间认证 64 个组合中阶数 \((1,1,1)\) 唯一最小化约分后的 \(|q\gamma-p|\)。另核对了 3 组不同阶数给出同一个约分结果的情形。有限比较只覆盖列出的组合，欧拉常数无理性仍未解决。

## 欧式球

对显式的极大或极小仿射包络，先检验每个斜率 \(a\) 的共同矩阵约束 \(H-aa^\mathsf{T}\succeq0\)。给定 \(\lambda\) 满足 \(I-\lambda H\succ0\) 后，同半径转移证书逐项验证所给球严格捕获的原子仍被变换后的球严格捕获，并计算横向变换的平方逆雅可比。固定 \(H\) 时，用有理数二分定位使该体积因子最小的 \(\lambda\)，定位和函数值比较都用精确算术。 [共同椭球](../skills/math-euclidean-ball-maximal/references/affine-envelope-ellipsoid.md) · [同半径转移](../skills/math-euclidean-ball-maximal/references/ellipsoid-graph-same-radius-transfer.md) · [参数优化](../skills/math-euclidean-ball-maximal/references/graph-contraction-lambda.md)

独立核对了 32 项行列式与导数比较。秩一算例保留两条严格原子捕获记录，平方逆雅可比由基准 20/3 降到可认证的 6 以下，最优参数区间宽度小于 \(10^{-6}\)。结论适用于给定矩阵和所核对的捕获配置。一般输入的无维弱型端点仍未解决。

## 文献复核与验收

逐篇登记 151 条复核。其中 96 条用于已有技能的现行方法，44 条用于已有技能的背景或比较。欧拉常数方向另登记 8 条引用核对与 3 条背景复核。背景条目继续保留原有适用范围。 [文献复核方法](maintenance.md)

重新核对指定文献档案的 5,415 条 PDF 路径与 5,393 个文件身份。当前待复核队列含 3,812 个文献身份。23 项命令行验收和 29 项仓库测试通过。
