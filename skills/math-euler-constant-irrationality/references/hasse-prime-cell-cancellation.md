# 有界整数 Hasse 块的素数单元消去

`scripts/check_hasse_prime_cell_certificate.py` 把欧拉常数项目第 52 轮的有限算术部分拆成两个不能混用的接口。它报告的是一个固定有限向量的整数证书，不是欧拉常数无理性的证明，也不从单个输入推出任何极限结论。

## 完整 Hasse 接口

JSON 传入 "mode" 为 "full_hasse"，"start" 为整数 \(N\)，"order" 为整数 \(s\)，"height_bound" 为正整数字符串，"coefficients" 为按下标严格递增的 [下标, 整数字符串] 列表。只写非零系数，可随输入附带 "source" SHA-256 字典。

`full_hasse` 输入一个 \(N>10(s+1)\)、阶 \(s\geq1\) 的稀疏整数向量 \(u_n\)，其支集在 \([N,2N)\)，以及一个系数高度上界 \(H\)。程序实际复算并拒绝不满足下列条件的输入：

\[
\sum_nu_n=0,
\qquad
\sum_n P_j(n)u_nv_p(n+j)=0,
\qquad
\sum_nP_j(n)u_nH_{n+j-1}\in\mathbb Z
\]

其中最后两式对每个 \(0\leq j\leq s\) 及其出现的每个素数行成立。这里不把额外的普通矩当作契约的一部分。输出仍列出 \(0,\ldots,s\) 阶普通矩作为诊断值。

令内侧素数满足 \(N+s<p<2N\)，并令

\[
T_i\(p\)=\sum_{n>p} n^i u_n\quad(0\leq i\leq s).
\]

程序逐个列出每个 \(T_i\(p\)\)、其整数商和模 \(p\) 余数，因而实际核验所有这些余数为零。节点为 \(N-1\)、全部内侧素数和 \(2N-1\)（重合节点仅计一次）。它还逐个列出闭右端单元 \((a,b]\) 的真实系数和、

\[
\Delta=\max(b-a),\qquad S_2=\sum(b-a)^2,qquad 2H\Delta<N.
\]

只有严格门槛通过时，脚本才允许输出 Lipschitz 预算

\[
  H S_2/N^2
\]

并以运行时断言核对每个单元和确为零。门槛失败的有限回放仍有价值，因为它给出全部尾和和余数，但 `lipschitz_budget_per_unit_lipschitz` 为 `null`，且绝不声称单元消去。

## 相邻调和回放

`adjacent_packet_s1` 不是任意输入接口。它只重放第 52 轮的显式非零 packet 家族：每个允许的 \(t\) 加入

\[
2(e_{2t}-e_{2t-1})-3(e_{3t}-e_{3t-1}).
\]

因此总和与 \(\sum_nu_nH_n\) 都严格为零。该更弱的相邻 \(s=1\) 约定使用
\(\sum_{n\geq p}u_n\)，半开单元为 \([a,b)\)，节点是 \(N\)、内侧素数和 \(2N\)。它不检查完整 Hasse 的逐移位素数行，也不应被升级为完整系统的见证。

从技能目录运行：

~~~sh
python3 -B scripts/check_hasse_prime_cell_certificate.py \
  examples/hasse-prime-cell-r52-adjacent-positive.json
python3 -B scripts/check_hasse_prime_cell_certificate.py \
  examples/hasse-prime-cell-r52-full-outside-gate.json
~~~

前一回放有 \(N=1024\)、170 个 packet、680 个非零坐标和实际高度 \(3\)。它得到 \(\Delta=34\)、\(S_2=11434\)、严格比较 \(204<1024\)，以及精确预算 \(17151/524288\)。旧回放的 \(S_2=11432\) 沿用完整系统的端点，本接口按相邻论证使用半开单元。后一输入是第 49 轮的完整 \(N=96\) 整数块：它实际核验 36 个两阶尾余数均为零，但高度为 (8814773519278300548)，所以 \(246813658539792415344<96\) 为假，所有 `prime_cell_sums` 只是报告值，不是消去结论。

完整整数方程在固定 \(s,H\) 的渐近族上所给出的零弱极限，不能由这两个有限样例单独证明。特别地，主尺度以下是否存在非零整数形式仍是开放问题。

采用欧拉常数项目第 52 轮的本机材料。以下摘要固定了所读版本。

| 文件 | SHA-256 |
| --- | --- |
| `rounds/052.md` | `0bde553d9f83bc939919b14d1ffea4a6fc8a50729fb4974dcbb9de2d183c4414` |
| `proofs/hasse-prime-cell-tails.md` | `de6f66c44562abc47001c914b54d85da0d142daa697b96bc956f37c123d42e03` |
| `computation/formal/hasse_prime_cell_tails.py` | `6c192192e9278291c96c0c898509778a0cd9093a37cbfbdb6458beb5f822cfe0` |
| `computation/formal/hasse_prime_cell_tails.json` | `0453ebfdf0c06f894c150e570284bc0b474e749283f399e5e5644793f7f8a6bf` |
