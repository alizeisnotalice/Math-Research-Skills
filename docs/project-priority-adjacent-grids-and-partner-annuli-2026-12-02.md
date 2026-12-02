# 相邻和格、伙伴环带与采用构件复算

## 欧拉常数

[相邻和格与舍入](../skills/math-gamma-multiple-laguerre-approximants/references/wolfs-adjacent-lattice-embedding-r132.md)接收两个连续指标的本原和格 HNF，在两个方向核对同一整数倍的包含关系。精确计算两个 Wolfs–Van Assche 有理参考值、各自的最近整数和相邻缺陷。有限误差界包含两个参考值的差。半整数并列或乘数不足时拒绝。

原研究程序在 \(8\le n\le128\) 重放 121 个指标，其中 120 个相邻缺陷有 48 个非零、72 个为零。技能试例在 \(15\to16\) 得 \(J=-2\)，在 \(63\to64\) 得 \(J=0\)。欧拉常数无理性仍取决于能否在无限多个指标上证明 \(J_n\ne0\)。

## 中心欧式球

[单原子的伙伴环带](../skills/math-euclidean-ball-maximal/references/atom-partner-annulus-r340.md)将指定原子的临界球质量占比与伙伴环带质量上界转为条件性的观察集外体积界。程序以有理数核对质量分支与透镜分支，两者任一成立即可。四维样例分别认证 \(\lambda|F_\theta|^*\le16\) 和 \(\lambda|F_\theta|^*\le32\)。过小的上界、错误的根下界和缺失的伙伴质量条件被拒绝。

原研究程序重放 21 组连续参数、84 组分离复制和 4 组离散化余量。在应用到多个原子之前，需要控制不同伙伴环带重复使用的质量。

## 已用文献

逐项复算 13 个已采用的构件，并用文献定位与当前技能指纹登记复查范围。欧拉常数组的 5 项包括 Hančl–Kristensen 的有限余数、Elsner 的严格误差、Hessami Pilehrood 两位作者的有限递推、Blagouchine 的有限包络及 Powers 的组合常数区间。概率组的 5 项核对两样本 U 统计量、可逆链谱隙、二项尾部指数矩、两种 SDE 离散化和两行偏序计数。其余 3 项核对 Hermitian 二进分块、有限群 Fourier SOS 和矩阵矩条件的平坦延拓。 [欧拉常数来源账本](../skills/math-euler-constant-irrationality/references/source-scope-gamma.md) · [来源索引](../skills/math-research/SKILL.md)

三个受本轮入口更新影响的既有构件也已重放并重新绑定，分别为单尺度热核比较、混合 Laguerre 有理整化和 Brent–McMillan B1 包围。

全库统计基于此前 5,846 个归档身份的冻结清单。V22 的私有依赖仍待闭合。
