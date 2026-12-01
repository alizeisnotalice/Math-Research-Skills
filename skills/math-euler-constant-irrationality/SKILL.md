---
name: math-euler-constant-irrationality
description: 研究欧拉常数 γ 的无理性，或认证其严格有理区间。核对 Hasse 短平移、正 Laurent 矩区间、Gregory 余项、素数单元与 Farey 零输出，也处理 Padé、调和输出格、逆矩保持、奇数乘数和特殊函数取值转移。
---

# 欧拉常数无理性

研究 \(\gamma=\lim_n(H_n-\log n)\) 时，先固定要交付的是有限区间、指定分母排除、一个无理性判据，还是无穷子列上的证明。有限证书保留实际归一化、严格端点和适用指标。整系数结论须使用约分后的分母核对 \(q_n\gamma-p_n\)。

## 按输入选择

| 已有输入或目标 | 路线 |
| --- | --- |
| 需要高精度严格区间或核对特殊级数 | [区间与恒等式](references/finite-gamma-workflows.md)按误差类型分流。高精度独立核对用 [Brent–McMillan B1](references/brent-mcmillan-enclosure.md)。 |
| 给定 Hasse–Jacobi 残差和连续短平移 | 用[短平移非零证书](references/hasse-jacobi-finite-shift-block.md)重算全部素数的对数系数、相邻调和条件和变号根。保留约分后的整化倍数与非零证据。搜索只给原始普通系数时，读[两种变换根数测试](references/hasse-jacobi-original-coefficient-tests.md)。 |
| 已知正 Laurent 块的调和输出或正测度有理矩 | 用[正 Laurent 矩区间](references/hasse-laurent-next-moment.md)构造下一矩的最优区间。给定明确的仿射关系后换算到 γ，再核对最低有理分母。 |
| 给定普通系数的稀疏 Laurent 输入，需验证非零整数形式 | 用[双倍区间上的整数块](references/hasse-dyadic-integer-blocks.md)检查各移位的素数与调和约束，将首个未受约束的逆阶乘系数和有理尾界比较。 |
| 给定已核对算术行的有符号 Laurent 块，需要余项区间 | 用[Gregory 有理余项](references/hasse-dyadic-gregory-remainder.md)构造正交权重和可缩小的有理误差区间，分别核对原始余项与既约整数误差。 |
| 已知原始整系数块，怀疑端点在素数带中强制整除 | 用[端点素数带](references/hasse-dyadic-prime-band.md)先重算所有素因子行和整数调和项，再报告整除及非零剩余类。 |
| 给定有界整数 dyadic 块，需要排除非零主阶轮廓 | 用[素数单元消去](references/hasse-prime-cell-cancellation.md)逐移位重算所有素数对数行、调和项整性及内部素数尾和。核对 \(2H\Delta<N\) 后输出各单元零和及 Lipschitz 测试函数界。显式相邻调和四项块可用独立的 \(s=1\) 回放。 |
| 给定 \(s=1,k=0\) 的 dyadic 整数族和高度上界 | 用[Farey 零输出](references/hasse-prime-cell-zero-output.md)比较全族的端点界、余项上界与 Farey 分离。严格通过则同一尺度所有合格输入都输出 \(A=B=0\)。 |
| 给定普通指标上的二次权整数形式 | 用[二次权调和符号](references/quadratic-harmonic-forms.md)核对零矩、逐素数对数消去与调和整性。首个逆矩大于双边误差时确定既约形式符号。 |
| 已知普通整数支撑的目标 \((B,A)\)，或需定向清除给定分母 | 用[调和输出格](references/harmonic-output-image.md)核对网格、构造整数系数及计算定向修正。检查末端素数导致的二进网格例外。 |
| 调和系数只能支撑于远离起点的窗口，或必须保持逆矩及二进整除性 | 普通窗口用[四项修正](references/harmonic-bulk-output.md)构造输出。带逆矩约束的奇分母用[显式修正格](references/harmonic-inverse-grid.md)核对网格、首次损失的奇素数幂和整数系数。 |
| 标准几何滤子同时消去实逆幂和二进正幂 | 用[几何调和滤子](references/harmonic-two-place-filters.md)核对根、实际既约分母和带符号的实余项。只调 \(h,s,k\) 时，任何 \(T\to\infty\) 的参数序列都无法产生小整数形式。 |
| 已给 \(A,E,S\)，需要在所有奇数乘数中选最小误差 | 用[奇数乘数与稳定候选](references/harmonic-odd-minimum.md)做精确离散优化。相邻尺度的候选用交叉行列式比较，渐近结论另证。 |
| 从已认证的有理区间排除小分母 | [最小分母证书](references/minimum-denominator-interval.md)给出区间中分母最小的有理数及 Farey 父分数。可直接接入原始对数已消去的 Gregory 区间。 |
| 给定有限谐和展开、整数权重和多个尺度 | [Euler–Maclaurin 消对数](references/log-cancelled-em-linear-form.md)核对素数赋值与整数余项。[阶数比较](references/log-cancelled-em-order-grid.md)对给定有限组合比较约分后的 \(\lvert q\gamma-p\rvert\)。 |
| 给定 Guillera–Sondow 积分上的非负多项式 | [正积分核证书](references/guillera-sondow-positive-kernel.md)输出严格正余项界、精确谐和系数与需要消去的对数。 [Gregory 加权积分](references/guillera-sondow-gregory-enclosure.md)用有限个 Beta 矩收紧余项区间。 |
| 给定带符号的积分多项式 | [带符号 Gregory 区间](references/guillera-sondow-signed-gregory.md)分别控制两侧余项。原始对数消去后，按归一化方向核对整数形式的符号或零值。 |
| 构造指定次数内全部消对数的多项式 | [Guillera–Sondow 消对数基](references/guillera-sondow-log-kernel.md)按整数的素因子生成全部有理核坐标，反向检查给定多项式并提取约化整数形式。 |
| 给定整数核并要核对谐和项的约分深度 | [素数幂分母证书](references/harmonic-denominator-prime-power.md)用最高素数幂的系数尾和精确认证 \(v_p(B)=-e\)。最高层消去后可提升模数，继续检测较浅的分母或确认局部整性。 |
| 联合核验两支消对数整数形式 | [双形式分母排除](references/guillera-sondow-joint-denominator.md)核对逐支清分母、二阶行列式和严格绝对值上界。可用 Brent–McMillan 的精确包围收紧。 |
| 给定 Sondow 整数向量、对数或分数部分 | [整核与递推路线](references/gamma-arithmetic-workflows.md)先确定整数关系与定号，再处理分母和无穷指标。 |
| 给定平方型 Sondow 核 | 用[平方核统一间隙](references/sondow-gram-gap.md)核对正半定表示、对数行和归一化余项下界。 |
| 构造带符号但正余项的消对数 Sondow 逼近，或给定严格有理夹逼 | 先用[带符号单元插值与 Todd 修正](references/sondow-cell-todd-corrections.md)核对正核、原始误差和分母。已有区间时用[单侧全局最优](references/sondow-one-sided-optimum.md)找使整数误差上界最小的分母。 |
| 给定 Aptekarev 递推、连分数、Padé 或多重正交系数 | [整核与递推路线](references/gamma-arithmetic-workflows.md)列出有限证书和常用失败条件，包括约分前后赋值。 |
| 拟用 E/G 函数、算术 Gevrey、Stokes 常数或其他超越性结果 | [函数取值准入](references/gamma-value-transfer.md)逐项匹配对象类、取值点、奇点、扇区和归一化。 |

[方法总表](references/methods.md)给出公开基准和算术验收。[逐篇来源范围](references/source-scope-gamma.md)用于核对版本、物理页和实际依赖。

## γ 路线的证明门槛

先消去额外的 \(\log\)、\(\zeta\) 或辅助常数，再在**同一个无穷指标子列**上证明整数形式的整性、非零性和趋零。若额外常数仍出现，保留实际线性形式并重述目标。固定有限算例只对列出的候选或分母有效。 [共享整数线性形式门槛](../math-integer-linear-form-rates/references/integer-linear-form-proof-gates.md)

对于 Hasse–Jacobi 构造，逐个候选记录全部对数行、谐和项的实际分母和根数。先在同一族上证明足以压过整化成本的余项上界，再检查正侧变号根是否在无穷多组达到最小数。根数严格超过判据时保留未定；搜索中可用必要行筛除输入。

若候选来自实系数投影，每个移位的一条实对数等式仅约束加权总和。转到整数路线前，仍须逐一验证全部素数系数恰为零，并核对调和项整性。

### Gregory 系数的严格有理区间

对给定项数计算 \(z/\log(1+z)\) 的精确系数与尾界。公式及可复算命令见 [Gregory 级数说明](references/blagouchine-coppo-gregory-series.md) 和 [区间与恒等式](references/finite-gamma-workflows.md#gregory-系数的严格有理区间)。
