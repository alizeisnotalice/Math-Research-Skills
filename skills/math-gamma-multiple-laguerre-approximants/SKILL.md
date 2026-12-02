---
name: math-gamma-multiple-laguerre-approximants
description: 用 Wolfs–Van Assche 的混合型多重 Laguerre 显式有限和生成欧拉常数有理逼近，并审计算术整化、约分、余项和渐近障碍。
---

# 多重 Laguerre 逼近的算术工作台

本机全文 G09 / EXT-0020 对应 arXiv:2404.09799v3，SHA-256 d56423c36c73e318ae6850d1c8a36a309766db668041d9c3161500c54adf9459。具体构造见作者稿物理页 9 Proposition 2.5，整化见页 10 Proposition 2.6，整体估计见页 3 Theorem 1.2。正式引用使用 *Combinatorial and Number Theory* 14 (2025), 141–162。[正式版](https://doi.org/10.2140/cnt.2025.14.141) · [作者稿 v3](https://arxiv.org/abs/2404.09799v3)

## 直接生成系数

设 H₀=0、Hⱼ=Σᵢ≤ⱼ1/i，bₖ=binom(n,k)²/k!，cₖ=binom(n+k,k)，Bₖ=Σ₁≤ℓ≤ₙ (−1)^ℓ binom(n+k,n−ℓ)/ℓ。

- F₂(x)=Σₖ bₖcₖxᵏ。
- F₁(x)=Σₖ bₖ[cₖ(3Hₖ−2Hₙ₋ₖ)+Bₖ]xᵏ。
- 原文的混合型正交函数为 F₁(x)−F₂(x)(γ+log x)。直接研究 γ 取 x=1。
- 取 D=n!·lcm(1,…,n)。Proposition 2.6 给出 n!F₂∈Z[x] 和 DF₁∈Z[x]。同乘 D 后形成整数对 (P,Q)，同时保留约掉 gcd(P,Q) 后的原始整数对。

用 [整数对生成脚本](scripts/laguerre_pairs.py) 复现或扫描小指标，例如 python3 laguerre_pairs.py 1 2 3 8。脚本还核对系数整化命题在每个给定 n 的有限多项式上成立。以 (P,Q) 为基线，给出待研究素数及同一 n 下的整除模式。对统一算术增益的猜想，优先从有限和证明各项的分母与跨项消去，再转为可证明的共同因子下界。

当 \(x=a/b\) 为正有理数，且需要把 Proposition 2.2 的原始 Laguerre 型和 Proposition 2.5 的混合型修正逐系数关联时，用[导数与有理点评证书](references/mixed-laguerre-operator-normalization.md)。它输出缩放后的 \(\gamma+\log(a/b)\) 整数线性型，保留共同因子，且不把有限整化误写成误差或无理性结论。

## 余项和进展判据

- 已有四导数输出格的 Hermite 标准形时，用[本原格的素数幂预算](references/wolfs-primitive-budget-r123.md)核对分母排除、斜率最小提升、连分数候选和实际约分。有限小形式与无穷子序列分别验收。
- 已有两个指标的本原 HNF 时，用[两指标导数格](references/wolfs-two-index-lattice-r128.md)复算和格、连分数候选及约分后保留的素数，再检查无穷序列的非零性条件。
- 已有相邻指标各自的和格 HNF 时，用[相邻和格的双向嵌入与舍入](references/wolfs-adjacent-lattice-embedding-r132.md)计算共同整数倍、精确最近整数及有限缺陷。

- 用[共同素数筛](references/wolfs-simultaneous-sieve-r111.md)核对平方自由底数、莫比乌斯系数和各指定素数的模尾。大指标可仅用有证明的截断证书。
- 两个精确幂次要比较实际有理逼近时，用[既约行列式](references/wolfs-power-determinants-r114.md)核对共同素数上的稳定条件，并单独记录所需的完整既约分母界。
- 要在第四幂指标上避开余项的相位零点时，用[相位差分](references/wolfs-power-phase-r115.md)消去未知相位，认证三指标的有限距离下界。用它选择真实余项时须有非零振荡主项。

- 用[阶乘系数的 \(p\)-进尾界](references/wolfs-factorial-coefficient-r105.md)计算指定素数的局部二阶系数留数与有理截断分母。
- 用[四项倒数修正](references/wolfs-reciprocal-correction-r108.md)从原发表归一化的四个 \(R_n\) 重算修正，输出给定素数及高度的实际约分结果。

- 用[未缩放余项的相邻插值](references/wolfs-crossing-locations-r103.md)对给定指标重算两个余项及插值零点的有理包围。普通整数形式与原稿余项采用不同缩放。
- 用[固定素数幂平移的实际赋值](references/wolfs-local-translate-r104.md)逐项核对头尾分拆、既约分母指数和给定高度的退化。
在 \(x=1\) 研究实际既约分母时，先用[素数位数与约分赋值](references/wolfs-prime-digit-denominators.md)比对模 \(p\) 的位数分解和直接约分。分子留数为零时，该判据保留退化状态。

Theorem 1.2 在 x=1 给出绝对误差 O(exp(−4n^(3/4)+n^(1/2)+3n^(1/4)/8))。用 D 乘清分母时，log Q 的主阶为 n log n。因而论文给出的误差上界乘 Q 以后不足以认证 Qγ−P 趋零。若提出更好的 gcd、参数选择或余项界，用同一缩放计算 log|Q|+log|γ−P/Q|，并另证非消失。绝对误差上界本身不提供误差下界。

要移植到新正交族，先重做权函数、矩消失和分支的推导。通过递推推断主导解时，核对初值、递推起点和投影系数。高精度残差仅用于猜测符号及选择指标；严格非零须有积分符号、行列式或认证区间。

需要 Aptekarev 或 Rivoal 的独立递推作对照时，读 [两条精确对照递推](references/comparison.md)。

从 Gamma 导数矩、Bernoulli 正矩或 Legendre 修正矩开始，读 [三类矩和 Padé 输入](references/legendre-pade-moments.md)。按分支保留余项、归一化和分母门槛。

## 文献复核采用的构件

- [Aptekarev gamma pairs from a finite Jacobi--Laguerre formula](references/jacobi-laguerre-aptekarev-gamma-pairs.md)
