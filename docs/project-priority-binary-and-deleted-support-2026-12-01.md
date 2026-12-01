# 正积分、可变深度奇偶位与删点积支撑

## 欧拉常数第 78–80 轮

第 78 轮的正多项式积分逐素数幂消元保留严格正误差。第 79 轮用逐次减半的 beta 因子精确实现 \(1/\mathrm{lcm}(1,\ldots,m)\)，得到最小的正修正步长。对于 \(m=1024\)，证书使用 10 个变量与一个 582 位正整数归一化系数。取给定的 Todd 逼近与截止 \(H\) 时，程序分开报告最后素数的分子余数和实误差区间。 [正积分与最后素数](../skills/math-euler-constant-irrationality/references/sondow-tensor-rounding.md)

第 80 轮的深度取决于 \(T_{L+1}/T_L\)。用精确整数比较和半开端点可核对每个奇偶位块。\(L=98\) 的首位为奇，且严格误差证书排除 \(T_{98}\gamma\) 为整数。\(L=96\) 的位块无奇位。原始第 78–80 轮程序与归档输出逐字节一致，另用 SymPy 核验 35 个有理积分、1,024 个整除构造和 17,885 个奇偶端点用例。无理性等价条件仍需要无穷多个命中。 [可变深度判据](../skills/math-euler-constant-irrationality/references/sondow-binary-witness.md)

## 中心欧式球第 278–283 轮

有限正原子的支撑可取逐坐标 \(d\)-分离位置集之积的任意子集。允许任意删除及任意正权重。最大单原子半径归一后，在充分大的维数和 \(d\sqrt n\ge B\) 的范围内，完整弱型比有统一上界。原稿保留两个绝对常数。精确诊断检查逐坐标间距、索引、质量归一化和单尺度远点对费用。第 278–283 轮原验证器全部通过。 [任意权重删点积支撑](../skills/math-euclidean-ball-maximal/references/weighted-deleted-product-support.md)

## 旧项目来源

111 个新增身份中，17 项核对到现行技能的具体调用，36 项登记版本关系，38 项保留为引用，20 项候选还需进一步核对。原有身份不明的 Pennanen–Koivu 预印本已渲染原件第 6–8 页，实查现行技能所用的定理 7–9。扩展名误为 PDF 的 Foss 文件实际是 arXiv 网页，其同版 PDF 已有索引。 [来源台账](../skills/math-research/references/supplemental-sources/legacy-probability-versions-2026-12-01.md)

## Lean 与 V22 依赖

已用固定 Lean 4.34.1 重放 CM 定义的导入、类型和公理输出。主解模块、主定理公理和内核检查仍待完成。V22 的逐嵌入 Faltings 高度公式已核对正式刊本及代入；具体几何实现仍须独立提供。 [Lean 回放](../skills/lean-formal-proof/references/openai-cm-hodge-upstream.md) · [V22 依赖](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)
