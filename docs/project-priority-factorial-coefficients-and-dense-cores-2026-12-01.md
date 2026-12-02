# 阶乘系数、稠密核心与六次曲线分歧

## 欧拉常数

- [阶乘系数](../skills/math-gamma-multiple-laguerre-approximants/references/wolfs-factorial-coefficient-r105.md)按 Legendre 下界认证整个模尾，独立约分有理截断。\(p=3\) 的 10 位模复跑给出 \(3^3\Xi_3\bmod3^{10}=18783\) 与 \(v_3(\Xi_3)=-1\)，\(p=7\) 的 \(v_7(\Xi_7)=-2\)。
- [四项修正](../skills/math-gamma-multiple-laguerre-approximants/references/wolfs-reciprocal-correction-r108.md)直接复算四个既约 \(R_n\)，输出修正项及校正逼近的精确有理数。\(p=11,h=2\) 时，\(TJ\equiv243\pmod{11^3}\)，校正后分母的 11 进指数为零。全分母和实余项的联立控制仍待证明。

## 中心欧式球

- [同尺度核心](../skills/math-euclidean-ball-maximal/references/near-neighbour-core-r317.md)区分原图中递归留下的核心质量与同尺度子图的退化度。三角形算例筛成路径后，退化度为 1，原图 2-core 保留全部质量。
- [质量加权团窗预算](../skills/math-euclidean-ball-maximal/references/clique-weighted-degree-budget.md)复用定向透镜包围。在 \(n=40,t=1/2,D\le5/2\) 的条件下，样例给出团窗归一化体积上界低于 \(1.0001\)。
- 由第 316 轮的远项推导第 317 轮的指数衰减时，须保证 \(5b^2<8\)。取 \(b=7/5\) 可满足 \(b<8/5\)，对应远项指数的平方底数是 \(49/40\)。选取更接近 1 的 \(b\) 可同时满足 \(b^3<s\) 与所需衰减条件。

## 文献与 V22

- 对外置恢复目录的 109 个 PDF 路径和已识别研究目录的 14 个 PDF 路径重算哈希，均与现有清单匹配。
- [Bhargava–Burungale 六次曲线](../skills/math-l21-local-to-global-lattice-certificates/references/bhargava-burungale-ramification-crosswalk.md)的局部核对得到三个指定纤维的分歧指数 \(4,2,6\)，并定位额外分支值 \(243/2048\)。这一独立高度构造与 V22 的模块高度论证各有依赖。V22 的私有 H4 来源 8 和 9 仍缺原件，导子与正规实现链也待核。
