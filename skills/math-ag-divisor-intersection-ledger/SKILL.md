---
name: math-ag-divisor-intersection-ledger
description: 对已给定的精确除子、公共解消与交叉数表核验局部代数几何接口；不构造几何对象或采纳丰度/Iitaka 主定理。 支持点吹起中零循环的整系数推拉。
---

# 有限除子—交叉数账本

## 相对主化的整倍数账本

当一个 log Calabi--Yau 纤维化的实际拉回恒等式和基底上的主除子见证已经逐素除子列出时，使用下列检查器复放 Corollary 7.2 的最后一步：若 \(p_0\mid r\)、\(\ell\mid r\)，且 \(L+\operatorname{Div}(\psi)/p_0=f^*D_Z\) 与 \(\ell f^*D_Z=\operatorname{Div}(v\circ f)\)，它核对 \(rL=\operatorname{Div}((v\circ f)^{r/\ell}\psi^{-r/p_0})\) 的全部已列素除子系数。

```bash
python3 scripts/check_relative_principal_multiple.py examples/relative-principal-multiple-positive.json
python3 scripts/check_relative_principal_multiple.py examples/relative-principal-multiple-rejected.json
```

反例因所谓的基底主除子并非 \(\ell f^*D_Z\) 而被拒绝。调用者仍须提供收缩、实际拉回恒等式、基底主化和定理其余几何假设；此检查器不求得统一 \(p_0,\ell,r\)，也不构造函数、模部分、b-Cartier 模型或截面空间。详见[相对主化整倍数契约](references/relative-principal-multiple-wave23.md)。

这个构件是 L19 的坐标环消元以外的互补接口：当调用者已经给出公共光滑解消上的除子系数、全体素除子支持或有限交叉数表时，运行 `scripts/ag_divisor_intersection_ledger.py` 进行有理数精确核验。

它可审计八类窄结论：

1. 有效 nef Cartier 除子的分量权重和为零时的逐分量零度数；
2. 公共解消上两个有理形式的除子相等，从而其商无除子；
3. 列全的除子支持中不存在水平分量；
4. 几何基变换后的整 Weil 除子等于给定的主除子证人；
5. 已构造 mixed-intersection 曲线类的零/正 pairing 表。
6. 有理除子的取整截面在正次数倍数下的显式乘法 pole inequality；
7. SNC 支持上 monomial valuation 的有限加权 order/discrepancy 表；
8. 已给 MMP scaling 值的有限 exceptional-discrepancy 和。

所有几何前提（normality、properness、解消、nefness、全支持性、pullback 与交叉数的计算）都必须在 JSON 的 `attestations` 明确由调用者提供。脚本仅验证其后可有限复放的系数等式/不等式，且拒绝浮点数。它不计算 Weil pullback、检查一个映射是否 birational/contractive、证明正交性、验证 generic fibre、构造 rational section，或证明 MMP、abundance、uniform index、Iitaka birationality 或 normalized-volume 主结论。

```bash
python3 scripts/ag_divisor_intersection_ledger.py examples/positive_ledger.json
python3 scripts/ag_divisor_intersection_ledger.py examples/negative_form_mismatch.json
```

第二个例子应返回非零状态：公共解消账本中 `E` 的两个系数不等，故不能声称有常数比值；另一个任务也以正的加权度数拒绝逐分量零结论。输入字段、来源页码和每项条件见 [账本契约](references/ledger-contract.md)。

## 取整除子截面的比值域

使用[取整除子截面的比值域](references/rounded-section-ratio-field.md)。检查收缩映射与有理拉回线性等价，再转移到正次数倍数。

## Wave 17：精确系数传递

运行下列正反例复放三个互补的局部计算：有理除子取整后的截面乘法、SNC
monomial retraction 的加权 order/discrepancy，和 MMP scaling 的 exceptional
差额。它们分别只在调用者给出完整 divisor/valuation/scaling 表与几何 attestations
后有含义；脚本不构造 log resolution、截面空间或 MMP。

```bash
python3 scripts/ag_divisor_intersection_ledger.py examples/wave17-coefficient-transport-positive.json
python3 scripts/ag_divisor_intersection_ledger.py examples/wave17-coefficient-transport-rejected.json
```

参见[三种系数传递接口](references/wave17-coefficient-transport.md)。

## 光滑一维因子的赋值扩张

使用[光滑一维因子的赋值扩张](references/smooth-factor-valuation.md)。给定有限正 log-discrepancy 的除子赋值，核对 Gauss 扩张后长度主项和归一化。

## 有理凸除子分解的截面转移

当同一模型上的精确关系
\(D=\lambda E_1+(1-\lambda)E_2\) 已经给定，且一份非零
\(n\lambda E_1\)-截面和若干 \(n(1-\lambda)E_2\)-截面已列出时，使用
scripts/check_convex_divisor_section_transfer.py 逐素除子重放乘法
\(u\mapsto su\in H^0(nD)\)。它要求 \(n\lambda\) 与
\(n(1-\lambda)\) 都是整数，拒绝浮点数和任何输入/输出极点不等式失败。

~~~
python3 scripts/check_convex_divisor_section_transfer.py examples/convex-divisor-section-transfer-positive.json
python3 scripts/check_convex_divisor_section_transfer.py examples/convex-divisor-section-transfer-rejected.json
~~~

它不同于同一除子取整系统内的 rounded_section_multiplier：这里核验的是两个
不同 \(\mathbb Q\)-除子经**精确凸关系**汇入目标除子的有限截面族。只有已给出的
关系、共同函数域、非零乘子及完整素除子支持可用；不构造 Hodge line、弱正性、
大除子或完整线性系。来源与边界见[有理凸除子截面转移](references/convex-divisor-section-transfer-wave25.md)。

## Jet 截断与有限提升账本

当一个固定的有理截面空间已给出到连续幂零加厚的限制矩阵，以及相邻商
\(V/I^{d+1}\to V/I^d\) 的矩阵时，使用
`scripts/check_jet_truncation_lifting.py` 逐项精确检查交换图、商映射满射和一个
指定截面的有限阶消失：

```bash
python3 scripts/check_jet_truncation_lifting.py examples/jet-truncation-lifting-positive.json
python3 scripts/check_jet_truncation_lifting.py examples/jet-truncation-lifting-rejected.json
```

第二例应非零退出：最后一个截断映射秩亏，且指定截面不在声明的
\(I^3\) 中。本工具只检查由调用者给出的有理矩阵；矩阵真是 moving jet 或
约化支撑加厚的限制、dlt/SNC、残量、混合 Hodge、半充足及环境提升定理全都是
外部前提。见[Jet 截断有限提升契约](references/jet-truncation-lifting-wave26.md)。

## OpenAI 原稿中的方法

- [Stable torus quotient: bounded metric and natural-invariant section return](references/openai-last-b-wave6.md)

- [Big/nef canonical ledger to ampleness](references/big-nef-no-rational-curves-ampleness-wave5.md)
- [Integral `CH_0` under point blowup](references/integral-ch0-point-blowup-wave5.md)
- [Weak-factorization divisorial ledger](references/weak-factorization-divisorial-ledger-wave5.md)

- [OpenAI: local complement and Cartier-section reductions](references/openai-wave4-algebra3-complements.md)
- [OpenAI Wave 4 — adjoint and Iitaka source models](references/openai-wave4-arithmetic3.md)
- [Wave 4 algebra-1: MMP discrepancy and nef-adjoint interfaces](references/wave4-algebra-1-mmp-interfaces.md)
- [Wave 4 algebra-1: cyclic-slice monomial valuation bound](references/wave4-algebra-1-volume-gap.md)
- [Scoped reference. Class VII intersection reduction](references/wave4-algebra-2-class-vii-intersection.md)
- [Scoped reference. Fourfold birational comparison interfaces](references/wave4-algebra-2-fourfold-mmp.md)
- [Flat-local multiplicity comparison boundary](references/wave4-combinatorics2-lech-flat-multiplicity.md)
- [Normalized-length parameter intersection interface](references/wave4-combinatorics2-normalized-length-intersection.md)
- [Numerical obstruction for a small Cohen--Macaulay module](references/wave4-combinatorics2-small-cm-obstruction.md)

## 对角参数理想的有限长度—重数账本

在已指定的正规形式幂级数模型
\(k[[x_1,\ldots,x_h]]\) 中，对角参数理想
\(Q=(x_1^{a_1},\ldots,x_h^{a_h})\) 可用
`scripts/parameter_quotient_multiplicity.py` 做纯整数复算：

```bash
python3 scripts/parameter_quotient_multiplicity.py examples/diagonal-parameter-multiplicity.json
```

它给出 \(\ell(R/Q)=e(Q,R)=\prod_i a_i\)，以及两条不同的有限公式：
\(\ell(R/(x_1^{va_1},\ldots,x_h^{va_h}))=v^h e(Q,R)\) 和
\(\ell(R/Q^n)=e(Q,R)\binom{n+h-1}{h}\)。前者是 Family 193 Theorem 2.5
和 Family 194 (2.1) 中参数幂长度标度的一个可完全复算的正规模型；后者是其
Hilbert--Samuel 基准。它不从一般给出的环、映射或复形推导这些前提，不能验证
flatness、normalized length、Koszul 高同调消失、generic separability、Lech 不等式，
也不能计算任意（非对角）理想的重数。详见[有限参数长度契约](references/diagonal-parameter-multiplicity.md)。

- [Anticanonical ratio-field and invariant-transfer family](references/anticanonical-transfer-family.md)
- [Common-resolution negativity transfer](references/common-resolution-negativity-transfer.md)
- [Nef lines, monomial orders, and birational descent](references/nef-threshold-and-descent.md)

- [Crepant principal-relation transfer](references/crepant-principal-relation-transfer.md)

## 有限精确构件

- [有限环面权与角色移位](references/wave19-torus-character-descent.md)
- [循环赋值切片与 Gauss 长度卷积](references/openai-finite-valuation-slices-wave19.md)

## 轨道权和环面不变乘积

给定源分量上的纤维角色、一个余字符和非零 eigensection 的角色时，运行
`scripts/check_orbit_character_products.py`。它精确核对轨道阶
\(\mu-w\)，并在给定有理凸组合满足
\(\sum_i c_i\alpha_i/r_i=0\) 时清分母，返回角色为零的乘积指数。

```bash
python3 scripts/check_orbit_character_products.py examples/orbit-character-product-positive.json
python3 scripts/check_orbit_character_products.py examples/orbit-character-product-rejected.json
```

此接口需要调用者提供动作、线性化、源分量和各节非零的证明。它不构造
eigensection 或验证半正性与权多面体。参见[轨道权和不变乘积](references/orbit-character-product-wave21.md)。

## Toroidal 体积度量的校正系数

在已给出的 toroidal 等维模型上，使用
`scripts/check_toroidal_volume_correction.py` 复算每个基底素除子上的
\(\max\{0,\min_E((1+a_E)/e_E-1)\}\)。它还要求正系数的供给拉回支持逐项
标记为源模型上的 exceptional。

```bash
python3 scripts/check_toroidal_volume_correction.py examples/toroidal-volume-correction-positive.json
python3 scripts/check_toroidal_volume_correction.py examples/toroidal-volume-correction-rejected.json
```

这个检查只处理现成的有限系数表。模型构造、Jacobian 阶、direct-image 秩和度量结论仍由调用者的几何数据承担。参见[校正系数](references/toroidal-volume-correction-wave21.md)。

## Mori 翻转尾部的有限见证—曲面类账本

对已有的四维翻转尾部，如果来源几何已经给出一个固定有限见证集、离散的目标
log discrepancy 与精确的曲面类秩，运行下列检查器。它将每个见证的严格增长值
限制在 `(1,2]∩m^{-1}Z`，并在见证阶段后检查 `c_2` 的连续严格下降。

```bash
python3 scripts/check_mori_termination_ledger.py examples/mori-termination-ledger-positive.json
python3 scripts/check_mori_termination_ledger.py examples/mori-termination-ledger-rejected.json
```

正例给出两位见证者及 `3,2,1,0` 的有限尾部；反例因同一见证的目标值没有严格
增加而失败。有限见证覆盖、模型的翻转假设和 `c_2` 的几何计算均须单独提供，
而不是由此脚本导出。见 [Mori 尾部有限账本](references/mori-termination-finite-ledger-wave22.md)。

## 终端四维单标签曲面中心的有限回声列表

当调用者已证明终端四维对、完整边界支持，以及一个曲面中心处只有一个光滑标签
时，运行下列命令枚举其全部严格低于 \(2\) 的局部单项式 exceptional valuations：

```bash
python3 scripts/check_terminal_surface_echoes.py examples/terminal-surface-echoes-positive.json
python3 scripts/check_terminal_surface_echoes.py examples/terminal-surface-echoes-rejected.json
```

输入中的 \(b\) 是该标签的边界系数。检查器精确要求所有且仅有
\(j\ge1\) 满足 \(1+j(1-b)<2\) 的 `(j,1)` 阶，并逐项核对 log discrepancy。
它与已有的 Mori 尾部见证账本互补，后者检查已给见证随翻转尾部的离散增长，
本接口生成一个固定一标签曲面中心的完整局部候选表。它不构造终端模型、
SNC 图表或全局 exceptional valuations。详见
[终端单标签曲面回声](references/terminal-surface-echo-enumeration-wave27.md)。

## 多面体曲线锥上的 Kleiman 正性证书

当完整闭曲线锥已经由有限个非零极射线、精确交叉配对矩阵和必要几何
attestations 给出时，使用
`scripts/check_polyhedral_kleiman_ampleness.py` 精确复放
\(K=N+\eta H\)（\(\eta>0\)）在每条射线上的非负/严格正配对：

```bash
python3 scripts/check_polyhedral_kleiman_ampleness.py examples/polyhedral-kleiman-ampleness-positive.json
python3 scripts/check_polyhedral_kleiman_ampleness.py examples/polyhedral-kleiman-ampleness-rejected.json
```

正例返回两条射线上的 `K_pairing` 为 `3/2, 1/2`；反例因 `N` 在 `C2`
上的配对为负而拒绝。只有调用者明确担保曲线锥完整且闭、多面体射线表完整、
交叉数正确、`N` nef、`H` ample 和 Kleiman 准则适用时，才可将有限正性读为
`K` ample。它不建立这些几何前提，也不从 big/no-rational-curves、锥定理或
Kähler 输入推导它们。详见[多面体 Kleiman 正性证书](references/polyhedral-kleiman-ampleness-wave28.md)。
