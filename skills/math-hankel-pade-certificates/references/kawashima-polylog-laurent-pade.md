# 单个多对数的 Laurent--Padé 正常性

对整数 \(r\geq1\)，令

\[
 f_r(z)=\operatorname{Li}_r(1/z)
       =\sum_{k\geq0}\frac{1}{(k+1)^r z^{k+1}}.
\]

给定 \(n\geq0\)，Laurent--Padé 对满足 \(\deg P\leq n\) 及
\(\operatorname{ord}_\infty(Pf_r-Q)\geq n+1\)。令

\[
 H_{m,n}(f_r)=\left(\frac{1}{(i+j+1)^r}\right)_
 {0\leq i<m,\ 0\leq j\leq n}.
\]

Kawashima 的 Lemma 6.6 将第 \(n\) 阶正常性等同于
\(\det H_{n+1,n}(f_r)\ne0\)。Proposition 6.7 以有序单纯形上的正积分证明这个行列式对每个 \(r\geq1,n\geq0\) 非零。因此可用该来源限定的结论认证这一个系列的 Laurent--Padé 正常性。

运行

```sh
python3 -B scripts/certify_polylog_laurent_pade_normality.py --input examples/polylog-laurent-pade-r2-n3.json
```

脚本用 `Fraction` 构造 \(H_{n+1,n}\)，固定 \(P\) 的最高系数为一，解出其余系数，并以

\[
Q=\phi_f\!\left(\frac{P(z)-P(t)}{z-t}\right),\qquad
\phi_f(t^k)=\frac1{(k+1)^r},
\]

重建 \(Q\)。它再直接复算 \(Pf_r-Q\) 的前导 Laurent 系数及行列式比值。输入 `polylog_order=0` 被拒绝，因为原文 Proposition 6.7 的范围从 \(r=1\) 开始。

这个接口的范围是单个多对数 Laurent 级数。它不提供任意系数序列的无限 Hankel 非零性，不核对本文主定理的高度、地点、二项函数或对数幂前提，也不推出 \(\gamma\) 的无理性。

来源为 Makoto Kawashima，*Padé approximations for products of functions*，本机 PDF SHA-256 `a1e94fb46a0c2f6c43dd3ccc673a1c6f7a1927c4fd27c52edf77cceaff90ebf7`，物理页 20--22，Definition 6.1--6.4、Lemma 6.6 和 Proposition 6.7。归档件的题名、作者、24 页长度和版本与 [arXiv:2511.10057v1](https://arxiv.org/abs/2511.10057v1) 一致。该来源目前是预印本，此处采用的只有上述明确的 Laurent--Padé 构件。
