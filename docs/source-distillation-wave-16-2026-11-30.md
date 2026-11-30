# 共用精确工具与旧依赖复核

为 24 份现行 OpenAI 原稿加入经过验收的有限构件。逐篇索引共 763 份，其中 381 份关联已验收构件，306 份为限定参考，其他保留各自的题录、邻近或归档状态。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md)

| 主题 | 本轮工具与验收 |
| --- | --- |
| 保形映射 | 区分逆一次幂估计和 Brennan 逆平方端点的证明路线。给定有理因式及两个半径，Taylor 系数、Parseval 和外圆界给出严格区间。两个闭式值为 \(5/4\)、\(451/48\)，48 组系数与 SymPy 一致。 [逆积分平均](../skills/math-conformal-domain-estimates/references/inverse-mean-finite-enclosure.md) |
| 概率与电网络 | 有限布尔信道用高精度回放，资料保留数值范围。FK 多重图同时核对加速生成元和单位电流路径交通，正例的交通平方和与有效电阻均为 \(3/5\)。Gaussian 精确线性纤维给出投影、协方差和残余球面半径。 [布尔信道](../skills/probability-boolean-fourier-invariance/references/openai-family-119.md) · [电网络](../skills/probability-forests-electrical-networks/references/wave4-pa2-walk-extremal-length.md) · [Gaussian 纤维](../skills/math-l11-gaussian-projection-density/references/family140-exact-linear-fiber.md) |
| 数论、代数与算子 | 对给定短 Weierstrass 模型核对带符号扭曲规范化，独立复算 630 个好约化点数。对角参数理想的有理／整数特例给出重数 30 与商长 600。平凡群剪切及有限偶矩比较返回精确行列式和严格谱质量界。 [扭曲](../skills/math-l16-prime-sieve-certified-transfers/references/openai-quadratic-twist-normalization.md) · [对角参数理想](../skills/math-ag-divisor-intersection-ledger/references/diagonal-parameter-multiplicity.md) · [有限偶矩](../skills/math-operator-algebra-certificates/references/rank-determinant-and-paving.md) |
| 几何与有限结构 | 有理点配置复算着色、距离分离、点圆重数及 pinned 纤维。有限路径成本验收原始与对偶，段镜和 diamond 依照已提供的能量前提核对标量式。两篇 Calderón 原稿共用的平面乘积 Hessian 条件精确检出裕量 \(6\) 和反例 \(-2\)。 [距离配置](../skills/math-l13-finite-graph-refinement/references/openai-finite-distance-pattern-audit.md) · [路径成本](../skills/math-asymptotic-midpoint-moduli/references/openai-wave16-finite-path-cost.md) · [Hessian 条件](../skills/math-geometric-pde-reductions/references/openai-family365-planar-product-hessian-gate.md) |

## 合并与证据

- Sondow 的有理对数界成为 L03 的共享实现。四个原命令输出逐字节一致。D04 从同一实现取得严格二进对数区间，对有限原子网格的熵差与独立卷积增益做严格比较。 [共享对数](../skills/math-l03-rational-and-interval-certificates/references/rational-log-bounds.md) · [有限网格熵](../skills/math-d04-entropy-chain-rule/references/wave16-averaged-grid-entropy-tool.md)
- Aaronson–Ambainis 扩展模块和供应方公理检查均以退出码 0 完成，解析 119 条声明且零错误。内核从新环境重放的既有证据覆盖主模块及其导入。 [扩展公理报告](../skills/math-research/references/aa-formal-replay.md)
- Enomoto 的秩二入口追踪完整 Stern–Brocot mediants 条件，并为 \(A_2\) 给出精确例。Baravelli v2 精确复算原稿最后的系数和能量恒等式，保留尚需分别使用的共轭和 Fourier 步骤。 [秩二调用条件](../skills/math-l17-filtered-linear-algebra-certificates/references/enomoto-e-finite-rank-two.md) · [Baravelli 代数重放](../skills/math-unfair-polynomial-trinomial-factors/references/baravelli-v2-algebra-replay.md)

全仓结构和 20 项单元测试通过。在空目录安装后，27 个数学成功或拒绝用例均符合预期。有限构件的范围随逐篇来源记录保存。
