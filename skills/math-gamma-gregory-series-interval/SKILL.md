---
name: math-gamma-gregory-series-interval
description: 兼容旧调用并转入欧拉常数技能中的 Gregory 系数严格有理区间。适用于已有脚本路径或旧技能名。
---

# Gregory 系数区间兼容入口

本入口保留旧技能名、脚本路径、样例和来源相对路径。新的规范说明、路由和
资源位于[欧拉常数无理性技能](../math-euler-constant-irrationality/SKILL.md#gregory-系数的严格有理区间)。

既有命令继续可用：

~~~sh
python3 -B scripts/gregory_series_interval.py --terms 5
~~~

该命令与规范资源中的 `scripts/gregory_series_interval.py` 使用同一接口。
输出是有限 Gregory 级数的严格有理区间，不构成无理性结论。

## 有限类似物的系数回放

若输入明确是 Matsusaka--Miyazaki--Yara 的有限环
\(\mathcal A\) 模型中的 Dobiński/Gregory 系数，使用下列精确整数回放：

~~~sh
python3 -B scripts/dobinski_gregory_finite_recurrence.py --rank 2 --through 9 --self-test
~~~

它复现 P27 Theorem 1.2 的 \(b_{r,j}(n)\) 递推和论文给出的 \(r=2\)
前缀。该对象服务于 Dobiński/Bessel 值和有限类似物，既不是逼近实数
\(\gamma\) 的有理序列，也不提供无理性论证；完整来源、版本和边界见
[有限类似物的范围](references/dobinski-gregory-finite-analogue.md)。
