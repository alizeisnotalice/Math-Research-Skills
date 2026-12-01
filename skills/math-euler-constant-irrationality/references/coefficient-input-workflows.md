# 从已知系数选择欧拉常数工具

先确认权重所在的坐标、原始对数约束和归一化。以下分流的输出是给定输入或指定族上的局部证书。

## Hasse–Jacobi 与 Laurent 系数

| 已有输入或目标 | 路线 |
| --- | --- |
| 给定 Hasse–Jacobi 残差和连续短平移 | 用[短平移非零证书](hasse-jacobi-finite-shift-block.md)重算全部素数的对数系数、相邻调和条件和变号根。保留约分后的整化倍数与非零证据。搜索只给原始普通系数时，读[两种变换根数测试](hasse-jacobi-original-coefficient-tests.md)。 |
| 已知正 Laurent 块的调和输出或正测度有理矩 | 用[正 Laurent 矩区间](hasse-laurent-next-moment.md)构造下一矩的最优区间。给定明确的仿射关系后换算到 γ，再核对最低有理分母。 |
| 给定普通系数的稀疏 Laurent 输入，需验证非零整数形式 | 用[双倍区间上的整数块](hasse-dyadic-integer-blocks.md)检查各移位的素数与调和约束，将首个未受约束的逆阶乘系数和有理尾界比较。 |
| 给定已核对算术行的有符号 Laurent 块，需要余项区间 | 用[Gregory 有理余项](hasse-dyadic-gregory-remainder.md)构造正交权重和可缩小的有理误差区间，分别核对原始余项与既约整数误差。 |
| 已知原始整系数块，怀疑端点在素数带中强制整除 | 用[端点素数带](hasse-dyadic-prime-band.md)先重算所有素因子行和整数调和项，再报告整除及非零剩余类。 |
| 给定有界整数 dyadic 块，需要排除非零主阶轮廓 | 用[素数单元消去](hasse-prime-cell-cancellation.md)逐移位重算所有素数对数行、调和项整性及内部素数尾和。核对 \(2H\Delta<N\) 后输出各单元零和及 Lipschitz 测试函数界。显式相邻调和四项块可用独立的 \(s=1\) 回放。 |
| 给定 \(s=1,k=0\) 的 dyadic 整数族和高度上界 | 用[Farey 零输出](hasse-prime-cell-zero-output.md)比较全族的端点界、余项上界与 Farey 分离。严格通过则同一尺度所有合格输入都输出 \(A=B=0\)。 |

## 调和权重与实际分母

| 已有输入或目标 | 路线 |
| --- | --- |
| 给定普通指标上的二次权整数形式 | 用[二次权调和符号](quadratic-harmonic-forms.md)核对零矩、逐素数对数消去与调和整性。首个逆矩大于双边误差时确定既约形式符号。 |
| 已知普通整数支撑的目标 \((B,A)\)，或需定向清除给定分母 | 用[调和输出格](harmonic-output-image.md)核对网格、构造整数系数及计算定向修正。检查末端素数导致的二进网格例外。 |
| 调和系数只能支撑于远离起点的窗口，或必须保持逆矩及二进整除性 | 普通窗口用[四项修正](harmonic-bulk-output.md)构造输出。带逆矩约束的奇分母用[显式修正格](harmonic-inverse-grid.md)核对网格、首次损失的奇素数幂和整数系数。 |
| 标准几何滤子同时消去实逆幂和二进正幂 | 用[几何调和滤子](harmonic-two-place-filters.md)核对根、实际既约分母和带符号的实余项。只调 \(h,s,k\) 时，任何 \(T\to\infty\) 的参数序列都无法产生小整数形式。 |
| 已给 \(A,E,S\)，需要在所有奇数乘数中选最小误差 | 用[奇数乘数与稳定候选](harmonic-odd-minimum.md)做精确离散优化。相邻尺度的候选用交叉行列式比较，渐近结论另证。 |
