# 整核与递推逼近

给定一块相邻 Sondow 指标上的整向量，优先运行[消对数与定号证书](../../math-sondow-log-fractional-certificate/references/dense-kernel-finite-verifier.md)。在同一个向量上核对素数指数消去、归一化权重的 Abel 部分和、系数长度和余项上界。只提交失败的具体门槛与最小复现实例。固定有限支撑的成功不能代替无穷多个指标上的次指数长度构造。

若输入是有限有理逼近而非整核候选，先区分两类输出。Elsner 的 \(\gamma+\log(a/b)\) 变换给出指定参数的严格误差界。多重 Laguerre 导数变换给出指定有理点的整化混合形式。只有额外对数已精确消去，才能把联合常数的候选交给 \(\gamma\) 证明门槛。 [Elsner 有理逼近](elsner-gamma-log-approximants.md)

需要生成候选时，先用[有限精确搜索](../../math-sondow-log-fractional-certificate/references/dense-relation-search.md)，再用[有符号 Beta 证书](../../math-sondow-log-fractional-certificate/references/signed-beta-certificate.md)比较同一向量的归一化模型与误差。纯数值精度任务可用[Demailly 带方向余项](demailly-b3-directed-enclosure.md)核对指定尺度的严格区间。

若研究的是素数系数能否逼近目标，先算[有限指标的赋值矩](../../math-sondow-log-fractional-certificate/references/finite-prime-moments.md)，再用[多指标加权拟合](../../math-sondow-log-fractional-certificate/references/finite-prime-fit.md)核对有限最小误差。记录允许的素数集随指标如何变化。

若输入是 Aptekarev 的递推近似，先用[约分前后的素数赋值](aptekarev-reduced-prime-valuations.md)核对留在分母里的素数。比较不同指标或诊断模素数递推时，用[三指标评价矩阵](aptekarev-three-shift-rank.md)分别验证有理秩、有限域秩和不可逆的前导系数。出现模素数退化后，再回到同一指标核对实际约分。

要解释同一个素数为何在约分前后有不同阶数，用[阶乘归一化](aptekarev-factorial-normalized-pair.md)核对整数对及比值分解，再用[有限位素数进消去](aptekarev-padic-cancellation.md)比较两个有理项的单位留数。全部所选位消去时，有限位结论保留为未判定，另记精确约分的结果。

要比较不同尺度和截断阶，先用[严格调和数余项](euler-maclaurin-harmonic-envelope.md)包住各项 \(\gamma+\log n\)。[有限对数消去](log-cancelled-em-linear-form.md)逐素数核对对数项，并以实际约分后的分母计整数余项。对给定阶数组合可用[有限搜索](log-cancelled-em-order-grid.md)认证最小值，必要时用独立的 B1 区间分离相邻候选。

## 按对象选择

- **Sondow 分数部分或对数线性形式：** 用 [Sondow 证书](../../math-sondow-log-fractional-certificate/SKILL.md)；有限 \(n\) 只排除列明的有理分母，门槛必须在无穷子列上证明。
- **Hessami Pilehrood 收敛子和非简单连分数：** 用 [欧拉常数连分数递推](../../math-gamma-continued-fraction-recurrence/SKILL.md) 生成精确有限对象；它不自行给出无理性。
- **有限 \([n/m]\) 指数 Padé 与 Hurwitz 余项：** 用 [Prévost–Hurwitz](../../math-prevost-hurwitz-pade-remainder/SKILL.md) 核对接触阶及有符号余项，保留 \(H_s\)、对数和 Hurwitz 值。
- **多重 Laguerre、Hankel、Meijer G 或行列式候选：** 分别用 [多重 Laguerre 逼近](../../math-gamma-multiple-laguerre-approximants/SKILL.md)、[Hankel 正矩工具](../../math-hankel-pade-certificates/SKILL.md)、[Meijer G 保守矩阵场](../../math-gamma-meijer-cmf/SKILL.md) 或 [OpenAI 算术行列式构造](../../math-openai-arithmetic-determinants/SKILL.md)。先分开记录原始系数、共同约分、余项和高度。
- **有限 Euler 级数转广义连分数：** 用 [Euler 级数连分数](../../math-euler-series-continued-fraction/SKILL.md)；它只认证选择的有限恒等式。
- **给定二阶递推和相邻解商：** 用 [Casoratian 精确检查](../../math-order-two-casoratian-audit/SKILL.md) 核对 Wronskian 型数量的传播与商增量，再独立确认目标极限。
- **交错倒数/Pierce 级数：** 用 [交错倒数连分数判据](../../math-alternating-reciprocal-criteria/SKILL.md)；必须证明其全指标增长或整条简单连分数条件。
- **已得到整系数形式的高度与余项界：** 用 [整数线性形式的指数率](../../math-integer-linear-form-rates/SKILL.md)。

## 其他有限整性与余项

相邻首项已化为有理多项式时，按 [Bernstein 区间定号](../../math-l03-rational-and-interval-certificates/references/rational-polynomial-sign.md)认证指定区间；存在性、整化和无限指标适用性仍分别证明。Prévost 路线使用[有限分母排除](../../math-sondow-log-fractional-certificate/references/prevost-legendre-fractional-gate.md)或[二进 Padé 区间](../../math-sondow-log-fractional-certificate/references/prevost-pade-rational-interval.md)。
