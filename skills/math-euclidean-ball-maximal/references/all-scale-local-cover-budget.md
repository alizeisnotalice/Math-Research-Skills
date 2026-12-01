# 全半径的局部覆盖预算

设 \(P\) 是 \(\mathbb R^n\) 上质量为 \(W>0\) 的有限正 Borel 测度，\(\omega_n\) 是单位球体积，\(\alpha>0\)。记 \(G\) 为存在中心开球 \(B(x,r)\) 严格见证 \(P(B(x,r))>\alpha\omega_n r^n\) 的观察点，其中至少 \(\theta\) 比例的球内质量落在至多 \(H\) 个半径 \(\eta r\) 的闭球的并里。覆盖可随观察点和半径改变。对与见证球的交集取并集质量，同一个原子只计一次。在此条件下，
\[
 \frac{\alpha |G|^*}{W}\le \frac{C(n,H,\eta)}{\theta},\qquad
 C(n,H,\eta)=
 \begin{cases}
 \min\!\bigl\{(1+\eta)^n,\,4(1+\eta^2)^{n/2},\,\max(1,\min(2,2\eta))^n\bigr\},&H=1,\\
 3\bigl[1+\eta^2(2H)^{2/n}\bigr]^{n/2}+2\log(2H),&H\ge2.
 \end{cases}
\]
用外测度避免要求任意见证场可测。有效的参数域是整数 \(n,H\ge1\)、\(\eta\ge0\)、\(0<\theta\le1\)。

## 证明接口

令 \(\lambda=\theta\alpha\)。小团并在查询球内捕获的质量 \(m\) 满足严格门槛 \(m>\lambda\omega_nr^n\)。固定 \(\xi>1\)，按 \(W\xi^{-k-1}<m\le W\xi^{-k}\) 依序处理。只要还有任务在并中留下至少 \(m/2\) 未归属质量，就把其中一个有至少 \(m/(2H)\) 未归属质量的团内部分归属为一个新块 \(Q_j\)。每档正质量下界保证有限步停止。总归属质量至多 \(W\)。任一见证在其档结束时得到至少 \(m/2\) 已归属质量。对于参与这一步的块 \(w_j=\|Q_j\|\ge m/(2\xi H)\)。令 \(R_j=(w_j/(\lambda\omega_n))^{1/n}\)、\(b=\eta(2H)^{1/n}\)，则块支撑于以其团心为中心的半径 \(bR_j\) 的闭球，相关查询半径小于 \((2\xi H)^{1/n}R_j\)。

在半径 \(tR_j\) 的排除球外，截断核 \(|x-y|^{-n}\) 的近段用 \(|x-y|^{-2n}R_j^n\) 支配，反演给出每单位块质量的系数 \(\omega_n t^n/(t^2-b^2)^n\)。远段从 \(R_j\) 积分到 \((2\xi H)^{1/n}R_j\)，系数为 \(\omega_n\log(2\xi H)\)。在已经加入截断条件之后，用正性扩大到所有块。计入排除球，得到 \(t^n+2t^n/(t^2-b^2)^n+2\log(2\xi H)\)。取 \(t^2=1+b^2\) 且 \(\xi\downarrow1\)。

若 \(H=1\)，对真实来源交集按质量档贪心选不交代表。每个候选与已选代表共享来源点或自身入选，所得球覆盖常数在 \(\xi\downarrow1\) 时为 \((1+\eta)^n\)。也可沿同一归属构造使用 \(|x-y|^{-2n}\) 的全核。用 \(r^n<2\xi R_j^n\) 将 \(r^{-n}\) 支配为 \(2\xi R_j^n|x-y|^{-2n}\)。此时总费用为 \(t^n+4\xi t^n/(t^2-b^2)^n\)，取 \(t^2=b^2+(4\xi)^{1/n}\) 并令 \(\xi\downarrow1\)，得到 \(4(1+\eta^2)^{n/2}\)。

当 \(H=1\)，实际来源交集的直径至多 \(\min(2,2\eta)r\)。若 \(\eta\le1/2\)，[小直径来源的锐常数](diameter-threshold-weak-one.md)立即给出系数 1。若直径比的上界 \(\xi=\min(2,2\eta)\) 大于 1，把查询半径乘 \(\xi\)，并把 \(\lambda\) 除以 \(\xi^n\)，仍保留原来的严格质量门槛。再用常数 1 的结果，得到系数 \(\xi^n\)。当 \(\theta<1\) 时，脚本按原阈值换算，返回这个系数除以 \(\theta\)。

## 使用

从技能目录运行：

~~~sh
python3 -B scripts/enclose_ball_local_cover_budget.py examples/ball-local-cover-multicluster.json
~~~

JSON 提供 `dimension`、`max_clusters`、`relative_radius`，可选 `captured_fraction`（默认 1）、`root_bits`（默认 24）和 `log_terms`（默认 16）。数值用整数或有理字符串。脚本用整数幂比较核对根区间，用有理反双曲正切级数的尾界包围对数。`formula_intervals` 包围已证明的公式值，`restricted_weak_ratio_upper` 是有效上界。有理公式直接返回精确值，其余公式使用向上包围。若另一项证书对**同一测度、同一阈值**给出完整弱型比 \(T>0\) 的下界，可填 `reference_ratio`；输出 `restricted_fraction_upper_at_reference_ratio` 上界为 \(\min\{1,(C/\theta)/T\}\) 的向上保守值。

当支撑在每次查询球内都有已证明的小球覆盖数，可取 \(\theta=1\)，从而控制该输入类的完整层集。搜索发散见证时，用相同比值下界找出剩余无法被少量集中团解释的体积。覆盖条件由调用者另行证明。脚本核验公式的数值包围。

## 来源

采用并核对本机欧式球研究第 207–209 轮中对有限正测度的主命题及证明；第 67 轮的球外反演公式提供近段积分。固定的源报告标识如下。

| 轮次 | 固定提交 | 报告 SHA-256 |
| --- | --- | --- |
| 207 | `87314429147612f1798b9a547b9da7099db03e9a` | `54df2fd2fb8a3482128d8d630b1f28512b1e67da5d0bac60aba5040b9a024fd8` |
| 208 | `05da867df86f50e1a3a1fcc75abf3d5a6c8900ee` | `5d43d8a8bd6b684f841740edfd5d07c331f317681c2bbd157011a48496da14cd` |
| 209 | `4b561e76134027a0f0c0c0ab4f620aade76b5cec` | `92e061c01ba170407c2d7b1ee61c4410d8de8ae48a7ab75b2e84e8aafa0469e8` |
