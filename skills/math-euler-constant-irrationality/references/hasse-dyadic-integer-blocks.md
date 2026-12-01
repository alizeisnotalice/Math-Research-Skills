# 有界参数的稀疏 Laurent 块

给定固定阶数 \(s\)、初始消去数 \(k\)，以及支撑在 \([N,2N)\) 的整参数 \(u_n\)，令普通系数为 \((n)_s u_n\)。运行 `scripts/check_hasse_dyadic_laurent_block.py INPUT.json`。程序精确验证 \(\sum_nu_nn^i=0\)（\(0\leq i<s\)），从而认证 \(y^s\mid C_U\)。它也逐项核对所有 \(0\leq j\leq s\) 的素数对数行、\(A_j=(-4)^jA_0\)、\(B_j=(-4)^jB_0\) 。输出注明输入给出的 \(A_0\) 是否已为整数。有限有理输出另有精确公共整化倍数。

对
\[
c_i=\sum_nu_n\frac{(s+3/2)_i}{(n+s)_{i+1}},\qquad d=s+k,
\]
检查器验证 \(c_0=\cdots=c_{k-1}=0\)。用给定截断 \(L\) 的有理尾界
\[
T_L=\binom{s+L+1-d}{s}\sum_n|u_n|d_{n,L+1}
 \prod_{i=1}^{s+1}\frac{2(n+s+L+2-i)}{2n-1-2i}
\]
比较
\[
|c_d|+\sum_{j=1}^{L-d}\binom{s+j}{s}\min(0,\operatorname{sign}(c_d)c_{d+j})
\]
和 \(T_L\)。前者严格较大时，\(B\gamma-A\) 的符号由 \(c_d\) 决定。未通过时返回 `inconclusive_tail_test`，保留已经核对的算术行。

\(M=2,d=0\) 是 Hasse 恒等式的固定展开参数。第 46 轮的渐近定理给出每个充分大尺度的一大维整数输入族，同时约束 \(|u_n|\le H\)、\(A_0\in\mathbb Z\) 和初始系数消去。将其接到无理性证明需要在同一无穷子列上证明首个未强制的 \(c_{s+k}\) 压过尾界，使整数余项严格非零且趋零。有限运行可对比原始参数高度、所需整化倍数和实际通过的截断。

本技能采用欧拉常数项目第 46 轮的证明。文件 `hasse-dyadic-forms.md` 的 SHA-256 为 `6eb93a52ae25127086965a83fdebfb4f92f2b05bab98de20d238fc27e39718a5`。发布正例用已清分母的有限块。另以项目 \(N=96,s=1,k=0\) 的源样例独立复算。该例整数调和项的比值 \(A/B=299/518\)，截到第 5 项时可判定原始余项为负。附带的较短截断样例保留同一算术输入下的未定情形。

~~~sh
python3 -B scripts/check_hasse_dyadic_laurent_block.py examples/hasse-dyadic-positive.json
python3 -B scripts/check_hasse_dyadic_laurent_block.py examples/hasse-dyadic-inconclusive.json
~~~
