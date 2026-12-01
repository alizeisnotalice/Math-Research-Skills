# Guillera–Sondow 正核与欧式球旋转轨道

## 欧拉常数

把主入口整理为有限区间、整核与递推、函数取值准入三条路径。保留 Gregory 的原有入口与原来的精确计算脚本。 [主入口](../skills/math-euler-constant-irrationality/SKILL.md)

在 Guillera–Sondow 的公开积分上乘给定的非负多项式，独立推导对角矩的有限展开。工具用有理算术展开 Bernstein 系数，严格包围正积分和有限 Hasse 尾项，并分别记录原始线性式的对数项及代入 Hasse 截断后出现的对数项。合成例子 \(P(t)=6t-3t^3\) 的原始对数恰好消去，生成约分后的整系数形式和严格区间 \(9/4<6\gamma-1<9/2\)。用 SymPy 1.14.0、独立 Brent–McMillan 区间及有理对数界复核 28 组精确展开与尾项。在无穷指标上同时压低约分分母与严格正余项仍需新的论证。 [公开积分出处](https://doi.org/10.1007/s11139-007-9102-0) · [正核证书](../skills/math-euler-constant-irrationality/references/guillera-sondow-positive-kernel.md)

## 欧式球

将有限旋转轨道混合的中心开球质量化为带权球冠概率。对两点轨道和固定距离严格检查边界，球面坐标在奇数横向维数下用精确多项式积分，在偶数横向维数下用有理区间。按平方半径搜索时，用质量单调性给每个子区间上界，并从实际球径取下界。子区间覆盖整个可能影响极大值的半径段。查询位于轨道支撑上时，可直接判定该点的归一化平均值上确界无穷。 [开球质量](../skills/math-euclidean-ball-maximal/references/axial-orbit-ball-mass.md) · [球冠区间](../skills/math-euclidean-ball-maximal/references/spherical-cap-mass-interval.md) · [全半径包围](../skills/math-euclidean-ball-maximal/references/axial-orbit-maximal-value.md)

独立解析核对 10 个全半径案例。三维球面算例在 \(R^2=3\) 达到 \((\omega_3 M_B^c\mu(x))^2=1/432\)。另用 mpmath 1.3.0 的 80 位 Beta 尾积分数值交叉核对 121 个球冠区间。一般弱型水平集的体积界仍需对查询点作统一分析。

## 文献复核与验收

逐篇登记 291 条复核。其中 97 条确认已有技能的实际方法，155 条为已有技能的背景或比较。另有 19 条邻近用途复核、7 条引用复核、12 条限域背景复核和 1 条实际限域依赖复核。Guillera–Sondow 的积分作为新工具输入登记为采用构件，共 1 个归档文献身份。 [文献索引说明](maintenance.md)

重新计算指定档案的 5,415 条 PDF 路径与 5,393 个文件身份的 SHA-256。当前逐篇待复核队列含 3,532 个文献身份。19 项命令行验收与 31 项仓库测试通过。
