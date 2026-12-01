# 有限有理对数线性池

对有限集合上的严格正有理概率向量 \(\pi_1,\ldots,\pi_W\) 和整数指数
\(\alpha_i\)，脚本精确计算
\[
 Z=\sum_x\prod_i\pi_i(x)^{\alpha_i},\qquad
 p_\star(x)=Z^{-1}\prod_i\pi_i(x)^{\alpha_i}.
\]
所有输入坐标严格为正，故负整数指数和每个出现的对数都有定义。脚本把每个正有理数的对数写为素数对数的有限有理线性组合，逐素数核对
\[
 -\log Z+D(p\mathbin\Vert p_\star)
 =\sum_i\alpha_iD(p\mathbin\Vert\pi_i)
 +(\sum_i\alpha_i-1)H(p).
\]
因此输出是代数恒等式的精确证书，没有浮点近似。

非负整数指数时，`normalizer_is_exact_coincidence_probability` 为真，表示
\(Z\) 是相应重复抽样全部取同一值的概率。负指数时该计数解释不可用，恒等式仍在严格正有理输入范围内被核对。

只有指数本身已经是概率权重，即和为一且非负，`simplex_kl_barycenter_gate` 才为真。若把一般非负整数指数除以其总和，所得分数指数池可能含有无理根，因而超出此有理精确程序的范围。

```sh
python3 -B scripts/certify_finite_log_linear_pool.py \
  --input examples/finite-log-linear-pool-positive.json
```

该正例有 \(Z=1/2\) 与 \(p_\star=(3/4,1/4)\)。第二个例子使用指数
\((1,-1)\)，展示精确恒等式仍可用而 coincidence gate 关闭。零坐标输入被拒绝。

## 来源与范围

Akshay Balsubramani, *Information from coincidences*, arXiv:2606.25042v1
(23 June 2026), Theorem 2.1, local physical pp. 7–8. 原稿允许 \(\sigma\)-有限测度、可测非负因子与实指数，并要求 \(0<Z(\alpha)<\infty\) 及相关期望有限。此工具只独立实现其中有限、严格正有理、整数指数的子情形，不处理一般可测空间、未归一化因子、实数指数或原稿的浓缩与大偏差推论。 [原稿记录](https://arxiv.org/abs/2606.25042)
