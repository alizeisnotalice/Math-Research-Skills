---
name: math-n11-solenoidal-localization-and-packets
description: 将局部轴对称不可压缩模型嵌入受迫 Navier--Stokes 场，或审查光滑 Euler 母流上的高频波包输运。区分外力、解类和仅主导项的 WKB 账本；不认证爆破结论。
---

# N11 · 无散度局部化与高频波包

此技能有三个彼此独立的模式。先写明方程、黏性、外力、坐标轴、目标时刻及所要求的解类；不要把一个模式的结论转用于另一个。

## 模式 A：受迫 Navier--Stokes 的局部化与端点延拓

当目标是把局部轴对称模型嵌入一个全空间、散度自由的**受迫** Navier--Stokes 场，并把外力平滑延拓过目标时刻时，读取[受迫局部化](references/forced-navier-localization.md)。

- 以柱坐标表达式给出时，先分别核对它在 Cartesian 坐标中的局部光滑性，尤其是轴线上；形式上的 `e_theta` 表达式本身不能保证这一点。
- 若局部场写成 `curl A + B e_theta`，截断势后取旋度：`u = curl(c A) + c B e_theta`。`c,B` 必须不依赖 `theta`，才有 `div(cB e_theta)=r^{-1} partial_theta(cB)=0`；不能把这个检查替换成直接截断 `c curl A`。
- 在 `c=1` 的区域逐项计算残差。在过渡环带，只有证明残差及全部所需时空导数具有相容、紧支撑的目标时刻 jet，才可延拓外力。该论证来自远离局部奇点的区域，不能由速度爆破范数估计代替。
- 得到的是带所构造光滑外力的经典解接口；外力不必散度自由。这不提供无外力 Navier--Stokes 的正则性或爆破结论。

## 模式 B：指定速度场、慢时钟与有限盒输运

当已经给定光滑无散度速度 (U)，需要由其残差构造受迫 Navier--Stokes 解，或把有限个保体积正对角盒映射嵌入紧支撑速度场时，读取[指定速度场与有限盒输运](references/prescribed-velocity-forcing.md)。

- 全空间的能量比较需要指定比较类和压力消去方式。环面采用周期分部积分和均值零压力，全空间需要参考场的有限时间 Sobolev 条件及竞争解的相应边界项控制。
- 时间重参数 (u(t,x)=g'(t)W(g(t),x)) 只保留所有有限逻辑时间当且仅当 (g) 单调且满射到 ([0,\infty))。仅有 (g'>0) 不足以排除有限总时钟。
- 环面 Helmholtz 投影能把均值零体力投影到无散度部分，却改变压力。它没有全空间紧支撑结论。
- 有限盒输运要求源盒彼此不交、目标盒彼此不交和每个线性部分的正对角行列式为 (1)。源与目标两个族之间允许相交，需要用停车和障碍绕行论证实际过程的分离。
- 对有限个有理矩形的输入，先运行 `scripts/check_affine_instruction_gate.py`：`reciprocal_planar` 模式严格检查每个二维正对角比例之积为 (1) 以及源/目标两族各自的正间隙；`sheet_normal` 模式严格检查法向比例为二维面积比例的倒数。它只认证端点仿射数据和体积账本，不能替代中间脉冲、截断或 PDE 残差的证明。分别读取[互易矩形门槛](references/openai-reciprocal-affine-gate.md)和[正对角补偿路径](references/openai-positive-diagonal-compensation.md)。
- 对有限的阶段参数或寻址尺度，运行 `scripts/check_packet_budget_gate.py`。`bump_diffusion` 用有理数核对窄 bump 的导数/输运 Hessian 预算、周期支撑宽度和 `2 delta D<1/16`；`addressed_packets` 以二进制指数核对尺度整除、相邻条带间隙及给定有限导数阶的尾项指数。它不构造 curl、不从局部有限数据推出无穷和光滑性，也不建立粒子或 PDE 结论。

## 模式 C：无外力 Euler 的 WKB 波包账本

当目标是审计或构造一个位于**光滑 Euler 母流**上的高频小波包时，读取[Euler 波包](references/euler-wkb-packets.md)。

- 沿母流粒子轨道令 `M=grad u`，并先验证相位余向量和横向振幅满足该参考中的两条输运 ODE。它们严格推出 `d(m dot v)/dt=0`，但前提包括 `m != 0`。
- 对有限频率 `k` 的平滑截断波包，频率升高可令速度幅度取 `k^(-1)`，使微分时出现尺度不变的主导项 `alpha chi v tensor m f'_delta`。这只是主导项账本，不是精确的 Euler 解构造。
- 仍须独立完成散度校正、压强耦合、截断交换项、误差范数以及母流全时间区间的光滑性检查。不能从这一输运恒等式推出有限时间爆破、BKM 发散或任意解类的结论。

所列来源均为官方 CDN 上的 OpenAI 预印本。本技能提供已定位的局部恒等式和模型迁移范围，引用整体结论时使用原稿的方程、假设和表述。

## OpenAI 原稿中的方法

- [Bump injection and diffusion budget](references/openai-bump-injection-diffusion-budget.md)
- [Constructed-flow residual energy identity](references/openai-constructed-flow-residual-energy.md)

- [Positive diagonal compensation path](references/openai-positive-diagonal-compensation.md)
- [Reciprocal sheet pulses](references/openai-reciprocal-sheet-pulses.md)
- [Scale-separated curl packet sum](references/openai-scale-separated-curl-sum.md)
