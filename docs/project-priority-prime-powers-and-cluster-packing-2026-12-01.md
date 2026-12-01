# 欧拉常数的分母与中心欧式球的来源预算

## 欧拉常数

- [相邻 Todd 短移位](../skills/math-euler-constant-irrationality/references/sondow-adjacent-short-shifts.md)采用项目 R81–R82。核对相邻次数的精确有理增量、相位同余及二次平移族内的误差指数。优化 \(c\) 的结论限于指定双网格与固定二次平移族。原始工具的三个受控输出均以 CPython 3.13.18 逐字节重放。另核验 24,000 个有限局部 lcm 例和 57 个采样次数下的 Todd 素数幂清除不等式。
- [分母素数幂清除](../skills/math-euler-constant-irrationality/references/sondow-prime-power-clearing.md)采用项目 R83。乘上明确给定的 \(S\)，清除所有重复素数幂和 \(p\le 9L/50\) 的全部分母因子。在充分大 \(L\) 的断言中，剩余分母为大素数的平方自由乘积，校正后的正误差小于 \(e^{-L/250}\)。渐近阈值仍待显式化。
- \(L=256\) 的安装例使用严格有理区间，分母仍含 1222 个互异素数，最小为 47。校正误差严格小于 \(2^{-10}\)。乘上完整剩余分母后，同一误差严格大于 (2^{14298})。完整整化还需要乘余下分母，或对相关余数和距整数的距离取得无穷子列控制。欧拉常数的无理性仍开放。

## 中心欧式球

- [小团簇树预算](../skills/math-euclidean-ball-maximal/references/small-cluster-tree-budgets.md)采用项目 R284–R287。先核对给定树的子测度支撑和质量，再用首次停止前沿支付观测区域。精确算例重放同一棵树的首次质量停止及首次重子停止，验证总质量各为 2。
- [跨尺度来源打包](../skills/math-euclidean-ball-maximal/references/cross-scale-source-packing.md)采用项目 R288–R289。把二进半径带按指数模四处理，每类按由大到小为新球分配来源。每个来源在同类只分配一次。局部装球条件同时供单带估计和已有来源的邻域费用使用。原 R289 有理例重放 242 个新见证、31 个旧来源见证及 4 个选定球。
- 若支撑在每个尺度满足 R289 的局部装球上界，来源定理的上界覆盖全部半径及有限正 Borel 测度。一般满维支撑上的无维弱型端点仍开放。有限程序核对覆盖与质量费用，维数一致常数来自配套解析定理。

## 调用入口

两个工具入口及总路由使用同一份索引。两项研究沿用原来的量词门槛。欧拉常数的整数形式需要在共同无穷子列同时证明整性、非零和趋零。中心欧式球条件界需要对同一输入族统一验证支撑假设。 [欧拉常数入口](../skills/math-euler-constant-irrationality/SKILL.md) · [中心欧式球入口](../skills/math-euclidean-ball-maximal/SKILL.md) · [工具路由](../skills/math-tool-router/SKILL.md)
