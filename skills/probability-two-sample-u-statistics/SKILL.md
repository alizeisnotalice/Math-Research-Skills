---
name: probability-two-sample-u-statistics
description: 核验有限支持两样本 U 统计量的 Hoeffding 投影、核支配条件和 jackknife Studentization。用于在调用 Studentized 两样本 U 统计的中偏差结果前核对模型前提。
---

# 两样本 U 统计量的有限前提与 Studentization

用于两组独立样本、单个 \(X\) 和单个 \(Y\) 的对称核特例。先明确总体分布、核、样本、目标统计量和有限支持建模。运行 scripts/check_two_sample_u_premises.py 读取 JSON 输入。

检查器以精确有理数计算 \(\theta\)、两个一阶 Hoeffding 投影、方差、三阶矩、源文公式 (2.7) 的逐点核支配不等式，以及来源公式 (2.5) 的 leave-one-out jackknife 标准化量。它输出 \(p=3\) 时来源定理窗口中三个量的六次幂，保留普适常数 \(c\)。

Chang、Shao、Zhou的 Theorem 2.2 还要求两个总体样本独立、指定 \(p\)-矩，以及随 \(n_1,n_2,x\) 变化的范围。有限支持检查可在该特例中证实输入的分布和核满足其可计算前提。它不从单个样本认证总体分布，不计算论文的未知常数 \(C,c\)，不外推出一般阶 \((s_1,s_2)\) 核，也不把有限样本算出的数值写成 Cramér 尾比结论。

需要相对正态尾的统一 Cramér 路由时，参见 [H01](../math-h01-uniform-cramer-moderate-deviations/SKILL.md)。固定终点条件 Bernstein 和时间一致鞅 crossing 分别使用 [I01](../math-i01-ordered-increment-conditional-bernstein/SKILL.md) 与 [鞅停止](../probability-martingale-stopping/SKILL.md)。

来源、公式和范围见 [两样本 Studentized U 前提](references/chang-shao-zhou-two-sample-u-premises.md)。
