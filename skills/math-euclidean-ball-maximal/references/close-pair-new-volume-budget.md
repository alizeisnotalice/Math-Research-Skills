# 近距离点对与低方差新增体积预算

`scripts/check_ball_close_pair_budget.py` 把第 233 轮的两个完整分区结论变成有理输入门槛与参数预算。输入是维数 (n)、(0<\gamma<1)，以及可选的低方差比例 (0\le v<1/2)。全程用有理数，指数项采用

\[
 e^{-n(1-\gamma)/2}\le\frac1{1+n(1-\gamma)/2}.
\]

设 (P_S=P|_S/P(S))，临界半径 (R_S)，并令

\[
a_S(\gamma)=(P_S\otimes P_S)\{(y,z):\lvert y-z\rvert\le\gamma R_S\}.
\]

在**完整的**全非空子集、按半径排序并扣除较早区域的临界新增区分区中，第 233 轮证明

\[
 \sum_S T_S a_S(\gamma)
 \le \frac{C}{1-\gamma}+e^{-n(1-\gamma)/2}T,
 \qquad C=\frac4{1-e^{-1}}.
\]

脚本把 (C) 有理地上包围为 (32/5)。这条式子控制的是原始完整分区的加权和。它不适用于任意删减、重新排序或单独指定的一组球。

若 (operatorname{Var}(P_S)\le vR_S^2)，并选 (sqrt{2v}<\gamma<1)，则

\[
 a_S(\gamma)\ge\alpha=1-2v/\gamma^2.
\]

取 (β=\alpha/2)。当 (β\ge e^{-n(1-\gamma)/2}) 时，第 233 轮的射线预算给

\[
 \sum_{S:\operatorname{Var}(P_S)\le vR_S^2}T_S
 \le\frac{2K(\beta)}\alpha,
\]

其中

\[
 c=1-\frac{1-\beta^{1/n}}{1-\gamma},
 \qquad K(\beta)=\frac{2+n\log(1/c)}{1-e^{-1}}.
\]

程序用向下二进制根给出 (c) 的下界，以正 `atanh` 级数给出 (log(1/c)) 的上界，并用 (1/(1-e^{-1})<8/5)。如果这些显式充分门槛失败，结果是拒绝，表示本证书未能给出界。

可选 `atoms` 和 `rows` 仅作有限精确诊断。每行以平方距离比较计算 (a_S)，以重心计算 (operatorname{Var}(P_S)/R_S^2)。行不被视为完整临界分区，因此脚本不会将其 `weak_cost` 加入任何一般全局结论。

```sh
python3 -B scripts/check_ball_close_pair_budget.py --input examples/ball-close-pair-budget-positive.json
python3 -B scripts/check_ball_close_pair_budget.py --input examples/ball-close-pair-budget-rejected.json
python3 -B scripts/check_ball_close_pair_budget.py --self-test
```

来源为本地 `Math-Research-euclidean-20261011/euclidean-ball-maximal` 第 233 轮，提交 `75a88be`。报告 SHA-256 为 `8e41ea67d1ca5cb90239df4176a322fd437f4729da070954e006cf5582866ebe`，验证器 SHA-256 为 `e38a967b4be845b2d2177acede14c5ae4d76d7f82c0cee253dd57c1de070c5fd`。原验证器以 336 个一维有理配置和 136 个额外贡献半径检查了射线尺度窗。该工具不会给出一般无维弱型上界或发散构造。


有限维数时，该工具使用 \((1+(1-\gamma)/2)^{-n}\) 包围指数项。低方差上界可在有理下界严格认证 \(\beta^{1/n}>\gamma\) 时启用径向尺度公式。其余已符合方差阈值的输入使用 \(3^n\) 覆盖上界。
