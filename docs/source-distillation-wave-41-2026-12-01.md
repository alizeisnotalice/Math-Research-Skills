# 素数幂分母提升、径向频带抽样与剩余来源复核

## 欧拉常数

给定有限整数核，最高层余数为零后可继续计算 \(p^e B\bmod p^m\)。取 \(m=e\geq1\)，便可判定约分后 \(p\) 在分母中的精确指数。两个消对数核在 \(p=3\) 下分别得到 \(9B\equiv3\pmod9\) 和 \(9B\equiv0\pmod9\)，分母的 3 指数为 1 和 0。保留旧的单层输出。 [素数幂证书](../skills/math-euler-constant-irrationality/references/harmonic-denominator-prime-power.md)

另提取指定多对数的 Laurent–Padé 特化。\(r=2,n=3\) 时，精确首项余量是 \(878769z^{-4}/5072480000\)。原文附录的正常性用于该多对数族。欧拉常数仍需自己的逼近和分母论证。 [Kawashima 原文与构件](../skills/math-hankel-pade-certificates/references/kawashima-polylog-laurent-pade.md)

## 欧式球相关径向分析

新增 Fourier–Bessel 周期观测证书。精确枚举有理端点及平移断点，求所有单位窗口覆盖量的最小值。周期 \(3/2\) 的实算例得到 \(1/2\)，并核对周期起点之外的最小见证。抽样仍需单位频带支撑及来源的大频率条件。一般欧式球极大算子的弱型端点有独立的几何前提。 [新技能](../skills/math-fourier-bessel-high-frequency-sampling/SKILL.md)

## 其他来源

矩阵 Carleson 工具直接验算有限滤过树的 Loewner 预算与块二次型。OUQ 工具核对同支持单元、同分支下的一次原子合并。OpenAI 的 E×CM 有限性陈述登记到 A2 曲线入口，并保留 Hodge-generic 条件。 [文献构件](../skills/math-research/references/historical-sources/verified-components-wave41.md) · [早期项目来源](../skills/math-research/references/supplemental-sources/older-project-versions-wave41.md) · [A2 准入](../skills/math-modular-unlikely-intersections/references/openai-e-times-cm-a2.md)

指定归档重哈希 5,416 条路径与 5,394 个字节身份，和上批相同。上批剩余的 5 条中有 4 条接入适用范围，V22 完整整数刻画仍留作候选。旧项目剩余的 5 个身份已分别登记为有限构件、归档引用或版本关系。复核 56 条因入口变化需要重新绑定的用途。 [V22 发布与范围](../skills/math-research/references/recent-non-openai-sources.md)

## 实际验收

通过 12 项命令行验收及 34 项仓库测试。独立有理算术核对素数幂提升与径向周期覆盖，SymPy 对 28 个多对数 Padé 输入复算矩阵行列式和 Laurent 余项。
