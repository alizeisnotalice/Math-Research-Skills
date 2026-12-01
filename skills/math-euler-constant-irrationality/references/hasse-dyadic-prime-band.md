# 端点的素数带复核

用 `scripts/check_hasse_dyadic_prime_band.py` 检查一个给定的稀疏整数块。输入整数 `start`（即 \(N\)）、`order`（即 \(s\)）、升序 `coefficients`。系数列表元素是 `[n,"u_n"]`，满足 \(N\le n<2N\)，零项省略。用原文定理时须有 \(N>10(s+1)\)。

程序用原普通基底检查前 \(s\) 个多项式矩、每个移位中的逐素数对数行和所有整数 \(A_j\)，再检查区间
\[
 [N-\lfloor(s+1)/2\rfloor,\ N+2s]
\]
中的素数整除 \(B=B_0\)。输出 \(A=A_0\) 在该带中不为零的剩余类。同一原始输入的零输出也可用此核验。额外的相邻调和等式 \(A_j=(-4)^jA\) 作为独立结果报告，素数带结论本身使用各 \(A_j\) 整性。

选填 `gamma_precision_bits` 后，用现有 Brent–McMillan 严格包围计算原始和既约误差区间。计算精度可提高，短区间是否排除零看输出的上下端点。如果提供 `coefficient_sha256`，脚本核对稀疏向量的逐行 `n u` 字节摘要。`expected` 是附带复现输入的可选验收记录，普通新输入省略。保留原始 \(A\) 与 \(B\)，素数整除结论属于原整系数对。

从技能目录运行：

~~~sh
python3 -B scripts/check_hasse_dyadic_prime_band.py examples/hasse-dyadic-prime-band-r49-n384.json
~~~

该样例复算得 \((B,A)=(364233,210241)\)，唯一带内素数 \(383\mid B\)，而 \(A\bmod383=357\)。严格误差满足 \(0.006725919981<|B\gamma-A|<0.006725919982\)。`r49-n96` 样例同时演示固定原始向量摘要。两例都只给有限证据。要利用模证人推出无理性，需要整数余项在同一序列趋零，而且在无穷多个不同的带内素数处保持 \(p\nmid A\)。

采用欧拉常数项目第 49 轮。所读本机版本由文件内容固定。

| 文件 | SHA-256 |
| --- | --- |
| `rounds/049.md` | `7892674552619645cced9f650b85280b9134f5647cfaffd978e466e138dc36d6` |
| `proofs/hasse-dyadic-prime-band.md` | `9fc1248545f2b9b88a41c380d5c091d372166771ebb097e485824aef598a0d27` |
| `computation/formal/hasse_dyadic_prime_band.py` | `be83484519b978e8b801b7241466bf979c9942a4c0182ac6b358104287468a0d` |
| `computation/formal/hasse_dyadic_prime_band.json` | `76498e2de560a26297c1b601347e8403419f6055b932b33435891842ae9f598f` |
