---
name: math-euler-constant-irrationality
description: 研究欧拉–马歇罗尼常数 γ 的无理性。构造或审计 γ 的 Padé、多重正交、超几何、递推、整数线性形式、分母消去与 Sondow 型判据，也用于核对 E/G 函数、算术 Gevrey 与 Stokes 常数方法能否转移到 γ。
---

# 欧拉常数无理性

用于研究 \(\gamma=\lim_n(H_n-\log n)\) 的逼近、分母排除或无理性路线。先固定本轮结论是有限恒等式/区间、分母排除、无理性，还是无理性指数；候选递推或高精度吻合只是有限证据。[方法和来源选择](references/methods.md) 与 [逐篇来源范围](references/source-scope-gamma.md) 给出按需材料。

## 当前无理性候选的筛选

给定一块相邻 Sondow 指标上的整向量，优先运行[消对数与定号证书](../math-sondow-log-fractional-certificate/references/dense-kernel-finite-verifier.md)。在同一个向量上核对素数指数消去、归一化权重的 Abel 部分和、系数长度和余项上界。只提交失败的具体门槛与最小复现实例。固定有限支撑的成功不能代替无穷多个指标上的次指数长度构造。

若输入是有限有理逼近而非整核候选，先区分两类输出。Elsner 的 \(\gamma+\log(a/b)\) 变换给出指定参数的严格误差界。多重 Laguerre 导数变换给出指定有理点的整化混合形式。只有额外对数已精确消去，才能把联合常数的候选交给 \(\gamma\) 证明门槛。 [Elsner 有理逼近](references/elsner-gamma-log-approximants.md)

需要生成候选时，先用[有限精确搜索](../math-sondow-log-fractional-certificate/references/dense-relation-search.md)，再用[有符号 Beta 证书](../math-sondow-log-fractional-certificate/references/signed-beta-certificate.md)比较同一向量的归一化模型与误差。纯数值精度任务可用[Demailly 带方向余项](references/demailly-b3-directed-enclosure.md)核对指定尺度的严格区间。

若研究的是素数系数能否逼近目标，先算[有限指标的赋值矩](../math-sondow-log-fractional-certificate/references/finite-prime-moments.md)，再用[多指标加权拟合](../math-sondow-log-fractional-certificate/references/finite-prime-fit.md)核对有限最小误差。记录允许的素数集随指标如何变化。

若输入是 Aptekarev 的递推近似，先用[约分前后的素数赋值](references/aptekarev-reduced-prime-valuations.md)核对留在分母里的素数。比较不同指标或诊断模素数递推时，用[三指标评价矩阵](references/aptekarev-three-shift-rank.md)分别验证有理秩、有限域秩和不可逆的前导系数。出现模素数退化后，再回到同一指标核对实际约分。

要解释同一个素数为何在约分前后有不同阶数，用[阶乘归一化](references/aptekarev-factorial-normalized-pair.md)核对整数对及比值分解，再用[有限位素数进消去](references/aptekarev-padic-cancellation.md)比较两个有理项的单位留数。全部所选位消去时，有限位结论保留为未判定，另记精确约分的结果。

要比较不同尺度和截断阶，先用[严格调和数余项](references/euler-maclaurin-harmonic-envelope.md)包住各项 \(\gamma+\log n\)。[有限对数消去](references/log-cancelled-em-linear-form.md)逐素数核对对数项，并以实际约分后的分母计整数余项。对给定阶数组合可用[有限搜索](references/log-cancelled-em-order-grid.md)认证最小值，必要时用独立的 B1 区间分离相邻候选。

## 按输入路由

- **Sondow 分数部分或对数线性形式：** 用 [Sondow 证书](../math-sondow-log-fractional-certificate/SKILL.md)；有限 \(n\) 只排除列明的有理分母，门槛必须在无穷子列上证明。
- **Hessami Pilehrood 收敛子和非简单连分数：** 用 [欧拉常数连分数递推](../math-gamma-continued-fraction-recurrence/SKILL.md) 生成精确有限对象；它不自行给出无理性。
- **有限 \([n/m]\) 指数 Padé 与 Hurwitz 余项：** 用 [Prévost–Hurwitz](../math-prevost-hurwitz-pade-remainder/SKILL.md) 核对接触阶及有符号余项，保留 \(H_s\)、对数和 Hurwitz 值。
- **广义 Eta 的纯有理交错区间：** 用 [Gumbel Eta 区间](references/gumbel-eta-alternating-interval.md) 对 \(\eta(r)=\gamma(r)+\delta(r)/e\) 作有限候选排除。\(r=1\) 仍含 \(\delta/e\)，不产生 \(\gamma\) 单独的结论。
- **多重 Laguerre、Hankel、Meijer G 或行列式候选：** 分别用 [多重 Laguerre 逼近](../math-gamma-multiple-laguerre-approximants/SKILL.md)、[Hankel 正矩工具](../math-hankel-pade-certificates/SKILL.md)、[Meijer G 保守矩阵场](../math-gamma-meijer-cmf/SKILL.md) 或 [OpenAI 算术行列式构造](../math-openai-arithmetic-determinants/SKILL.md)。先分开记录原始系数、共同约分、余项和高度。
- **给定指标的严格有限证据：** 用 [Brent–McMillan 有理区间](references/brent-mcmillan-enclosure.md)、[Poisson 调和区间](references/poisson-harmonic-enclosures.md)、[Elsner 变换](references/elsner-transform.md)、[Elsner 的 \(\gamma+\log(a/b)\) 逼近](references/elsner-gamma-log-approximants.md)、[混合形式和高度](references/mixed-log-height-audit.md)、[有限有理级数](references/finite-rational-series.md) 或下列 Gregory 系数区间。
- **Mortici 二次有理对数加速：** 用 [Mortici 二次种子](references/mortici-quadratic-asymptotic-seed.md) 得到高阶数值起点，再用独立严格区间验收。它只有渐近结论，不能产生有限余项、分母排除或无理性结论。
- **二进制位数 Vacca 截断：** 用 [Vacca 有理级数](references/finite-rational-series.md) 的精确部分和和分块正尾界。它适于有限有理候选排除；其 LCM 并未给出缩小的整线性形式。
- **无对数的有限 Bernoulli 包络：** 用 [Bernoulli 包络区间](references/blagouchine-bernoulli-enveloping-interval.md)。它给出相邻两项之间的严格有理端点；级数本身发散，故只能在指定有限阶使用。
- **阶乘截断的分数部分：** 用 [Hančl–Kristensen 精确残数](references/hancl-kristensen-factorial-fractional-criterion.md) 生成 \(A_N\) 的有限有理分数部分。沿此判据推出 γ 无理性，需要另证整条序列具有无理聚点或无穷多个聚点。
- **加速的调和数与对数线性形式：** 用 [变换调和区间](references/transformed-harmonic-gamma-interval.md) 保留有限 \(S_j=H_j-\log(j+1)\) 线性形式，并合并出版版的几何余项与有理对数区间。
- **有理自变量 digamma 与 \(\gamma\) 的联合常数：** 用 [Gauss 分解与准入门](references/rational-digamma-gauss-admission.md) 化简 \(\psi(a/q)+\gamma\)，并记录已发表的超越性结论。它不判定 \(\gamma\) 本身。
- **任意整数基数的正项有理截断：** 用 [base-​B Addison 严格区间](references/base-b-addison-gamma-enclosure.md)。它在 $n<B^K$ 时给出精确有理端点和显式正尾界；二进制 Vacca 工具仍是独立且保留的路线。
- **有限 Euler 级数转广义连分数：** 用 [Euler 级数连分数](../math-euler-series-continued-fraction/SKILL.md)；它只认证选择的有限恒等式。
- **给定二阶递推和相邻解商：** 用 [Casoratian 精确检查](../math-order-two-casoratian-audit/SKILL.md) 核对 Wronskian 型数量的传播与商增量，再独立确认目标极限。
- **交错倒数/Pierce 级数：** 用 [交错倒数连分数判据](../math-alternating-reciprocal-criteria/SKILL.md)；必须证明其全指标增长或整条简单连分数条件。
- **已得到整系数形式的高度与余项界：** 用 [整数线性形式的指数率](../math-integer-linear-form-rates/SKILL.md)。

## γ 路线的证明门槛

先确认目标余项只含 \(\gamma\)，或明确保留所有额外 \(\log\)、\(\zeta\) 或辅助常数并改写结论；不能把多常数逼近当作 \(\gamma\) 的无理性证明。随后按[共享整数线性形式门槛](../math-integer-linear-form-rates/references/integer-linear-form-proof-gates.md)在同一指标子列上处理归一化、整化、非零和趋零。

对于 E/G 函数、算术 Gevrey、1-求和或 Stokes 常数路线，先核对对象类、取值点、奇点、扇区和归一化；读[算术 Gevrey 与 CDT 接口](references/arithmetic-gevrey.md)、[E-算子与和乐界准入](references/e-operator-holonomy-admission.md)及[E-value 归一化门槛](references/e-value-normalization-gate.md)。这些准入条件本身不提供 \(\gamma\) 的表示或无理性。

## 有限余项与补充接口

相邻首项已化为有理多项式时，按 [Bernstein 区间定号](../math-l03-rational-and-interval-certificates/references/rational-polynomial-sign.md)认证指定区间；存在性、整化和无限指标适用性仍分别证明。Prévost 路线使用[有限分母排除](../math-sondow-log-fractional-certificate/references/prevost-legendre-fractional-gate.md)或[二进 Padé 区间](../math-sondow-log-fractional-certificate/references/prevost-pade-rational-interval.md)。

### Gregory 系数的严格有理区间

给定正整数 \(N\)，由 \(z/\log(1+z)\) 的有理幂级数系数计算
\(S_N\)，并以剩余系数质量给出严格上界
\(S_N+R_N/(N+1)\)。公式、原始来源和误差证明见
[Gregory 级数说明](references/blagouchine-coppo-gregory-series.md)。

~~~sh
python3 -B scripts/gregory_series_interval.py --terms 5
~~~

可用 [五项输入](examples/gregory-series-n5.json) 复跑。输出端点和系数都
是精确有理数，可用于排除给定有理候选或核对 Gregory 系数。它不提供整性、
非零性或分母增长，因而不单独给出无理性结论。

### 二进制 Vacca 有理区间

对整数 \(K\ge1\)，精确累加到 \(2^K-1\)，再用各二进制长度块的正尾界
给出 \(\gamma\) 的开区间。该路线来自 Sondow 的 Vacca 位数恒等式，独立于
Addison 的基数块核和 Gregory 系数路线。

~~~sh
python3 -B scripts/vacca_binary_interval.py --blocks 5 --candidate 1/2 --self-test
~~~

结果只认证该输入下的有限区间和有理候选排除；即使将部分和清分母，尾项也
没有随该分母缩小，不能由此推出 \(\gamma\) 无理。细节、版本和尾界证明见
[Vacca 有理级数说明](references/finite-rational-series.md)。

### Bernoulli 有理包络（有限阶）

Blagouchine 的有限包络在 \(N\geq0\) 时只计算 Bernoulli 有理数，产生
两个严格夹住 \(\gamma\) 的端点；不含对数近似，也不把形式级数延拓到无穷。

~~~sh
python3 -B scripts/bernoulli_enveloping_gamma_interval.py --terms 2 --self-test
~~~

这给出 \(23/40<\gamma<1459/2520\)。端点和递推均用 `Fraction` 精确计算；
公式、版本和发散边界见 [Bernoulli 包络说明](references/blagouchine-bernoulli-enveloping-interval.md)。
它只能提供给定 \(N\) 的有限区间，不能建立整系数形式、非零性或 \(\gamma\) 无理性。

### Mortici 二次有理对数种子（非认证）

Mortici 的二次修正保留一个精确有理数的对数，并有
\(n^5(\mu_n-\gamma)\to3959/806400\)。它适合在严格核验之前快速取得
数值种子，但该极限不是有限阶误差界。

```sh
python3 -B scripts/mortici_quadratic_gamma_seed.py --n 1000 --precision 80
```

输出的 `mu_decimal` 不能作为已认证的 \(\gamma\) 小数，也不支持任何分母
下界。需要这些结论时改用 [Brent--McMillan 有理区间](references/brent-mcmillan-enclosure.md)。

### Base-​B Addison 正项区间

对任意整数 $B\ge2$、块数 $K\ge1$，按正式发表的 base-$B$ Addison
级数精确求和至 $B^K-1$，并用分块几何级数上界认证正余项。

~~~sh
python3 -B scripts/base_b_addison_gamma_interval.py --base 3 --blocks 4
~~~

可用 [base-3 输入](examples/base-b-addison-b3-k4.json) 复跑。输出上下端点、
尾界皆为精确有理数；它只认证有限区间，不给出 $\gamma$ 的无理性。

### 变换调和线性形式的严格区间

出版版 Corollary 3 的有限变换把 \(H_j\) 与 \(\log(j+1)\) 保持为同一
线性形式，误差按显式几何界处理。对数用正有理 atanh 级数包围。

```sh
python3 -B scripts/transformed_harmonic_gamma_interval.py --n 1 --log-terms 64 --candidate 1/2
```

该程序输出有限线性形式的严格端点和缩放残数区间。它不建立公共分母、
非零性或无理性。

### 有理 digamma 的 Gauss 分解

对 \(0<a<q\)，下面的工具输出 \(\psi(a/q)+\gamma\) 的精确有限
Gauss 三角对数分解，并确认 Murty--Saradha 定理的输入条件。

~~~sh
python3 -B scripts/rational_digamma_gauss_gate.py --numerator 1 --denominator 4
~~~

示例的简化形式是 \(-\pi/2-3\log2\)。有理参数 digamma 加
\(\gamma\) 的超越性与 \(\gamma\) 的无理性是不同命题，后者仍需要
整数线性形式的无穷指标证据。

### 阶乘截断的条件性残数

Hančl--Kristensen 的 Corollary 4.2 给出一个与前述 Padé 和变换调和
路线不同的阶乘截断分数部分序列。可精确重放有限 \(A_N\)：

```sh
python3 -B scripts/hancl_kristensen_gamma_residue.py --max-n 4
```

例如 \(A_1=0\)、\(A_2=1/35\)。这些是有限有理算术核对，恰好说明单个或
有限多个残数不能证实该序列有无理聚点或无穷多个聚点。不要将此输出提升为
γ 的无理性结论。

按需要读取：[阶乘分数部分判据](references/hancl-kristensen-factorial-fractional-criterion.md)、[有理调和残数](references/rational-harmonic-residue-algorithm-ext0062.md)、[全 \(n\) 多重校正区间](references/c07-multiple-correction-certified-gamma-bound.md)、[微解/有理逆 Laplace](references/microsolution-rational-laplace-admission.md)、[广义常数线性形式](references/supp-c07-05-linear-forms.md)、[Mahler 专化](references/supp-c07-05-mahler.md)、[调和-\(\zeta\)/log-sine 接口](references/supp-c07-09.md)与[非 holonomic 拒绝边界](references/supp-c07-10-nonholonomic-sequences.md)。

## 补充来源中的方法

- [Quantitative size gate for a Nilsson--Gevrey decomposition](references/supp08-g-operator-size.md)
- [Hypergeometric mod-℘ Frobenius gate](references/supp08-hypergeometric-frobenius.md)
- [Strict E-function logarithm admission gate](references/supp19-e-function-logarithm-admission.md)

## 文献复核采用的构件

- [E-function value-independence gate](references/e-function-lindemann-weierstrass-ext0122.md)
- [E-function polynomial-quotient gate](references/e-function-polynomial-quotient-ext0114.md)
- [E-算子的快速衰减周期配对](references/e-operator-period-pairing-ext0264.md)
- [Lucas-congruence function-independence boundary](references/g-function-lucas-independence-ext0230.md)
- [G-function values outside the initial disk](references/g-function-outside-disk-dimension-ext0253.md)
- [Shifted G-function value-space gate](references/g-function-shifted-value-dimension-ext0267.md)
- [Mellin zeta-series gate](references/zeta-mellin-series-boundary-ext0257.md)

- [Brent--McMillan B1 的有限递推](references/brent-mcmillan-b1-1980.md)
- [E-function exceptional-value admission](references/e-function-exceptional-value-admission.md)
- [Euler--Mascheroni 指数动机的条件结论门槛](references/exponential-motive-conditional-gate-fresan-jossen.md)

- [`Ein(1)` as the unique analytic cancellation of gamma and delta](references/ein-gamma-delta-uniqueness-ext0360.md)
- [Rational-term Newton series for Euler's constant](references/rational-newton-gamma-series-ext0023.md)
