---
name: math-m06-covering-space-obstructions
description: 核验覆盖空间、秩一局部系与有限复形中的拓扑或全纯凸性障碍，重点检查提升、扭曲同调、周期覆盖与 CW 维数是否真正匹配。
---

# M06 · 覆盖空间障碍

用于一个几何或有限 CW 问题通过覆盖空间导出矛盾时。先固定覆盖对应的子群、系数局部系、覆盖的维数和所需的结论。不可从无限群、无限覆盖或非零高阶同调本身推出非 Stein、非全纯凸或不存在低维模型。

## 秩一局部系的循环塔

令 (Y) 为有限连通、维数至多二的 CW 复形，(L) 为秩一复局部系，且

\[
H_2(Y;L)=0.
\]

若要排除 (f:F\to Y)，还须有 (F) 是有限连通单纯复形、(b_1(F;\mathbb Q)=0)，并且 (f^*L) 的单值化不平凡。此时不能存在这样的 (f)。

证明的关键可逐步复核。对任一有限二维子复形 (A)，第二扭曲同调自然单射到环境的第二扭曲同调。若 (p:\widehat A\to A) 是无限循环覆盖，取甲板生成元 (z)，在 (R=\mathbb C[z,z^{-1}]) 上写二阶边界为 (D(z))。下推到 (z=1) 是 (D(1))。若 (D(1)) 列满秩，则某个最大子式在 (z=1) 非零，从而是非零 Laurent 多项式。故 (D(z)) 在 (\mathbb C(z)) 上列满秩，并因 (R^m\hookrightarrow\mathbb C(z)^m) 在 (R) 上单射。因此 (H_2(\widehat A;p^*L)=0)。

接着以 (A_i=f_i(F)) 为像。非平凡单值化给 (H_0(A_i;L_i)=0)，Euler 特征数给 (b_1(A_i;\mathbb Q)\ge1)，从而可取满射 (\pi_1(A_i)\twoheadrightarrow\mathbb Z)。由于 (b_1(F;\mathbb Q)=0)，(f_i) 提升到该循环覆盖。提升像 (A_{i+1}) 保留上述同调消失和非平凡单值化，但单形数严格增加，而始终不超过固定三角剖分 (F) 的单形数，矛盾。

这条接口只针对有限二维复形与秩一复局部系。它不认证任意局部系、三维以上复形、有限循环覆盖，或某个构造的 plus construction。需要矩阵级核验时运行 `python3 scripts/check_laurent_minor.py`，并读[循环覆盖的完整条件](references/cyclic-tower.md)。

## 紧有理结点曲线的全纯包障碍

设 (X) 是连通复流形，(Z\subset X) 是紧连通结点曲线且每个不可约分支都是光滑有理曲线。若

\[
\operatorname{im}(\pi_1(Z)\to\pi_1(X))
\]

无限，则在单连通万能覆盖 (\widetilde X) 中，(Z) 的每一个连通提升分支 (W) 都是闭、非紧、局部有限的紧有理曲线并。每个 (f\in\mathcal O(\widetilde X)) 在 (W) 上常值，因此每个 (w\in W) 的全纯包包含 (W) 而非紧。

这里的无限片数来自受限覆盖对应的核。局部有限性还依赖每个分支单连通且 (Z) 只有平滑支或两支结点的局部模型。最大模原理只给出每一紧分支上的常值，连通性才把常数粘合。此结论给出指定点的非紧全纯包。若要推出 (\widetilde X) 非全纯凸，仍须采用全纯凸空间中紧性定义的正确版本。

## 子空间的高阶同调与 Stein 障碍

设复流形 (U) 含闭复子流形 (V)，而 (V) 的同伦型不可能有实维至多 (\dim_\mathbb C V) 的 CW 模型，则 (U) 不是 Stein。实际使用时，要分别核对 (V) 闭嵌入、(V) 的同伦型和 Stein 流形的 CW 维数上界。

一个常用的可计算情形是复环面 (A) 的覆盖。若某覆盖对应的子群使其余自由阿贝尔商秩为 (r)，则该覆盖同胚于 (\mathbb R^r\times(S^1)^{2g-r})。当它是闭嵌入到一个 Stein 复 (g) 维流形中的复子流形时，若 (H_k\ne0) 且 (k>g)，即可产生矛盾。原文实例的 (g=2,r=1) 给出 (\mathbb R\times(S^1)^3) 与 (H_3\ne0)。这个模板不从“无限基本群像”单独推出结论。

三个构件的版本、页码、精确边界和外部依赖见[来源核验](references/sources.md)。

## 相邻的路径消圈材料

路径参数区间的极大消圈可导出弧连接，但它使用连续路径、商拓扑、分离公理和 Zorn 引理。它没有提供覆盖对应子群、局部系或 CW 同调的数据，不能充当本技能中三个障碍接口的前提。其范围和版本见[路径消圈记录](references/historical-arc-cancellation.md)。

## OpenAI 原稿中的方法

- [Hyperbolic one-relator hierarchy interfaces](references/openai-one-relator-hierarchy-wave4-spectral2.md)
- [Triangle-link and Salvetti-coset interfaces](references/openai-triangle-salvetti-wave4-spectral-1.md)

对于自由群中有限生成的候选边群，Stallings 核图可以精确反驳一个
强惰性前提：运行 `python3 scripts/check_strong_inertia_witness.py`。它把给定
`E,S` 的纤维积双陪集账本与 `rbar(S)` 相比；失败即排除源文的 (3.1)，
但通过只覆盖这个指定的 `S`，并不证明对所有 `S` 的强惰性。输入格式、
正反例和 HNN/渐近前提的边界见[有限强惰性障碍](references/strong-inertia-stallings-obstruction.md)。

若有限欧氏三角复形的每个角链接已列为精确有理角度，读[三角链接度量证书](references/triangle-link-metric-certificates.md)，并运行其检查器。它认证链接闭路下界和指定转角距离，几何复形及其全局结论仍须逐项给出。
