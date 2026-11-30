# 六次数域理想格包的尖点积分权重

OpenAI 的 *Equidistribution of Primitive Sextic Torus Packets*，物理页 8–9，Proposition 2.3 及式 (2.11)。SHA-256 `3d96820596471fc3099f9d73a92d1bce10b991416925374a9d57b36597e41828`。 [固定原稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/primitive-sextic-torus-packets.pdf)

对标记向量绝对坐标积 \(p>0\) 与盒半径 \(r>0\)，令 \(t_j=\log r-u_j\)。原文的正号积分区变成 \(t_j\ge0,\ \sum_{j=1}^{5}t_j\le\log(r^6/p)\)。五维单纯形体积乘上原文的 \(2^6\) 符号因子，给
\[
V(p)=\frac{2^6}{5!}\bigl(\log(r^6/p)\bigr)^5
\quad (p\le r^6).
\]
\(p\ge r^6\) 时体积为 0，包含等号。程序用已有有理对数工具包围自然对数，在非负区间上取五次幂，并向外舍入端点。

可附加 `weighted_ideal_sum`。给定正 `scale` \(X\)、可选正 `normalization` \(C\)（默认 1）和有限 `rows` \([j,d_j]\)，其中 \(1\le j\le X\) 互异且 \(d_j\) 是非负整数。程序包围
\[
C^{-1}\sum_{\text{给定 }j}d_j(1+\log(X/j))^5.
\]
完整理想计数、\(C=Q\kappa\) 的选取、以及从式 (2.11) 的 \(\ll\) 得到概率界都需来源的其他输入。论文的紧性路线还要求统一的零点排除、留数下界与短区间理想计数；等分布还依赖齐性分量与根活动。

~~~sh
python3 scripts/check_sextic_cusp_weights.py examples/sextic-cusp-weights-positive.json
python3 scripts/check_sextic_cusp_weights.py examples/sextic-cusp-weights-rejected.json
~~~
