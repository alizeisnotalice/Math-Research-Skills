---
name: math-sondow-log-fractional-certificate
description: 从 Sondow 的双积分与对数线性形式构造可严格计算的欧拉常数分母排除证书。用于生成 S_n 对数权重、认证分数部分阈值、估计余项或寻找使判据在无穷多个指标成立的方法。
---

# Sondow 对数分数部分证书

从本机原文 arXiv:math/0209070v2（EXT-0010 / G22）蒸馏。核对了物理页 6 的 Theorem 1、页 9 的 Lemma 2、页 10 的 Lemma 3 与 Theorem 4，以及页 11 的 Corollary 6。正式版为 *Proc. Amer. Math. Soc.* 131 (2003), 3335–3344。[原文版本](https://arxiv.org/abs/math/0209070v2)

## 从指标到可检查证书

对整数 n≥1，令 d=lcm(1,…,2n)，B=binom(2n,n)，H₀=0，Hᵢ=Σ₁≤ⱼ≤ᵢ 1/j。计算下列整数权重，直接求对数线性形式，无需展开 Sₙ。

- 对 k=1,…,n，取 wₖ=2d Σᵢ₌₀^min(k−1,n−k) binom(n,i)² (Hₙ₋ᵢ−Hᵢ)。
- log Sₙ=Σₖ wₖ log(n+k)，Sₙ=∏ₖ(n+k)^wₖ。
- Aₙ=Σᵢ₌₀ⁿ binom(n,i)² Hₙ₊ᵢ。Theorem 1 给出 Iₙ=Bγ+(log Sₙ)/d−Aₙ，其中 Iₙ 是将 [x(1−x)y(1−y)]ⁿ/[(1−xy)(−log(xy))] 在单位正方形上积分。dAₙ∈Z，且 0<dIₙ<2⁻ⁿ。

用有限区间包住 log Sₙ。只有区间完全落在同一个单位整数区间中，才可减去该整数认证分数部分。若得到 {log Sₙ}≥2⁻ⁿ，则排除所有既约正分母 q 整除 dB 的 γ=p/q。该证书也蕴含若 γ 有理则 q>2n。需要证明对无穷多个 n 达到阈值，才得到无理性。区间跨越整数或碰不到阈值时，提高精度或报告未判定。

## 搜索与高阶定号

- [有限有界关系搜索](references/dense-relation-search.md)从精确消对数矩阵生成候选，先排除 \(A=B=0\)，再报告长度和 Abel 部分和。搜索范围是输出所列基的系数盒。
- [有符号 Beta 余项证书](references/signed-beta-certificate.md)把同一向量的 \(F_q/H\) 夹在有理端点之间，并比较显式误差。严格分离且消对数时才认证有限非零整线性形式。模型非零但区间未分离时应保留为未判定。

## 素数赋值与有限拟合

- 给定奇素数及半素数幂附近的几个移位，用[共同调和极点](references/sondow-prime-tower-common-pole.md)核对同一核的局部余数，并检验固定权重能否整段消去调和极点。
- 用[Andersen 半截和](references/sondow-andersen-half-prefix.md)通过独立的整数公式核对这个共同核。分母中的整除须在取模前完成，截断位置取半指标。
- 指标为完整端点 \(p^k-1\) 时，用[完整端点压缩](references/sondow-full-endpoint-compression.md)计算高层调和系数的余数，并可增加一层短和交叉核对。
- 合成相邻次数的 Padé 对数权重时，用[局部 Sylvester 像](references/sondow-sylvester-local-image.md)按素数核对系数像与权重公分母，可在小次数精确求唯一提升。

- [精确赋值矩](references/finite-prime-moments.md)复用消对数工具的整数权重，报告每个指标的归一化平均、几何分布基准差和指定素数幂的权重。较大指标可省略逐点权重表。
- [精确加权拟合](references/finite-prime-fit.md)在给定素数集上计算有限最小误差。跨指标拟合以各指标的归一化赋值均值作列，单窗口拟合以逐点赋值作列。保持输入目标、权重及特征中心化方式一致，再用正规方程核对结果。扩大素数集会改变优化问题，无穷指标的判据需要统一控制。

## 本机计算

使用 [精确证书脚本](scripts/sondow_certificate.py)，例如执行 python3 sondow_certificate.py 1 2 3 --terms 24。它将整数 m 写成 2ᵏy，1≤y<2，用 t=(y−1)/(y+1) 的对数奇次幂级数和几何余项做有理上下界。输出有理数端点和被排除分母共同整除的整数。n=1 时 S₁=16，验证 4 log 2 的分数部分大于 1/2。增大指标时，先按整数权重大小决定足以隔离 floor 的精度。

研究用途可先利用素因子归并以合并对数或控制计算宽度。若研究目标是无穷子列，单列要证明的分数部分下界、差分性质或分布结论。Baker 型下界应用前先核对其衰减尺度能否压过本判据的门槛。

## 稠密有限核组合

给定一条明确的整数向量而非搜索一条未证明的无限族时，用 [稠密核有限检查器](scripts/sondow_dense_kernel.py) 重算每个 \(\log S_j\) 的素数指数行、逐素数检查对数消去，并记录
\(s_k=\sum_{j\le k}v_jd_{2j}16^{N-j}\)、\(\ell^1\) 预算和严格余项上界。输入可为连续范围上的稠密列表，也可为带零项的索引对象；零向量会被接受并明确标成不能给出严格正性。

```sh
python3 scripts/sondow_dense_kernel.py examples/dense-zero-relation.json
python3 scripts/sondow_dense_kernel.py examples/dense-log-cancellation-rejection.json --require-exact-cancellation
```

阅读[有限核说明](references/dense-kernel-finite-verifier.md)以核对输入格式、独立行重算和门槛的逻辑范围。Abel 门槛不通过只表示这一充分判据没有认证符号，不能推断积分为负；任何单个有限证书也不能推出无穷子列或 \(\gamma\) 无理性。

若最早非零列为 \(N\)，其余支撑都在 \([N+g,2N]\)，先用[孤立首列整除条件](references/isolated-leading-gap.md)重算尾行和两条首行，筛掉不可能的首系数。

需要从整点极点处的单、二重极点系数提取 \(B\gamma+L-A\) 时，用 [有理核的线性形式](references/rational-kernel-linear-form.md)。q-对数项或几何指数尾是独立的 q-级数对象；使用 [q-级数有理逼近技能](../math-q-series-rational-approximants/SKILL.md#q-对数及几何指数尾)。旧参考页和脚本路径保留为兼容转发。

需要扩充正积分核时，读 [高维双积分推广](references/double-integral-extensions.md)，按原文核对支路和参数域，并另证整数系数变形。

## Prévost 的参数族

给定 `0≤m≤n`，用 [Legendre–Padé 分数部分证书](references/prevost-legendre-fractional-gate.md) 计算 `d_n(-1)^mL_{n,m}` 及有限分母排除。

本证书不承载广义 q-对数的无理性定理；请见 [q-级数有理逼近技能](../math-q-series-rational-approximants/SKILL.md#广义-q-对数定理)。

## 补充来源的方法

- [Prévost 的二进 Legendre–Padé 有理逼近](references/prevost-pade-rational-interval.md)
