# Gregory 有理余项区间

给定一个通过[稀疏 Laurent 算术条件](hasse-dyadic-integer-blocks.md)的坐标块，使用本工具直接包围 \(B\gamma-A\)。输入 JSON 有 `block` 和整数 `gregory_cutoff`。`block` 可内嵌普通整数块，也可填写相对当前 JSON 的块文件名。`gregory_cutoff` 至少为 \(d=s+k\)，其中 \(s\) 是移位阶数、\(k\) 是初始逆阶乘系数的消去数。程序复算前置算术行和初始零项。旧尾界是否已判定符号不影响本方法的适用性。

令 \(g_j=|G_j|\) 为 Gregory 系数的绝对值，采用欧拉常数项目第 47 轮的小区间变换 \(z=4y/(1+y)^2\)。固定正测度 \(\omega_0\) 的矩为
\[
 b_i=\frac{i!}{(3/2)_i}\,g_{i+1}.
\]
其中 Gregory 积分来自已发表的历史公式；加权 Hasse 矩是项目在相同归一化下得到的转移。设 \(m_i=(3/2)_s b_{i+k}\)。以 \(m_i\) 解首一 \(s\) 次正交多项式 \(P(z)=\sum_j p_jz^j\)，令
\[
 h=\sum_j p_jm_{j+s},\qquad h\theta_\ell=\sum_jp_jm_{j+s+\ell}.
\]
正测度给 \(h>0\)，各正交根在 \((0,1)\) 内，因而 \(P(1)>0\) 且 \(0<\theta_\ell\le1/P(1)\)。

使用 `block` 的原始参数计算 \(c_i=\sum_n u_n(s+3/2)_i/(n+s)_{i+1}\)。到 \(L\) 的中心是 \(\sum_{i=d}^L h\theta_{i-d}c_i\)，余项半径取
\[
 \frac{h}{P(1)}
 \sum_n |u_n|\frac{(s+3/2)_L}{(n+s)_{L+1}}
       \frac{s+L+3/2}{n-3/2}.
\]
此处用正权上界控制每个尾系数，并对每个 \(n\) 精确求 beta 形式的幂级数尾和。输出原始 \(B\gamma-A\) 的有理包围。若 \(B\ne0\)，按 \(A/B=p/q\)、\(q>0\) 乘 \(q/B\)，重新排序得到既约误差。两端严格同号即可认证非零。若零仍在区间中，结果保留为未定，可增加截断。无理性所需的额外步骤是在同一无穷子列上得到非零且趋零的整数余项。

从本技能目录执行。

~~~sh
python3 -B scripts/enclose_hasse_dyadic_gregory.py examples/hasse-dyadic-gregory-positive.json
python3 -B scripts/enclose_hasse_dyadic_gregory.py examples/hasse-dyadic-gregory-inadequate.json
~~~

同一个公开算例截到 5 时认证非零，截到 2 时保留未定。第 47 轮 \(N=96,512,1024\) 的三组原始输入另用本工具独立复算，所得既约区间均落在项目原有的有理区间内。处理数千位整数的可信本机输入，可用 `python3 -X int_max_str_digits=0 -B` 保留全部端点数字。

正式来源为 Blagouchine，*Journal of Integer Sequences* 20 (2017)，Article 17.3.8，Schröder–Gregory 积分的版本与出处。 [正式刊本](https://cs.uwaterloo.ca/journals/JIS/VOL20/Blagouchine/blag5.html)

| 本机项目文件 | SHA-256 |
| --- | --- |
| `proofs/hasse-dyadic-gregory.md` | `1345b2de3d2efdc2105c86eff963a46e73104daeaebff62390542c4800c97402` |
| `computation/formal/hasse_dyadic_gregory.py` | `b805ad52e4a0fc8f8b33aa8bea0e026469580768e0508949fba56d0d0be0f0b6` |
| `computation/formal/hasse_dyadic_gregory.json` | `9b35db0b247a35ecdeef8262b90411a4b2e5b0194bbae125f99932df2f93a3a4` |
