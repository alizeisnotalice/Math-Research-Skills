# 有限数学构件与论文声明对照

本轮将 24 份现行 OpenAI 原稿中的有限构件纳入既有技能。逐篇索引共 763 份，405 份关联已安装构件，282 份为限定参考。其余条目保留各自的题录、邻近材料或归档状态。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md)

| 主题 | 提取与验收 |
| --- | --- |
| 调和分析 | 用有理数核对有限正平均的 Jensen 界和层饼积分、带对数分布估计的 Mellin 积分与严格混合范数指数。多项式 Bourgain 相位单独核对锚定、混合秩和同一标量条件。验收包括 500 组有限平均、符号积分和违反共同标量的相位。 [正平均与层饼](../skills/math-tube-maximal-transfer/references/exact-positive-maximal-transfer.md) · [相位条件](../skills/math-tube-maximal-transfer/references/openai-last-b-wave6.md) |
| 概率与凸覆盖 | 用有理条件期望构造有限带权异常覆盖，核对 189 个边族并枚举一个实例的 512 种采样结果。Ising–FK 工具从给定有限图计算缓冲区条件比，正例得到 \(153/65\) 并与 \(225/49\) 比较。有限 Gibbs 桥用高精度计算配分函数与 KL 变分差。 [带权覆盖](../skills/math-k05-talagrand-convex-concentration/references/finite-weighted-cover-construction.md) · [FK 缓冲区](../skills/probability-percolation-renormalization/references/openai-wave17-ising-fk-collar.md) · [有限 Gibbs](../skills/math-d02-gibbs-entropy-duality/references/openai-perceptron-finite-gibbs-2026.md) |
| 几何与常微分方程 | 圆域工具给出环形 Dirichlet 能量的严格有理区间，并核对有限楔积与保向相似性。Penrose 接口在给定质量、面积和维数时检查去根后的精确幂次不等式。Liénard 工具核对零剖面的首变分。 [圆域](../skills/math-conformal-domain-estimates/references/circle-domain-finite-ledger.md) · [Penrose](../skills/math-geometric-pde-reductions/references/openai-full-frontier-penrose-power-gate-wave17.md) · [半弧匹配](../skills/math-lienard-half-arc-matching/references/half-arc-matching.md) |
| 代数几何与表示 | 三个除子系数操作检查整部、SNC 加权阶数和 MMP 缩放和，正例得到缩放值 \(2/9\)。有理张量工具核对给定嵌入与双线性形式的限制恒等式。Weyl 公式正例给出随机子空间的指定表示相对维数 \(3/700\)。 [除子](../skills/math-ag-divisor-intersection-ledger/references/wave17-coefficient-transport.md) · [张量限制](../skills/math-cohomological-transfer/references/hodge-tensor-exact-restriction-wave17.md) · [Weyl 相对维数](../skills/math-f03-hilbert-schmidt-radial-layer-square-envelope/references/random-plane-weyl-retention.md) |
| 群、算术与谱 | 有限作用幺半群先验算有限群表和作用律，再生成词的正规形。类 Riemann 构件核对递推尺度、近一归一化和有限 Euler 因子。六阶三次单位根 Hadamard 同时检查原矩阵与逐项平方后的行正交。 [有限正规形](../skills/math-l12-automata-relation-monoids/references/openai-finite-action-normal-forms-wave17.md) · [类 Riemann 局部条件](../skills/math-openai-arithmetic-determinants/references/quasi-riemann-local-gates.md) · [有限谱构件](../skills/math-operator-algebra-certificates/references/openai-finite-spectral-blocks-2026.md) |

## 预印本依赖

- Aaronson–Ambainis 的四个导出定理在固定 Lean 4.33.0 环境通过声明读取与类型试项。另给出普通数学证明，将 Walsh 次数、立方体归一化和翻转影响力对应到 Lean 使用的多项式表示。独立的 Python 程序精确复算 123 张真值表。本轮正式范围以实际声明试项为准，采用另一入口进行的完整 Mathlib 探针超时。 [Walsh 与多线性表示](../skills/probability-boolean-fourier-invariance/references/walsh-multilinear-bridge.md) · [Lean 证据](../skills/math-research/references/aa-formal-replay.md)
- 对照 Sra 的本机 v2 与 arXiv v1 对应的 v3，分开记录两版 Perron–Frobenius 路线。复现给定有理输入的合同、Sylvester 惯性与端点检查。原稿宣称的大规模有限证书仍缺索引选择和可重放数值记录。 [Xi 核版本与证书范围](../skills/math-xi-theta-finite-certificates/references/sra-riem-xi-v2-v3-scope.md)

OpenAI 构件采用原稿明确给出的假设。上表中的有限计算各自验证列出的代数步骤、有限模型或数值恒等式。一般几何、渐近、无限群或原稿的其他结论按其来源卡记录。

全仓结构校验与 20 项单元测试通过。空目录安装后，27 个数学成功或拒绝用例达到预期结果，有限 Gibbs 技能随变分极限技能的依赖自动安装。
