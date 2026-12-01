---
name: math-euler-constant-irrationality
description: 研究欧拉–马歇罗尼常数 γ 的无理性或认证有理区间。按输入选择对数消去、正积分核、Padé 与递推逼近、整系数余项和分母分析，或审核 E/G 函数与算术 Gevrey 的取值转移。
---

# 欧拉常数无理性

研究 \(\gamma=\lim_n(H_n-\log n)\) 时，先固定要交付的是有限区间、指定分母排除、一个无理性判据，还是无穷子列上的证明。有限证书保留实际归一化、严格端点和适用指标。整系数结论须使用约分后的分母核对 \(q_n\gamma-p_n\)。

## 按输入选择

| 已有输入或目标 | 路线 |
| --- | --- |
| 需要高精度严格区间或核对特殊级数 | [区间与恒等式](references/finite-gamma-workflows.md)按误差类型分流。高精度独立核对用 [Brent–McMillan B1](references/brent-mcmillan-enclosure.md)。 |
| 从已认证的有理区间排除小分母 | [最小分母证书](references/minimum-denominator-interval.md)给出区间中分母最小的有理数及 Farey 父分数。可直接接入原始对数已消去的 Gregory 区间。 |
| 给定有限谐和展开、整数权重和多个尺度 | [Euler–Maclaurin 消对数](references/log-cancelled-em-linear-form.md)核对素数赋值与整数余项。[阶数比较](references/log-cancelled-em-order-grid.md)对给定有限组合比较约分后的 \(\lvert q\gamma-p\rvert\)。 |
| 给定 Guillera–Sondow 积分上的非负多项式 | [正积分核证书](references/guillera-sondow-positive-kernel.md)输出严格正余项界、精确谐和系数与需要消去的对数。 [Gregory 加权积分](references/guillera-sondow-gregory-enclosure.md)用有限个 Beta 矩收紧余项区间。 |
| 给定带符号的积分多项式 | [带符号 Gregory 区间](references/guillera-sondow-signed-gregory.md)分别控制两侧余项。原始对数消去后，按归一化方向核对整数形式的符号或零值。 |
| 构造指定次数内全部消对数的多项式 | [Guillera–Sondow 消对数基](references/guillera-sondow-log-kernel.md)按整数的素因子生成全部有理核坐标，反向检查给定多项式并提取约化整数形式。 |
| 给定整数核并要核对谐和项的约分深度 | [素数幂分母证书](references/harmonic-denominator-prime-power.md)用最高素数幂的系数尾和精确认证 \(v_p(B)=-e\)。最高层消去后可提升模数，继续检测较浅的分母或确认局部整性。 |
| 联合核验两支消对数整数形式 | [双形式分母排除](references/guillera-sondow-joint-denominator.md)核对逐支清分母、二阶行列式和严格绝对值上界。可用 Brent–McMillan 的精确包围收紧。 |
| 给定 Sondow 整数向量、对数或分数部分 | [整核与递推路线](references/gamma-arithmetic-workflows.md)先确定整数关系与定号，再处理分母和无穷指标。 |
| 给定 Aptekarev 递推、连分数、Padé 或多重正交系数 | [整核与递推路线](references/gamma-arithmetic-workflows.md)列出有限证书和常用失败条件，包括约分前后赋值。 |
| 拟用 E/G 函数、算术 Gevrey、Stokes 常数或其他超越性结果 | [函数取值准入](references/gamma-value-transfer.md)逐项匹配对象类、取值点、奇点、扇区和归一化。 |

[方法总表](references/methods.md)给出公开基准和算术验收。[逐篇来源范围](references/source-scope-gamma.md)用于核对版本、物理页和实际依赖。

## γ 路线的证明门槛

先消去额外的 \(\log\)、\(\zeta\) 或辅助常数，再在**同一个无穷指标子列**上证明整数形式的整性、非零性和趋零。若额外常数仍出现，保留实际线性形式并重述目标。固定有限算例只对列出的候选或分母有效。 [共享整数线性形式门槛](../math-integer-linear-form-rates/references/integer-linear-form-proof-gates.md)

### Gregory 系数的严格有理区间

对给定项数计算 \(z/\log(1+z)\) 的精确系数与尾界。公式及可复算命令见 [Gregory 级数说明](references/blagouchine-coppo-gregory-series.md) 和 [区间与恒等式](references/finite-gamma-workflows.md#gregory-系数的严格有理区间)。
