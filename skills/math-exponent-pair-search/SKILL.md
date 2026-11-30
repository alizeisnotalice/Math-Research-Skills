---
name: math-exponent-pair-search
description: 在给定有理种子的 A/BA 指数对轨道上，按严格或非严格仿射约束最小化有理线性分式的最大值。用于搜索可行指数对、认证全轨道下界和重放分支定界证书。
---

# 指数对轨道搜索

1. 固定种子和线性约束，标明严格不等式。默认种子为经典指数对 \((0,1)\)。自定义种子的解析指数对身份由调用方提供。
2. 写出目标的各个线性分式。分母须在三角形 \(T=\operatorname{conv}\{(0,1),(1/2,1/2),(0,1/2)\}\) 上严格为正。使用有理系数、容差及展开节点的预算。
3. 用 [分支定界及重放说明](references/lelechenko-projective-orbit-search.md) 指定输入。保存原问题、搜索输出、可行点及其运算路径、证书重放输出。若目标返回无上界，继续保留实际可证的下界和未决分支。
4. 将结果用于振荡和时，再按 [振荡和几何误差](../math-n03-oscillation-and-geometric-remainder/SKILL.md) 检查相位和、来源所要求的指数对条件及归一化。当前界的对象是给定种子的离散 A/BA 轨道。需要凸包或更广的指数对族时另行建立相应的覆盖和优化证明。

用 [正例](examples/constrained-max-of-ratios.json)、[严格边界空集](examples/strict-boundary-infeasible.json) 和 [零分母拒绝例](examples/denominator-boundary-rejected.json) 复跑三类输入。
