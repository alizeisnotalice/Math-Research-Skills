# 有限代数、概率与误差证书复核

本轮从 22 份现行 OpenAI 原稿中采用有限构件，并刷新另外 3 份的使用前提。逐篇索引共 763 份，464 份关联已验收构件，223 份为限定参考。欧拉常数条目另按正式发表版本登记。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md)

| 方向 | 可运行构件与验收 |
| --- | --- |
| 有限约束与整除 | 同余格颜色图使用单边轨道与二元并，和原始边集检查对照 2,589 张小图。平衡合并预算与 567 棵完整展开的树一致，并能核对有理指数。三项互素平方的示例给出模数 11025、商 −16。 [同余格](../skills/math-l05-csp-sat-smt-encoding/references/wave4-pa2-congruence-graph.md) · [合并预算](../skills/math-l05-csp-sat-smt-encoding/references/wave4-probability-b-sat-diophantine.md) · [整除](../skills/math-l05-csp-sat-smt-encoding/references/finite-product-divisibility-transfer.md) |
| 代数几何和精确线性代数 | 按有限单项式系数构造有理域或素域 Hasse 喷射。实例在两域分别得到秩 3 和 4。给定有限纤维局部度与单坐标变号，检查迹和商坐标。另加入有理除子候选与指定 VMRT 的属和度证书。 [喷射矩阵](../skills/math-l17-filtered-linear-algebra-certificates/references/finite-hasse-jet-matrices-wave20.md) · [迹和商坐标](../skills/math-holomorphic-local-to-global-transfer/references/exact-finite-trace-and-sign-chart-wave20.md) · [除子](../skills/math-l03-rational-and-interval-certificates/references/openai-rational-recovery-certificate-wave20.md) · [VMRT](../skills/math-l03-rational-and-interval-certificates/references/openai-vmrt-genus-degree-wave20.md) |
| 概率与有限谱 | 有限正转移谱例得到迹尾 1/9。有限碰撞历史自检穷举四点的 64 张图和 0–4 块的布尔反演。测度工具分别以共同参数和中心覆盖给出有理上界 1/2。渗流工具核对指定窗口的虚根合并森林和生存区间消项。 [正转移](../skills/probability-markov-spectral-mixing/references/openai-positive-transfer-spectral.md) · [碰撞历史](../skills/math-discrete-proof-transfer/references/finite-collision-history-checker.md) · [测度](../skills/probability-measure-convergence/references/finite-sampling-and-common-parameter-transfer.md) · [渗流](../skills/probability-percolation-renormalization/references/openai-voronoi-merging-forest-ledger.md) |
| Fourier、波包与自由能 | 核对指定简单共振根的基数插值、有限凸起扩散预算、二进尺度和指定导数阶预算。有限仿射压强正例同时核对活跃平移 0、1、四个抛物预算和精确次梯度见证。 [Fourier 除法](../skills/math-m08-hamiltonian-fixed-locus-transfer/references/wave4-combinatorics-1-billiard-fourier-division.md) · [扩散](../skills/math-n11-solenoidal-localization-and-packets/references/openai-bump-injection-diffusion-budget.md) · [波包](../skills/math-n11-solenoidal-localization-and-packets/references/openai-scale-separated-curl-sum.md) · [自由能](../skills/math-d03-parameterized-free-energy/references/ideal-attraction-supports.md) |
| 筛法与欧拉常数 | 在四个小素域复算有限仿射作用的重数、算子展开和均值零空间的平方和界。正式版 Addison 级数给出任意整数底的严格有理区间。三进位截断到 80 时，尾界为 41/157464。 [仿射作用](../skills/math-l16-prime-sieve-certified-transfers/references/affine-action-multiplicity-certificate.md) · [Addison 区间](../skills/math-euler-constant-irrationality/references/base-b-addison-gamma-enclosure.md) |
| 覆盖空间与链接 | 在给定角度的有限链接上核对最短循环约化闭路及转角。正例两处最短闭路为 12/5π 和 3π，反例的 9/5π 低于阈值。 [三角链接](../skills/math-m06-covering-space-obstructions/references/triangle-link-metric-certificates.md) |

本机归档与第 15 批的路径、文件大小快照对照仍为 5,415 个 PDF，按该口径路径和大小未见变化。本轮采用的 PDF 逐一重算 SHA-256。受影响技能入口和全仓清单均通过结构检查。使用 Python 3.13.18 复跑 51 项命令行案例，其中包含预期拒绝和旧命令兼容检查，另通过仓库单元测试。

指定有限输入的结论可按来源卡复用。几何族、无穷体系和缩放极限仍需满足来源的解析条件。欧拉常数的无理性仍是开放问题。
