# 有限 Hasse--Jacobi 平移块

当坐标多项式已有
\[
C(y)=y^a(1-y)^bW(y),\qquad y^kC(y),\quad 0\leq k<t,
\]
并且研究目标是认证一组有限 Hasse 形式的非零性时，运行
`scripts/check_hasse_jacobi_shift_block.py INPUT.json`。输入的 `residual`
是 \(W\) 的升幂整数系数。

程序以有理数反演普通多项式到 Jacobi 坐标的三角矩阵。它逐个重算
\(M=2,d=0\) Hasse 恒等式里的所有素数对数行、
\(B_k=C_k(-1)\) 与 \(A_k=\sum_jv_{k,j}H_{j+1}\)。它还从
清除 \((1+u)^{\deg W}\) 分母后，用分式换元 \(y=(r+\ell u)/(1+u)\) 和 Descartes 变号数给出两个开区间的上界。双区间矩条件给出同样的下界，因此两个数相等时获得精确的
变号根数。脚本没有重放第 43 轮独立的原始 \(U,T\) 根数检验。

若两个 Descartes 上界都恰为 \(t-1\)，并且相邻移位的 \(A_k,B_k\)
严格交替，两个区间的矩条件给出 \(B_0\gamma-A_0\ne0\)。在正区间取这 \(t-1\) 个变号根的首一乘积 \(P\)，则 \(PC\) 在区间内同号且非零。由平移矩条件，\(\int PC\,d\nu=P(-1)(B_0\gamma-A_0)\)，而 \(P(-1)\ne0\)。因此得到本输入的有限非零证书。

为便于比较有限输入，脚本同时输出
\[
 |B\gamma-A|<\frac12\left(\frac a{a+b}\right)^a
 \left(\frac b{a+b}\right)^b\sum_i|w_i|.
\]
指数为零的因子取一，包括 \(a=b=0\) 的情形。正 Hasse 测度总质量为
\(\gamma-1+\log2<1/2\)，由 \(H_n-\log n\) 在 \(n=2\) 的严格上界可得。此估计按有限输入计算。

本组件采用欧拉常数项目第 40 轮的双区间矩条件。第 43 轮的独立路线见[原始系数根数测试](hasse-jacobi-original-coefficient-tests.md)。两轮证明文件的 SHA-256 如下。
`hasse-shifted-moment-signs.md` SHA-256
`df1217e1072246aaf3de63f074645a78ea4436eba41503d8a4311623319b6458`，
`hasse-jacobi-input-signs.md` SHA-256
`ba95185f4e917dbfd7f907db748fb1764e22986c2c098151e26d20a676cda953`。

无穷子列需要同一实际整化尺度下的整系数、严格非零且绝对值趋零。若先证明整化后的每个平移绝对值小于 \(1/2\)，相邻余项之和是绝对值小于一的整数，所以相邻调和等式自动成立。趋零还需随指标的大小估计。项目次数依赖的整化尺度 \(M_n=3^e\) 与恒等式固定的展开参数 \(M=2,d=0\) 分开记录。当前无穷构造仍需控制小素数行、实际清分母成本和根数饱和。

从技能目录重跑三平移见证。

~~~sh
python3 -B scripts/check_hasse_jacobi_shift_block.py examples/hasse-jacobi-shift-block-three-shift.json
~~~

样例的残差次数为 51，声明的次数上界为 55。两侧各有两个变号根，最小公共整数化倍数为 977674754315701341900。改动一个残差系数会破坏全素数消去，附带的篡改样例以退出码 2 拒绝。
