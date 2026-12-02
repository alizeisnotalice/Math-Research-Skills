---
name: math-euler-constant-irrationality
description: 研究欧拉常数 γ 的无理性，或认证其严格有理区间。核对 Hasse 短平移、正 Laurent 矩区间、Gregory 余项、素数单元与 Farey 零输出，也处理相邻 Todd 短移位、局部素数幂清除、混合尺度的调和分母轮廓、Padé、调和输出格、逆矩保持、奇数乘数和特殊函数取值转移。
---

# 欧拉常数无理性

研究 \(\gamma=\lim_n(H_n-\log n)\) 时，先固定要交付的是有限区间、指定分母排除、一个无理性判据，还是无穷子列上的证明。有限证书保留实际归一化、严格端点和适用指标。整系数结论须使用约分后的分母核对 \(q_n\gamma-p_n\)。

## 按输入选择

| 已有输入或目标 | 路线 |
| --- | --- |
| 需要高精度严格区间或核对特殊级数 | [区间与恒等式](references/finite-gamma-workflows.md)按误差类型分流。高精度独立核对用 [Brent–McMillan B1](references/brent-mcmillan-enclosure.md)。 |
| 有 Hasse–Jacobi 短移位、Laurent 系数或 dyadic 整数块 | [Hasse 与 Laurent 系数路线](references/coefficient-input-workflows.md#hassejacobi-与-laurent-系数)按是否已消对数、是否有正矩、是否要约分或排除非零主阶分流。 |
| 给定调和权重、目标谐和输出或局部整除条件 | [调和权重与分母路线](references/coefficient-input-workflows.md#调和权重与实际分母)区分生成整数系数、清局部分母与核对既约正余项。 |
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
| 要在中点的短窗中构造消对数有理数，并核对二进分母 | 用[中点望远镜与完整二进因子](references/sondow-centered-telescope.md)生成整数权重和正误差区间。分开记录 \(D_2(A_L)\) 与实际奇分母，推进无理性时核对两部分的总整化成本。 |
| 要在平移网格上一次清多个小素数的完整幂 | 用[平移网格与小素数分母](references/sondow-translated-prime-parts.md)比较部分清除和完整分母的误差，定位首次破坏小误差的新增素数。 |
| 混用附近不同起点或插值次数，需判断完整分母会否增长 | [共同调和前缀](references/sondow-harmonic-prefix-obstruction.md)核对每个保留素数的实际既约分母，比较窄起点窗口与总权重零的修正。 |
| 完整清掉 Gregory 公分母后，检查能否排除指定分母 | 用[纯有理 Todd 区间](references/sondow-todd-scaled-interval.md)认证区间中的整数个数，比较相邻次数整数差。要推出无理性需无穷多个空区间。 |
| 需要用正积分逐次清素数幂，或精确实现最小有理修正 | 用[正积分消元与最小步长](references/sondow-tensor-rounding.md)复算 \(\mathrm{lcm}(1,\ldots,m)\) 的倒数积分、实际截断和最后素数的分子余数。 |
| 已有同一 Todd 族的有理数，需检验二进位等价条件 | 用[可变深度奇偶位](references/sondow-binary-witness.md)计算 \(T_{L+1}/T_L\) 决定的深度及半开区间测试。有限证书另验正误差，原题需要无穷多次命中。 |
| 给定 Todd 族的整数区间，需比较相邻次数的平移和误差 | 用[相邻短移位](references/sondow-adjacent-short-shifts.md)核对平移的模关系与对数级误差。保留同一族的归一化。 |
| 要检验局部素数幂能否完全清除 | 用[素数幂清除](references/sondow-prime-power-clearing.md)核对分母的逐素数成本和严格误差。完整整数形式仍须处理剩余平方自由分母。 |
| 给定多个不同尺度的调和插值与有理权重 | 用[调和分母轮廓](references/sondow-harmonic-profile.md)找出整段消去的素数和约分分母的主项。证明有符号实误差时需要另外使用原插值的余项。 |
| 固定二次或超二次中心，允许各单位区间独立移位 | 用[逐格移动中点](references/sondow-moving-midpoints.md)比较正余项、可用中心比例与既约分母增长。 |
| 用移动中点逼近清除用户指定的素数幂 | 用[选择性素数幂清除](references/sondow-selective-prime-clearing.md)计算剩余分母与实际缩放误差，核对有限证书和渐近选择范围。 |
| 给定双尺度 Bessel 截断或需要覆盖所有后续截断 | 用[Bessel 无对数上逼近与尾段](references/bessel-log-free-rational-tails.md)核对严格误差、Farey 分母门槛和适用中心。 |
| 固定 Bessel 中心并要求排除给定分母上界 | 用[Bessel 尾段极限的取值](references/bessel-tail-limit-special-values.md)比较逐中心 Farey 终止条件和微分伽罗瓦证明依赖。 |
| 用同一 Bessel 构造严格夹住 \(\gamma\) 或算区间最小分母 | 用[最小项有理双侧区间](references/bessel-minimal-term-brackets.md)，先核对端点方向，再接 Farey 分母证书。 |
| 固定 Bessel 中心寻找分母增长的量化条件 | 用[固定中心的有理分离](references/bessel-fixed-centre-separation.md)核对八维系统、取值定理和常数的参数依赖。 |
| 比较相邻整数 Bessel 中心、检查严格嵌套或分母增长 | 用[连续中心区间检查](references/bessel-consecutive-brackets.md)重算端点、远场对数消去及最小分母，再用[分母指数转移](references/least-denominator-exponent-transfer.md)匹配渐近量词。 |
| 比较 Wolfs–Van Assche 既约分母的素因子 | 用[素数位数与约分赋值](../math-gamma-multiple-laguerre-approximants/references/wolfs-prime-digit-denominators.md)区分非零单位、首位进位和退化留数。 |
| 要定位 Wolfs–Van Assche 相邻余项的线性插值零点 | 用[未缩放余项检查](../math-gamma-multiple-laguerre-approximants/references/wolfs-crossing-locations-r103.md)核对两端严格符号和有理零点区间。 |
| 给定 Wolfs–Van Assche 素数幂平移并遇到位数退化 | 用[固定平移的实际赋值](../math-gamma-multiple-laguerre-approximants/references/wolfs-local-translate-r104.md)核对有限头尾项、约分和小高度例外。 |
| 要计算 Laguerre 局部二阶系数或在指定素数幂上消去倒数主部 | 用[阶乘系数](../math-gamma-multiple-laguerre-approximants/references/wolfs-factorial-coefficient-r105.md)或[四项倒数修正](../math-gamma-multiple-laguerre-approximants/references/wolfs-reciprocal-correction-r108.md)，分别核对尾部赋值与实际约分。 |
| 给定平方自由底数并要在同一指标核对多个素数 | 用[共同素数筛](../math-gamma-multiple-laguerre-approximants/references/wolfs-simultaneous-sieve-r111.md)检查莫比乌斯组合、各素数的有限误差门槛及实际可认证的赋值。 |
| 两个精确幂次的局部消去是否已给出非零性 | 用[稀疏幂次行列式](../math-gamma-multiple-laguerre-approximants/references/wolfs-power-determinants-r114.md)比较两个高度及其既约分母的乘积。 |
| 第四幂指标要避开实余项的相位零点 | 用[相位差分](../math-gamma-multiple-laguerre-approximants/references/wolfs-power-phase-r115.md)选择指数区间的见证三元组，应用到实余项时匹配振荡主项的误差。 |
| 给定 Aptekarev 递推、连分数、Padé 或多重正交系数 | [整核与递推路线](references/gamma-arithmetic-workflows.md)列出有限证书和常用失败条件，包括约分前后赋值。 |
| 拟用 E/G 函数、算术 Gevrey、Stokes 常数或其他超越性结果 | [函数取值准入](references/gamma-value-transfer.md)逐项匹配对象类、取值点、奇点、扇区和归一化。 |

[方法总表](references/methods.md)给出公开基准和算术验收。[逐篇来源范围](references/source-scope-gamma.md)用于核对版本、物理页和实际依赖。

## γ 路线的证明门槛

先消去额外的 \(\log\)、\(\zeta\) 或辅助常数，再在**同一个无穷指标子列**上证明整数形式的整性、非零性和趋零。若额外常数仍出现，保留实际线性形式并重述目标。固定有限算例只对列出的候选或分母有效。 [共享整数线性形式门槛](../math-integer-linear-form-rates/references/integer-linear-form-proof-gates.md)

对于 Hasse–Jacobi 构造，逐个候选记录全部对数行、谐和项的实际分母和根数。先在同一族上证明足以压过整化成本的余项上界，再检查正侧变号根是否在无穷多组达到最小数。根数严格超过判据时保留未定；搜索中可用必要行筛除输入。

若候选来自实系数投影，每个移位的一条实对数等式仅约束加权总和。转到整数路线前，仍须逐一验证全部素数系数恰为零，并核对调和项整性。

### Gregory 系数的严格有理区间

对给定项数计算 \(z/\log(1+z)\) 的精确系数与尾界。公式及可复算命令见 [Gregory 级数说明](references/blagouchine-coppo-gregory-series.md) 和 [区间与恒等式](references/finite-gamma-workflows.md#gregory-系数的严格有理区间)。
