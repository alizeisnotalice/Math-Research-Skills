# 可数无限 LP 的有限外截断证书

Kuntz--Thomas--Stan--Barahona 给出的对象是可数集 \(\mathcal X\) 上的非负 \(\ell^1\) 测度 \(\rho\)：
\[
\rho H=\phi,\qquad \rho(g)=1,\qquad \rho(w)\le c.
\]
其中 \(H\) 为 Metzler 矩阵，\(G\ge0\) 的行和为 \(g\)，\(w\) 是有限子水平集的 norm-like 函数。令 \(\mathcal X_r=\{w<r\}\)。对所有没有来自 \(\mathcal X_r^c\) 入边的列组成 \(\mathcal E_r\)，论文的有限外近似只在 \(\mathcal E_r\) 强加平衡式，并要求
\[
1-ca_r\le \rho^r(g)\le1,\qquad \rho^r(w)\le c,\qquad \rho^r\ge0,
\]
其中必须有全局尾界 \(\sup_{x\notin\mathcal X_r}g(x)/w(x)\le a_r\)。这不是把边界行任意删去的普通有限流 LP。

对 \(f\in\mathcal W\)，若另有全局、可证明的
\[
B_f(r)\ge\sup_{x\notin\mathcal X_r}|f(x)|/w(x),
\]
则有限最小值 \(l_f^r\) 给出
\[
l_f^r-cB_f(r)\le l_f.
\]
脚本 [`../scripts/check_cilp_outer_truncation.py`](../scripts/check_cilp_outer_truncation.py) 不调用浮点 LP 求解器。它核对有限有理原始点以及该有限最小化 LP 的有理对偶下界 \(D\)，输出保守的 \(D-cB_f(r)\)。原始点与对偶点同时提供时，脚本还核对 \(D\le \rho^r(f)\)。

## 不能省略的无限状态条件

有限表格本身不能证明任一遗漏状态的转移、目标、尾界或可行性。输入中的下列断言都是**外部条件**，脚本只要求其被显式声明：完整状态空间上的 Metzler/非负性，\(w\) 的 norm-like 性与真实子水平集截断，所有 \(H\) 列有限支持，\(\mathcal L\) 非空，对所有无限可行点成立的矩界，\(a_r\) 和 \(B_f(r)\) 的全局尾界，以及 \(\mathcal E_r\) 每一行没有遗漏入项。任何一项未独立证明时，输出只是一份有限 LP 算术检查，不能推出无限 CILP 的界。

Theorem 3.5 还需要完整 Assumption 2.2，才把一族 \(\mathcal L_r\) 的弱星聚点送回 \(\mathcal L\)；它不是单个截断的可行性结论。Theorem 4.1 另外要求 \(\mathcal L\) 有最小点，且需要逐状态有限 LP 的下界与 \(1_{\mathcal X_r}\) 的有限上界，才得到其 \(\Gamma_r\) 误差公式。上面的脚本不声称执行该最小点算法。

## 来源与版本

本机原件已直接哈希为 SHA-256 `92b542665234ed99a83af24bd903a18980895207ca6d1f3e26fc09c10e6dae13`（353,166 bytes；22 物理页），其首页为 arXiv:1810.03658v3，2020-12-01。直接读取的物理页为 Assumption 2.2（p.4）、\(\mathcal L_r\) 与目标尾界（pp.8--9）、Theorem 3.5（p.10）和 Theorem 4.1（p.12）。正式发表版本为 J. Kuntz, P. Thomas, G.-B. Stan, M. Barahona, *SIAM Journal on Optimization* 31 (2021), 604--625, DOI [10.1137/19M1268847](https://doi.org/10.1137/19M1268847)。这里的可执行构件只采用这些已列出的命题范围。
