# Laguerre 过零、近邻图与 V22 扭曲

## 欧拉常数

- [相邻未缩放余项](../skills/math-gamma-multiple-laguerre-approximants/references/wolfs-crossing-locations-r103.md)使用发表版有限和直接算 \(F_{n;1}(1)-\gamma F_{n;2}(1)\)。第 25 与 26 项异号，分段线性插值零点距最近整数在 \(0.003112381\) 与 \(0.003112382\) 之间。两项分别乘以阶乘会改变插值位置。
- [固定素数幂平移](../skills/math-gamma-multiple-laguerre-approximants/references/wolfs-local-translate-r104.md)逐项核验实际约分、局部线性项及尾项。在 \(p=2,r=3,h=7\) 时，实际 \(v_2(q_n)=3\)，早于最终型 \(h+1=8\) 的起效高度。无理性与无限序列过零间距仍待证明。
- Bessel 与 Laguerre 共用[精确 Euler–Maclaurin 包围](../skills/math-l03-rational-and-interval-certificates/scripts/gamma_euler_maclaurin_enclosure.py)。包围以有理端点交付，原有 Bessel 检验已复跑。

## 中心欧式球

- [加权近邻图](../skills/math-euclidean-ball-maximal/references/weighted-near-neighbour-graph.md)按同一阈值核对非等权临界半径、严格边条件及连通分量。[森林切边](../skills/math-euclidean-ball-maximal/references/forest-witness-cut.md)逐个枚举余类分块并核对质量。121 点路径在周期 \(2,5,13\) 时，每条边的保留率分别为 \(1/2,4/5,12/13\)。
- [跨团预算](../skills/math-euclidean-ball-maximal/references/cross-component-ball-budget.md)复算 R313 小原子和 R314 真实球交的条件费用。\(n=128,\chi=2\) 算例严格得到小原子费用低于 \(2^{-21}\)，跨团例外体积的归一化上界低于 \(1/256\)。应用需要真实的分组、分离和染色证明，普通正测度的维数一致界仍待证明。

## 文献与 V22

- 八份额外项目稿件和译本复算 SHA-256 后均与现有文献账本匹配。合并清单仍为 5,835 个数学文献字节身份。
- [V22 点供应接口](../skills/math-l21-local-to-global-lattice-certificates/references/v22-genus-twist-bridge.md)定位实际调用的模 8 括号与逆否方向，并精确验证两组给定曲线点的负判别式扭曲。\(D=21\) 的 \((28,98)\) 映为 \((-4/3,(2/9)\sqrt{-21})\)，再映回原点。全局点供应、完整整数刻画和显式 175 变量形式化仍待复核。
