# 有限区间与恒等式

在各实现中记录端点是否严格。诊断候选时保存方程原有的额外常数及实际分母。

- **广义 Eta** 用 [交错区间](gumbel-eta-alternating-interval.md)核对 \(\eta(r)=\gamma(r)+\delta(r)/e\)。
- **严格区间** 选 [Brent–McMillan](brent-mcmillan-enclosure.md)、[Poisson 调和区间](poisson-harmonic-enclosures.md)或 [Elsner 变换](elsner-transform.md)。
- **其他有限线性形式** 见 [混合形式和高度](mixed-log-height-audit.md) 与 [Elsner 的 \(\gamma+\log(a/b)\) 逼近](elsner-gamma-log-approximants.md)。

- **变换调和数** 用 [几何尾界](transformed-harmonic-gamma-interval.md)包住有限的调和数与对数组合。
- **任意整数底** 用 [Addison 严格区间](base-b-addison-gamma-enclosure.md)记录块数和严格正尾界。
- **有理自变量 digamma** 用 [Gauss 分解](rational-digamma-gauss-admission.md)保存三角对数项及定理的适用条件。
- **高精度数值种子** 用 [Mortici 二次校正](mortici-quadratic-asymptotic-seed.md)生成近似，并用独立的严格区间验收。

## 脚本复跑

### Gregory 系数的严格有理区间

给定正整数 \(N\)，由 \(z/\log(1+z)\) 的有理幂级数系数计算
\(S_N\)，并以剩余系数质量给出严格上界
\(S_N+R_N/(N+1)\)。公式、原始来源和误差证明见
[Gregory 级数说明](blagouchine-coppo-gregory-series.md)。

~~~sh
python3 -B scripts/gregory_series_interval.py --terms 5
~~~

可用 [五项输入](../examples/gregory-series-n5.json) 复跑。输出端点和系数都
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
[Vacca 有理级数说明](finite-rational-series.md)。

### Bernoulli 有理包络（有限阶）

Blagouchine 的有限包络在 \(N\geq0\) 时只计算 Bernoulli 有理数，产生
两个严格夹住 \(\gamma\) 的端点；不含对数近似，也不把形式级数延拓到无穷。

~~~sh
python3 -B scripts/bernoulli_enveloping_gamma_interval.py --terms 2 --self-test
~~~

这给出 \(23/40<\gamma<1459/2520\)。端点和递推均用 `Fraction` 精确计算；
公式、版本和发散边界见 [Bernoulli 包络说明](blagouchine-bernoulli-enveloping-interval.md)。
它只能提供给定 \(N\) 的有限区间，不能建立整系数形式、非零性或 \(\gamma\) 无理性。

### Mortici 二次有理对数种子（非认证）

Mortici 的二次修正保留一个精确有理数的对数，并有
\(n^5(\mu_n-\gamma)\to3959/806400\)。它适合在严格核验之前快速取得
数值种子，但该极限不是有限阶误差界。

```sh
python3 -B scripts/mortici_quadratic_gamma_seed.py --n 1000 --precision 80
```

输出的 `mu_decimal` 不能作为已认证的 \(\gamma\) 小数，也不支持任何分母
下界。需要这些结论时改用 [Brent--McMillan 有理区间](brent-mcmillan-enclosure.md)。

### Base-​B Addison 正项区间

对任意整数 $B\ge2$、块数 $K\ge1$，按正式发表的 base-$B$ Addison
级数精确求和至 $B^K-1$，并用分块几何级数上界认证正余项。

~~~sh
python3 -B scripts/base_b_addison_gamma_interval.py --base 3 --blocks 4
~~~

可用 [base-3 输入](../examples/base-b-addison-b3-k4.json) 复跑。输出上下端点、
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

按需要读取：[阶乘分数部分判据](hancl-kristensen-factorial-fractional-criterion.md)、[有理调和残数](rational-harmonic-residue-algorithm-ext0062.md)、[全 \(n\) 多重校正区间](c07-multiple-correction-certified-gamma-bound.md)、[微解/有理逆 Laplace](microsolution-rational-laplace-admission.md)、[广义常数线性形式](supp-c07-05-linear-forms.md)、[Mahler 专化](supp-c07-05-mahler.md)、[调和-\(\zeta\)/log-sine 接口](supp-c07-09.md)与[非 holonomic 拒绝边界](supp-c07-10-nonholonomic-sequences.md)。
