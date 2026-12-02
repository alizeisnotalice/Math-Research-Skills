# 反向配对的成功球内部覆盖

设 \(P\) 是 \(\mathbb R^n\) 上质量 \(W>0\) 的有限正 Borel 测度，\(\omega_n=|B_2^n|\)，\(\alpha>0\)。令 \(A\) 为有严格中心球见证 \(B(x,r)\) 的点集：在 \(B(x,r)\) 内，至多 \(H\) 个半径 \(hr\) 的闭球之并截获至少 \(\theta P(B(x,r))\) 的质量。小球可随 \(x,r\) 改变。设
\[
b=h(2H)^{1/n}.
\]
当 \(H\ge1\) 且 \(b<1\) 时，令 \(\lambda=\theta\alpha\) 后对截获部分应用分档归属，得到
\[
 \frac{\alpha|A|^*}{W}\le\frac{C_{\rm opp}(n,H,b)}{\theta},\qquad
C_{\rm opp}=1+2\log(2H)+n\log\frac1{1-b^2}
 +\frac{2\sqrt n\,b}{\sqrt{1-b^2}}. \tag{1}
\]

这是按全半径计算的条件上界，条件作用于成功球**内部**截获的质量。只掌握四倍球或扩大邻域的覆盖时，先核对实际截获质量。单团时可与[全半径局部覆盖预算](all-scale-local-cover-budget.md)中的直径界比较。计算 (1) 的严格门槛为 \(b<1\)。

## 为什么是 \(nb^2\) 费用

把截获质量按 \(m\) 的几何档次归属为互不相交的块 \(Q_j\)，每块质量 \(w_j\) 至少为所属见证截获质量的 \(1/(2H)\)。令
\(R_j=(w_j/(\lambda\omega_n))^{1/n}\)。该块支撑在以小球心 \(z_j\) 为心、半径 \(bR_j\) 的球内。移去 \(\bigcup_jB[z_j,R_j]\) 的费用至多 \(W/\lambda\)。

对余下查询点，以 \(|x-y|^{-n}\) 的截断积分支付归属质量。缩放 \(R_j=1\)，若 \(|y-z_j|=d\le b\)，沿相反方向配对给出离开单位球的距离
\[
t(\vartheta)t(-\vartheta)=1-d^2,
\quad
\int_{|x-z_j|\ge1,\ |x-y|<L}|x-y|^{-n}dx
=n\omega_n\,\mathbb E_\vartheta[\log(L/t(\vartheta))]_+.
\]
以 \(|\operatorname{arsinh}u|\le|u|\) 和 \(\mathbb E(\vartheta\!\cdot y)^2=d^2/n\) 控制该积分，再令分档比趋于一，即得 (1)。因此当 \(nb^2\) 小且 \(b\) 远离一时，该分支避免旧近段项 \(3(1+b^2)^{n/2}\) 的指数增长。

## 有理输入与复核

从技能目录运行以下命令。

~~~sh
python3 -B scripts/enclose_ball_opposite_pair_cover.py \
  examples/ball-opposite-pair-cover-positive.json
~~~

输入 `dimension`、`max_clusters`、`relative_radius` 和可选的
`captured_fraction` 都是整数或有理字符串。脚本以有理数比较
\(h^{2n}(2H)^2<1\)，并用有理 `atanh` 级数和定向根区间包围 (1)；它不从原子坐标自动证明覆盖假设。正例 \(n=2,H=2,h=1/8\) 有 \(b^2=1/16\)，并且在同一参数下严格优于旧多团公式。拒绝例 \(h=3/4\) 有 \(b^2=9/4\)，故不能运行本证书。

## 来源

本机欧式球项目第 331 轮，提交 `7cdffe1d2d5f9e8c789d427da568e8ea53ac24e6`，报告 SHA-256 `e16bbe7c2e4c95a79b12e2a94ff7ea6a5ee8be5d1ed0f6ec7dd0c0474f24d0ec`，复核脚本 SHA-256 `a164b30c4156080e65bbe54ce241718ba9057a48d06b82169fea13d09e203faf`。本次只重放其有限常数与球面径向积分检查；一般测度结论的范围以该轮给出的分档归属证明为准。
