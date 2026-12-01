# 有理原子块的点态 Newton 势转移

此有限证书接受维数 `d >= 3`、正有理归一化阈值
\(\tau=\alpha\omega_d\)、查询点 \(x\)、开见证球半径 \(r\)，以及正原子块。每个块给出闭支撑球
\(\overline B(c_i,A_i)\)、正的物理余量 \(h_i\)，和它的有理原子。所有输入坐标、质量与半径均为整数或 `p/q` 字符串；不接受浮点数。

对块定义开排除球 \(B(c_i,A_i+h_i)\)。证书要求
\[
 |x-c_i|^2\ge (A_i+h_i)^2.
\]
等号是允许的：被排除的是**开**球。逐原子检验闭支撑条件
\(|y-c_i|^2\le A_i^2\)，并以 \(|x-y|^2<r^2\) 判定开见证球捕获。

## 势的归一化与严格链条

定义辅助原子测度
\[
 Q=\sum_{i}\sum_{y\in P_i}\frac{w_y}{h_i^2}\,\delta_y,
 \qquad U_Q(x)=\sum_y \frac{w_y}{h_i^2}|x-y|^{2-d}.
\]
若某个 \(y\in P_i\) 被开见证球捕获，则三角不等式给出
\[
 A_i+h_i\le |x-c_i|\le |x-y|+|y-c_i|<r+A_i,
\]
故 \(h_i<r\)，包括查询恰在排除球边界的情形。因此该原子项严格大于
\(w_y/r^d\)。若捕获质量严格满足
\[
 \sum_{y\in B(x,r)}w_y>\tau r^d,
\]
则脚本的有理半径代理
\[
 L_r=\sum_{y\in B(x,r)}\frac{w_y/h_i^2}{r^{d-2}}
\]
满足 \(U_Q(x)>L_r>\tau\)。这是单个查询点的结论，不是全局极大函数或弱型结论。

所有几何比较先平方，故不对奇数维的距离作浮点开方。为了额外输出由实际坐标得到的非严格势下界，偶数维直接使用距离平方的整数次幂；奇数维使用 96-bit 的向外 dyadic 有理平方根上界。严格阈值结论始终依赖 \(L_r\)，而非这个近似下界。

若查询点与某原子重合，Newton 核奇异；有效的闭支撑与正余量排除条件本已不可能同时成立。脚本因而把这种数据作为无效输入，而非静默以无穷值通过。

```sh
python3 -B scripts/certify_ball_pointwise_newton_potential.py \
  --input examples/pointwise-newton-potential-positive.json
python3 -B scripts/certify_ball_pointwise_newton_potential.py --self-test
```

`pointwise-newton-potential-boundary.json` 在一个排除球边界上，仍应通过；`pointwise-newton-potential-insufficient.json` 的严格见证质量不足，退出码为 1。
