---
name: math-q-series-rational-approximants
description: 对给定有理 q 和 z 生成 Tschakaloff 递推或 q-对数的精确有理数据，核验有限整数化缩放、交错余项和已证参数域。
---

# q 级数的有理逼近构造

固定来源中的 \(|q|>1\) 与有理参数 \(z\)，按指定的 \(n\) 生成多项式系数。逐项复算约分前的 \(A_n,B_n\) 和带符号的整数化因子。保留缩放基底各因子的来源，记录是否需要额外的分母指数。

若目标涉及无理性度量，另行建立同一无穷指标集上的余项非零、衰减率、系数高度，以及所用常数的适用域。有限整数化可由本技能复算。

## 文献复核采用的构件

- [Tschakaloff finite q-polynomial certificate](references/candidate-04-tschakaloff-polynomial.md)

For a separate finite q-harmonic identity, use the [q-WZ pair](references/amdeberhan-zeilberger-q-wz-harmonic.md).
Provide the two indices and the allowed parameter, and check both the identity and its summation boundary.

## q-对数及几何指数尾

对整数 \(q\ge2\)、有理 \(0\le z<q\)，相邻交错部分和给出
\(\ln_q(1+z)\) 的严格有理区间。对满足 \(0<k<q^{n+1}\) 的
几何指数倒数尾，使用同一 q-对数恒等式：

```sh
python3 -B scripts/q_log_bounds.py q-log --q 2 --z 1/2 --terms 20
python3 -B scripts/q_log_bounds.py geometric-tail --q 2 --n 3 --k 1 --terms 20
```

范围、来源版本、端点 \(k=0\) 的精确公式和与欧拉常数路线的非等价性，见
[q-对数及几何指数尾](references/q-logarithm-path.md)。这只是 q-级数的有限
区间工具，不构造 \(\gamma\) 的整数线性形式。

## 广义 q-对数定理

对 \(\ell_p(x,z)\) 的无理性，必须满足所列有理参数、收敛和非极点假设，
并使用原文的 Padé/Hankel 论证；有限部分和区间不能替代该证明。精确陈述及
与 `ln_q(1+w)` 的专门化见
[广义 q-对数无理性](references/generalized-q-log-irrationality.md)。
