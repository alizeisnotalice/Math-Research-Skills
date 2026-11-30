# 分组图路由、数域尖点积分与历史证书

本批采用 15 份现行 OpenAI 原稿、4 份历史文献、1 份欧拉常数预印本和 1 份 Google 原稿的局部构件，另有 2 份 OpenAI 原稿复核并保留限定参考。OpenAI 的 763 份归档中，488 份关联已验收构件，199 份为限定参考。采用原件均按字节复算 SHA-256。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md) · [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave22.md)

## 边不相交路由与商图环提升

新增独立技能。在给定长度、禁用内部点和分组端点需求的有限模型中，核验或搜索路径。不同团队可以共用内部点，全体路径仍共享边资源。独立排列枚举对照 360 组输入，其中 176 组有解、184 组无解。预算耗尽保留为未决状态。

配对商图工具核对每条保留边都有唯一商边像，按环内的进出端点生成切换义务，使用预留边重建原图简单环。160 组独立边集账本核对覆盖与不重叠。原文的扩张前提、有限长度存在性与全图线性分解仍按各自证明调用。 [图路由与提升工具](../skills/math-edge-disjoint-routing-certificates/SKILL.md)

## OpenAI 原稿的其他有限构件

- Penrose 的三个端点算式使用同一归一化入口。分别验算局部 Schwarzschild–AdS 面积、边界图全截面的面积保留，以及 Kerr–Newman 的物理分支与质量不等式。几何数据、物质条件及形变由来源的假设给出。 [归一化端点工具](../skills/math-geometric-pde-reductions/references/openai-wave22-penrose-normalized-gates.md)
- Mori 有限账本核对离散目标值的严格增加与非负 c₂ 尾部，正例得到有限预算 8。反射序路径在 \(A_2\) 例计算 \(q^3-2q^2+2q-1\)。非阿基米德工具核对指定 Kummer 单项式除法的逐项权重损失。整数单位枢轴核验约化链微分。 [Mori](../skills/math-ag-divisor-intersection-ledger/references/mori-termination-finite-ledger-wave22.md) · [反射序](../skills/math-l17-filtered-linear-algebra-certificates/references/kl-reflection-order-path-ledger-wave22.md) · [Kummer 单项式](../skills/math-nonarchimedean-analytic-transfer/references/kummer-annulus-weight-gate.md) · [枢轴消元](../skills/math-m08-hamiltonian-fixed-locus-transfer/references/openai-wave4-geob2-augmentation-row-handle.md)
- Voronoi 工具复算了周期图边面关联上界和四壁迹的有限帽差恒等式。SK 的既定混合和选取前提下，符号穿越概率示例下界为 \(7/50\)。 [边面计数](../skills/math-n07-pair-energy-fourier-bounds/references/openai-coulomb-voronoi-count.md) · [四壁帽差](../skills/probability-percolation-renormalization/references/openai-voronoi-four-wall-cap.md) · [符号穿越](../skills/probability-concentration-chaining/references/delayed-mixing-sign-passage.md)
- 六次环面格包从热核索引转至理想格子入口，使用现有有理对数包围计算尖点的五维单纯形积分与有限加权和。32 组独立高精度计算与有理包围一致。热核技能另补充同一最近邻符号的周期 Fourier 和与截断 Bessel 像和数值比较，实际无限维或热力学极限仍按原文边界与极限顺序使用。 [尖点积分权重](../skills/math-l21-local-to-global-lattice-certificates/references/sextic-packet-cusp-weights.md) · [热核约定](../skills/math-lattice-heat-asymptotics/references/finite-torus-vs-infinite.md)

- 交错放置核新增整数支持界。在各真子集项已因子分解到相应放置表示的前提下，检查目标分量是否低于所有支持阈值。正例取 64 个位置、跟踪 5 个，阈值为 59。条件扫掠核的构造和谱估计仍用各自证明。 [放置投影证书](../skills/math-f03-hilbert-schmidt-radial-layer-square-envelope/references/openai-alternating-placement-projection-gate.md)

## 历史文献、欧拉常数及 Google

- 余正矩阵技能核对精确的非对角偏序并修正来源署名。鲁棒 PMI 检查已给定矩阵的平坦延拓秩门槛。Menshov–Rademacher 新增有限 Hermitian 分块预算，明确保留原文双线性写法所需的额外条件。振荡积分增加给定 Morse 代换的行列式因子检查，原文多维余项仍需另行核对。 [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave22.md)
- 欧拉常数阶乘截断改为分治有理求和，保留原位数及摘要输出，另支持精确导出。对 \(N=1,\ldots,4\) 与旧算法逐项比较，另核对 160 个直接展开的区段。本次实际运行到 \(N=5\)，最大截断上限 1,728,000，且 \(A_2=1/35\)。沿源判据得出无理性仍须证明无限序列的聚点条件。 [阶乘残数](../skills/math-euler-constant-irrationality/references/hancl-kristensen-factorial-fractional-criterion.md)
- 复核 Google 双矩阵博弈初稿和固定修订，物理页 13–14 的提取文本相同。一步离散化证书按给定舍入误差与此前误差上界计算，正例的统一误差上界为 \(321/1600\)。全程归纳与近似率另有前提。 [Google 来源索引](../skills/math-research/references/google-cogentic-2026-11-25.md)

Python 3.13.18 复跑 54 项数学命令行用例，覆盖成功、预期失败、预算状态与兼容命令。全仓结构、修改技能的入口及仓库单元测试均通过。
