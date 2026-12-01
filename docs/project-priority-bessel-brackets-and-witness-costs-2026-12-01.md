# 双侧 Bessel 区间、见证费用与离散 Neumann 核验

## 欧拉常数

- [固定中心的有理分离](../skills/math-euler-constant-irrationality/references/bessel-fixed-centre-separation.md)记录 R92 的八维 E 函数系统、定理取值条件和分母增长。分离界依赖固定中心处线性形式非零，本文采用的非零前提仍待完成多尺度微分 Galois 论证。界中的常数可以依赖中心。
- [最小项有理双侧区间](../skills/math-euler-constant-irrationality/references/bessel-minimal-term-brackets.md)记录 R93 的两侧构造。有限检查器计算精确有理端点，并用独立欧拉–麦克劳林区间核对顺序及对 \(\gamma\) 的严格夹逼。随后用 Farey 证书核对区间最小分母。在 \(m=16, K=128\) 的复跑中，区间宽度小于 \(2^{-190}\)，向外取整后的区间最小分母为 `75465755513411273280863840027`。无理性路线仍需在变化的中心上证明该最小分母无界。

## 中心欧式球

- [质量窗和同心截面](../skills/math-euclidean-ball-maximal/references/affine-mass-window-slices.md)记录 R300–R302。从指定捕获质量和支撑平面求同心截面，用最大值与最小值合计并集和交集。任意正权重的全窗解析界按来源支付熵费用。
- [变差与局部见证费用](../skills/math-euclidean-ball-maximal/references/local-laplacian-maximal-budget.md)记录 R303–R304。在全维非负密度、固定阈值和分布拉普拉斯为有限带符号测度的条件下，费用使用正部测度与局部见证半径。定义半径时，积分在 \(2t\) 球内，阈值乘的是 \(t\) 球体积。一般正测度的全维一致界仍待证明。

## 文献与离散边界

- [有限加权 Neumann 边界黏合](../skills/probability-planar-isoperimetry/references/discrete-neumann-boundary-gluing.md)参考 Petrache–Gómez 的 v1 第 12–13 页，在技能规定的向外差分约定下独立推导。检查各内部连通分量的边通量与有理势。每个共享外点取候选边值最小值，以同时满足所有入边上界并取得至少一个接触。原稿第 13 页印成最大值，在本例会给出 3/2 > 1。定理 4.4 的锐等周等号条件另有图嵌入和对偶多胞形假设，其印刷符号还需更正。
- V22 的 856 页原件及其第 33 页印出的展开数据哈希与固定发布匹配。精确重放 175 变量、147 条二次残差的平方和，展开式的 3,196 项逐项一致。全局整数刻画仍需完成前向有理点供应和算术桥接。 [V22 依赖记录](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)
