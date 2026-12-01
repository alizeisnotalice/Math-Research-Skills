# 正 Laurent 块的下一 Hausdorff 矩区间

当已构造正 Laurent 块，且已有 $m_0,\ldots,m_{s-1}$ 为正测度在 $[0,1]$ 上的矩，使用 `scripts/enclose_next_hausdorff_moment.py` 给未知 $m_s$ 计算严格有理区间。输入的 `positive_density_on_open_unit_interval` 是调用者已经证明的前提。脚本还按已知矩的最高次数检查截断 Hausdorff 矩阵：已知次数为 $2k$ 时检查 $H_{k+1}$ 与 $z(1-z)H_k$；已知次数为 $2k+1$ 时检查 $zH_{k+1}$ 与 $(1-z)H_{k+1}$。所有主子式均用有理数精确计算；空的 $H_0$ 允许出现。

若 $s=2k$，下端使用 $P^2$，其中 $P$ 是次数 $k$ 的首一正交多项式。上端使用 $z(1-z)P^2$，其中次数为 $k-1$。若 $s=2k+1$，下端使用 $zP^2$，上端使用 $(1-z)P^2$，两次的次数均为 $k$。每个证书多项式 $D=d_sz^s+\sum_{i<s}d_iz^i$ 给出候选端点

\[
e=-\frac{\sum_{i<s}d_im_i}{d_s}.
\]

测试多项式及其 Hankel 子式在输出中完整列出。端点对应的正原子测度保存已知矩，区间因此在所有有相同已知矩的正测度类中最优。具有区间内部正密度的测度给出严格内部值。脚本还核对
\[
 e_+-e_-\le 4^{1-s}m_0.
\]

输入可选 `affine_gamma_form`。当已有推导给出 $m_s=B\gamma-A$ 且 $B\ne0$，脚本把矩区间转换为严格的 $\gamma$ 区间。该转换不构造 Laurent 块，不验证积分的正性，也不提供整数形式或无理性结论。

本工具来自本机欧拉常数项目第 45 轮。所读证明文件 `hasse-laurent-moment-bounds.md` 的 SHA-256 为 `b0893b6dcbf2a2eb2728fc85a946f75ad1b02fc1b6f7e49946258807a057ad4a`。它的有限区间由第 44 轮的正 Laurent 块提供前提。第 45 轮七平移实例还需要项目的高精度正块重建程序，未纳入这个独立通用检查器。

从技能目录运行。

~~~sh
python3 -B scripts/enclose_next_hausdorff_moment.py examples/hausdorff-next-moment-even.json
~~~
