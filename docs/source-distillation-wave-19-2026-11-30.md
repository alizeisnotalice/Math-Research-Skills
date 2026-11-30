# 有限结构、条件概率与几何公式复核

37 份现行 OpenAI 原稿通过本机 PDF 哈希复核，并有对应的可运行构件。逐篇索引共 763 份，其中 442 份关联已验收构件，245 份为限定参考。另两份稿件更新了仍需满足的来源前提。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md)

| 方向 | 可复用方法与本轮验收 |
| --- | --- |
| 几何 PDE | 校正移动源的迟延因子 \(ds/dt=D/d\)。对 529 组有理速度直接复算光锥关系。硬球碰撞和接触抬升分别用 500 组碰撞反射、400 个二次接触模型进行精确检查。带电 Penrose 接口根据面积幂与电荷的大小比较选择条件质量下界。 [迟延因子](../skills/math-geometric-pde-reductions/references/openai-retarded-characteristic-jacobian.md) · [碰撞](../skills/math-geometric-pde-reductions/references/openai-collision-plane-wave19.md) · [接触抬升](../skills/math-geometric-pde-reductions/references/openai-infty-lift-contact-wave19.md) · [带电面积幂](../skills/math-geometric-pde-reductions/references/openai-wave19-penrose-charge-area-interface.md) |
| 代数与数论 | 环面权表检查次数移位和乘积角色，循环切片计算单纯形权数及 Gauss 长度卷积。有限代数工具复算幂等包络、线性短正合列和范数余数。给定完整因子树的乘法阶例得到 12，格商的 CRT 例得到阶 12。 [角色表](../skills/math-ag-divisor-intersection-ledger/references/wave19-torus-character-descent.md) · [赋值切片](../skills/math-ag-divisor-intersection-ledger/references/openai-finite-valuation-slices-wave19.md) · [有限代数转移](../skills/math-algebraic-transfer-certificates/references/openai-wave19-finite-transport-witnesses.md) · [有限格商](../skills/math-l21-local-to-global-lattice-certificates/references/finite-primary-gluing-interface.md) |
| 有限链与算子 | 给定有理链数据核对 Mayer–Vietoris 链短正合列、有限同调与标记边界；给定有限上链核对指定次数的消失。截断理想工具复算首项枢轴与 Hilbert 剖面。算子例核对整数谱根过滤、被动二端口及有理加权 Schur 界。 [链转移](../skills/math-cohomological-transfer/references/wave19-finite-chain-certificates.md) · [截断理想](../skills/math-l17-filtered-linear-algebra-certificates/references/finite-truncated-monomial-extraction-wave19.md) · [整数谱](../skills/math-operator-algebra-certificates/references/openai-finite-integer-spectral-filters-wave19.md) · [Schur 工具](../skills/math-f05-l2-spectral-parameter-schur-test/SKILL.md) |
| 概率与有限几何 | 有限选取明确检查单槽、成对和全组边际。典型词正例的直接并集预算为 \(27/100\)。分别核对有限 FK 条件完成与两配对权重变化。蜂窝原工具新增内部切边，在 12 个凸域的 90 条内边上逐边界源核对两种有向通量。 [熵与边际](../skills/math-d04-entropy-chain-rule/references/wave19-finite-entropy-conditioning.md) · [FK 完成](../skills/probability-percolation-renormalization/references/openai-wave19-fk-finite-completion.md) · [蜂窝切边](../skills/math-honeycomb-finite-boundary-flux/references/openai-family237-finite-tile-flux.md) |
| 仿射局部化 | 有限矩形按源与目标各自的严格间隙复算端点。给定正对角平面比例，核对其法向补偿与三维端点体积。 [互易仿射](../skills/math-n11-solenoidal-localization-and-packets/references/openai-reciprocal-affine-gate.md) · [法向补偿](../skills/math-n11-solenoidal-localization-and-packets/references/openai-positive-diagonal-compensation.md) |

工具输入与原稿的局部前提逐篇登记。几何构造、谱渐近、极限、拓扑结论以及全域混合各自沿论文本身的条件使用。

全仓结构检查与 20 项单元测试通过。14 个受影响技能的入口校验通过，空目录安装后 51 个数学 CLI 用例均达到预期。
