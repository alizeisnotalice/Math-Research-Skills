# 端点费用的有限移位探测

## 输入与有限结论

给定严格递增的整数移位 `H`、非负整数 `D`、以及 `H` 中两个不同的端点 `a<b`。有限前提为：`{a,b}` 是 `H` 中唯一一对距离严格大于 `D` 的移位。对任一命中集合 `S⊆H`，定义

`N=|S|`，`B=1_{a∈S and b∈S}`。

若 `N-1-B>0`，则存在不同的 `u,v∈S` 满足 `v-u≤D`。证明是有限计数：若 `a∈S` 则删去 `b`，否则不删。删后至少留下两个点，且不能同时留下唯一坏对的两个端点。

`scripts/check_endpoint_cost_detector.py` 以 JSON 读入 `shifts`、`distance_bound`、`exceptional_pair` 和 `hits`。它逐对枚举并核对唯一坏对，复算 `N`、`B` 与裕量，然后在裕量正时返回由上述删点规则得到的见证。`hits` 只是一份有限集合，不被该程序解释为素数证书。

## 180 的来源范围

*Infinitely Many Small Prime Gaps of 180 or Less*，Sahibzada Allahyar and Theodoros Yianni，Zenodo v1，2026-11-22，SHA-256 `742dca88192aaf7d59506e8e2eb4e314074a14f7febcdeac420e35ae49837f7b`，physical pp. 4--5，给出

`H={0,6,14,20,24,26,30,36,42,44,50,54,62,66,72,80,84,86,92,96,104,110,114,120,126,132,134,140,146,150,152,156,162,164,170,174,176,180,182}`。

原文的 Lemma 2.1 正是上述 `D=180`、端点 `{0,182}` 的实例。它把局部命中不等式转为一对相距至多 180 的素数。Proposition 2.2 还需要非负权重和其三个渐近矩条件，不能由本有限检查代替。

该稿 Theorem 1.1 声称的 `H₁≤180` 明确假设 A1--A4 与 14 字段 Numerical。其 A4 是同批 *A Finite-Exceptional Fourier Bound for Four-Cycles of Rank-Three Kloosterman Correlations*，Sahibzada Allahyar，Zenodo v1，2026-11-22，SHA-256 `293d28a3c6be4c42ace6060d0d43ca1b43d7f3be24525b00a99787ddcae03fa1`，physical pp. 2--3 所陈述的局部 Fourier bound。后者对 distinct-index 情形声称有限异常频率，对 repeated-index 情形允许有界次数曲线和原点项。其 Proposition 5.7、Lemmas 6.2 和 6.4 是作者指定的关键新步骤，当前没有采用为本技能的已核验外部输入。

2026-11-30 从作者 GitHub 固定提交 `98dd9c9b95b22913916f6be0934da25e0c1773df` 重新下载的两个 PDF 与本机文件逐字节一致。Prime-gaps PDF 首次加入于 `5b83e53c67b77dce88020a44321d846c256f0a64`，Kloosterman PDF 加入于该固定提交。作者源码分别为 [prime gaps PDF](https://raw.githubusercontent.com/sahibzada-allahyar/math/98dd9c9b95b22913916f6be0934da25e0c1773df/preprint/prime-gaps-180/prime_gaps_at_most_180.pdf) 和 [Kloosterman PDF](https://raw.githubusercontent.com/sahibzada-allahyar/math/98dd9c9b95b22913916f6be0934da25e0c1773df/preprint/kloosterman-fourier/finite_exceptional_fourier_bound.pdf)。

本卡只采用有限移位探测。它不核验 A1--A4、Numerical 的区间包络和书面误差分析、Lean 复现记录，或任何无穷素数间隙结论。
