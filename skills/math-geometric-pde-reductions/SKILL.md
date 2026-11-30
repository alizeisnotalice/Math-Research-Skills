---
name: math-geometric-pde-reductions
description: 核对给定几何模型的高度方程、标量曲率归一化、Neumann 能量、径向 ODE 不变域、弱流代表元和单相极小子的维数归约。 包含固定顶点倾斜比较与给定加权幂零坐标的局部检查。
---

# 几何偏微分方程与变分归约

先固定已给数据和目标结论，再读取相应证明及算例。

- [Neumann 单元的占据能量](references/neumann-cell-occupancy.md)。使用非负径向有限程势、单元尺度、正测度子集和不相交配对。
- [等距浸入高度方程](references/height-equation.md)。在已供度量的坐标图检查 Darboux 残差及其必要性。
- [Yamabe 归一化与单纯体积](references/yamabe-reduction.md)。给定归一化体积界及非负标量曲率消失条件时转移到积分标量曲率。
- [标量谱不等式的基态变换](references/ground-state-transform.md)。给定严格正超解，保留边界约定并核对漂移与梯度项。
- [径向仿射极大方程的不变盒](references/affine-maximal-invariant-box.md)。在给定径向约化、正局部解和有理盒的条件下逐面认证向内符号。
- [Brakke 型弱流的逐时间代表元](references/all-endpoint-selection.md)。用相同非负测试函数、端点比较和局部可积的输运项恢复逐时间等式。
- [单相极小子的降维与悬挂](references/descent-suspension.md)。对经典 Dirichlet–正相体积能量，验证紧支撑竞争者及全局极小性。

## OpenAI 原稿中的方法

- [maximal-crossing special-Lagrangian torus](references/openai-final-wave7.md)

- [Proposed primitive: zero-slope apex transport](references/openai-residual-02-wave5.md)
- [Weighted Cartan-box calculus](references/openai-wave5-weighted-cartan-boxes.md)

- [Block-barrier weighted inverse](references/openai-block-barrier-weighted-inverse.md)
- [Hard-sphere delta-plane slice bounds](references/openai-hard-sphere-delta-plane-slices.md)
- [硬球碰撞的精确平面与能量](references/openai-collision-plane-wave19.md)。给定有理入射向量及反射法向或指定出射点，检查碰撞球、共轭出射点及能量。
- [Isolated crossing cleaning](references/openai-isolated-crossing-cleaning.md)
- [Mumford–Shah collar localization](references/openai-mumford-shah-collar-localization.md)
- [Penrose deformation and mass interfaces](references/openai-penrose-interfaces-wave4-spectral2.md)
- [带电 Penrose 的面积幂门槛](references/openai-wave19-penrose-charge-area-interface.md)。用有理数按面积幂与电荷阈值核对条件质量下界。
- [Full-frontier Penrose power gate (Family 260)](references/openai-full-frontier-penrose-power-gate-wave17.md)。在调用者已分别给出完整前沿、外极小性、局部周长极小性、非负可积标量曲率和渐近平坦端的前提下，以精确有理数核对 Penrose 数值端点，或核对带明确面积保留和加性质量损失的变形数据是否通过必要数值门槛；它不验证这些几何前提，亦不从通过门槛推出时空 Penrose 不等式。
- [Small-mass gain bound](references/openai-small-mass-gain-bound.md)
- [Sobolev homeomorphism regular points](references/openai-sobolev-homeomorphism-regular-points.md)
- [Two-Cauchy-pair scalarization](references/openai-two-cauchy-pair-scalarization.md)
- [八叶坐标层压证书](references/openai-eight-leaf-coordinate-laminate.md)。对调用者给定的有理数 (M,\alpha_i,d_i) 和开叶区间，逐层复算三次等权坐标连接，把八个标量叶严格归约至目标对角三元组。它只认证该有限连接树，不构造可测场、极限或边界测量等价。
- [Affine-maximal section balance in dimensions 3--9](references/openai-wave4-geob2-affine-bernstein-balance.md)
- [Affine-Bernstein finite energy gate](references/openai-affine-bernstein-energy-gate-wave27.md)。对论文固定的 \(\lambda=15/16\) 与 \(3\le n\le9\)、\(2\le k\le n\)，精确认证 Equation (4.16) 的二维配对二次型与质量项给出的有理强制常数。它不验证仿射极大管、截断积分或刚性结论。
- [Jacobi--Lagrangian graph determinant certificate](references/openai-jacobi-lagrangian-graph-wave28.md)。在调用者已经给出正规 Jacobi 图表、周期性和割轨道前提时，以有理数核对 (3.6) 的行列式平方及 (3.8) 的 Schur 分解；不构造 Jacobi 场，也不推出 metric Blaschke 定理。
- [Flow lenses for filtered closed-geodesic Morse data](references/openai-wave4-geob2-closed-geodesic-flow-lenses.md)
- [Triangular logarithmic-Jacobian correction for a Kähler chart](references/openai-wave4-geob2-kahler-uniformization.md)
- [Entropy equality: formal-to-smooth Anosov interface](references/openai-wave4-geob2-negative-curvature-entropy.md)
- [Cumulative Bochner-mass normalization for RCD coordinates](references/openai-wave4-geob2-rcd-bilipschitz-coordinates.md)
- [Exponentially weighted path selection on Ricci-flat trees](references/openai-wave4-geob2-ricci-flat-tree-path-selection.md)
- [Surface immersion increments and stabilized scalar comparison maps](references/openai-wave4-geometry-b1-immersions-psc.md)
- [Scoped OpenAI many-body interfaces (wave4 spectral-3)](references/openai-wave4-spectral3-many-body.md)
- [Scoped OpenAI relativity interfaces (wave4 spectral-3)](references/openai-wave4-spectral3-relativity.md)
- [Finite flags and exact graph enlargement](references/wave4-combinatorics-1-planar-limit-cycle-flags.md)

- [Augmented elasticity transport recursion](references/openai-augmented-elasticity-transport.md)
- [OpenAI geometry wave 3b: source-bound analytic interfaces](references/openai-geometry-wave-3b.md)
- [Harmonic-frame raising/lowering form](references/openai-harmonic-frame-raising-lowering.md)
- [Infinity-harmonic linear lift](references/openai-infinity-harmonic-linear-lift.md)
- [无穷拉普拉斯的接触抬升](references/openai-infty-lift-contact-wave19.md)。复算给定接触梯度和 Hessian 的二次收缩与符号。
- [Localized virial interval pairs](references/openai-localized-virial-interval-pairs.md)
- [Product-Hessian extension test](references/openai-product-hessian-extension.md)
- [Family-365 planar product-Hessian strict-margin gate](references/openai-family365-planar-product-hessian-gate.md)。对两个二维因子的调用者给定正交适配标架，以有理数精确核对局部条件 (3.7)；它只是一项前提门槛，不构造延拓或逆问题结论。
- [Retarded-characteristic Jacobian](references/openai-retarded-characteristic-jacobian.md)。给定光锥点和两条亚光速速度，核对源速度因子、移动接收者导数和固定源时空间 Jacobian。

- [OpenAI geometry wave 2: scoped analytic transfers](references/openai-geometry-wave-2.md)
- [图度量的二次储备账本](references/openai-graph-quadratic-reserve-wave21.md)。在调用者给出图水平的精确局部数据时，复核 Proposition 3.2 中的平方完成和 \(100n+203\) 储备常数。
- [Penrose 归一化端点门槛（Wave 22）](references/openai-wave22-penrose-normalized-gates.md)。对调用者已经证明满足各原稿几何假设的数据，以精确有理数核对 Schwarzschild--AdS 局部端点、Kerr--Newman 带角动量端点，或边界图变形中的已声明面积缩放；程序不验证 DEC、渐近性、陷获边界、外面积最小性或任何刚性结论。
- [双扭曲标量曲率恒等式（Wave 23）](references/openai-wave23-warped-scalar-curvature-identity.md)。在调用者已给出正则轨道的 \(\phi/r,z,f,rf_r,rz_r\) 与 \(r^2R\) 时，以精确有理数复算原稿式 (4.6) 及圆锥消去；它不验证数据来自 Ricci flow，也不推出比较原理或奇性结论。
- [立方平坦三环面的通量面积下界（Wave 24）](references/openai-cubic-torus-flux-floor-wave24.md)。在调用者已经认证平滑 CMC 边界、立方对称、嵌套切片和通量/余面积恒等式时，将 Lemma 6.1 的 \(V=1/\pi\) 后果化为精确有理面积下界；它不认证几何前提或等周极小性。

## 文献复核采用的构件

- [O43 / GD1998 swirl: bounded exact reduction audit](references/swirl-implicit-coordinate-derivatives.md)
