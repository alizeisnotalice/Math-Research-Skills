# 多尺度指数核的有限权重证书

这是 Cogentic 双矩阵博弈论文，初稿物理第 18 页 Lemma 3.3 的可执行有限部分。本机原件为 41 页 PDF，SHA-256 `ed65664e8817e323a1613f95f4fc98689719c86fb2708974bb69cc1edc139485`；其固定 Google Research 修订版应在使用时另行核对。令 `K>=2`、整数 `rho>=4`，并给出非负有理权重 `w_1,...,w_K`，且平均值恰为 1。令

\[
\alpha_k=\rho^{-(k-1)},\qquad k_k(u)=\alpha_k e^{-\alpha_k u},\qquad
W_{k-1}=K^{-1}\sum_{i<k}w_i .
\]

脚本精确计算

\[
a_k=w_k(1-(k-1)/K)-W_{k-1},\qquad
b_k=1-W_{k-1}-(k-1)w_k/K,
\]

并核对 `b_k-a_k=1-w_k`。对
\(m=K^{-1}\sum_kw_kk_k\) 和 \(k_0=K^{-1}\sum_kk_k\)，这正是两条残差恒等式的离散系数账本：

\[
m-m*k_0=K^{-1}\sum_k a_k k_k+E_w,
\quad
(1+\gamma_0)k_0-m*k_0=K^{-1}\sum_k(b_k+\gamma_0)k_k+E_w.
\]

脚本还以有理数累加论文证明中的每一对尺度误差
\(2/(\rho^{|i-j|}-1)\)，给出一个严格的 `residual_pairwise_L1_upper_bound`，并验证其不超过证明所用的几何包络与粗界。这个证书不数值积分指数函数；其输出的上界来自有限有理算术。

运行：`python3 scripts/multiscale_exponential_kernel.py INPUT.json`，其中至少包含 `rho` 和 `weights`，可选有理 `gamma0`。拒绝负权重、非整数几何基、尺度数小于二及平均值不为一的输入。

它只核对 Lemma 3.3 的有限权重代数和该证明中残差的上界链。它不验证 Fourier/Plancherel 引理、连续 Volterra 系统的可解性、论文的全局停机论证或 `1/5`-Nash 结论。
