# 素数单元的全体零输出证书

`scripts/check_hasse_prime_cell_zero_output.py` 处理第 53 轮中一个固定 dyadic 尺度的**全体**有界整数输入。它不会寻找 Hasse 块，也不会以有限计算推出欧拉常数无理性。调用前，输入族必须已经满足以下 (s=1,k=0) 前提。

\[
\sum_n u_n=0,
\qquad \sum_n n u_n\log n=0,
\qquad A=\sum_n n u_nH_{n-1}\in\mathbb Z,
\]

并且第 52 轮的所有逐素数行和单元消去前提成立。令 (H) 为系数高度，(C_2=\sum\lfloor g^2/4\rfloor)，其中 (g) 是由 (N-1)、(N+1<p<2N) 的素数和 (2N-1) 构成的相邻间隔。脚本从 `start=N` 自行筛出素数并计算 (\Delta,S_2,C_2)，不接受外部给出的 gap、成本或误差断言。

当严格门槛 (2H\Delta<N) 通过时，项目证明给出

\[
 |B|\le \frac{HC_2(1+\log2)}{\log N},
 \qquad
 |B\gamma-A|\le \frac{13}{480}HC_2\bigl[J_1(N)-J_1(N+1)\bigr],
\]

其中 (J_1(t)=5/[(t+1)(2t-3)])。脚本使用 Brent--McMillan B3 的精确有理区间，在每次运行中检查它落入固定的 60 位有理 (\gamma) 包围，再用 Farey 父分数构造所有 (1\le |B|\le Q) 的统一下界。若误差严格小于该下界及 1，就输出 `all_admissible_outputs_zero`。这里的结论是该输入类在该尺度只有 (A=B=0)，而不是某个非零形式的证书。

```sh
python3 -B scripts/check_hasse_prime_cell_zero_output.py \
  --input examples/hasse-prime-cell-zero-output-r53-n1024.json
python3 -B scripts/check_hasse_prime_cell_zero_output.py --self-test
```

第一个回放实际得到 (N=1024,H=15,\Delta=34,S_2=11432,C_2=2858,Q=10471)。其误差上界为
\(76109969/14087449087200\)，小于脚本输出的 Farey 分离下界。第二个例子重算 (N=4194304,H=2443)，用于覆盖大尺度筛法。第三个样例把 (N=1024) 的高度升到 16，因严格单元门槛失败而拒绝。

固定 (s,H) 的无穷尺度族可结合平方素数间隙和得到主阶弱极限为零。这个渐近结论仍需要同一个无穷族满足完整 Hasse 条件，且不能排除高度增长或主阶以下的非零形式。第 53 轮中关于无穷多个非零形式的无理性推论保持条件性。

| 本机来源 | SHA-256 |
| --- | --- |
| `rounds/053.md` | `f62f3ac75b8ce35558b20ff72ead4360dae577cdf10e6b4afaeb10dbee008676` |
| `proofs/hasse-prime-cell-rates.md` | `1c3773052c6f507be2d26a0f607465b88cb727f20e3a6439d7a043475614234a` |
| `computation/formal/hasse_prime_cell_rates.py` | `3807da1c625923748f8c94b4fdb34d9cb4ab4a6d6b5e2fc2d7a451255fe8428f` |
| `computation/formal/hasse_prime_cell_rates.json` | `2283c67c952c5c2745882e22c37044f3c3849212c1ca2ca040c4418265cc3844` |

关于间隙平方和的渐近引用固定为 Stadlmann, [Theorem 1](https://arxiv.org/abs/2212.10867v2)。本工具的有限零输出结论只依赖它现场重算的实际素数间隔和有理包围。
