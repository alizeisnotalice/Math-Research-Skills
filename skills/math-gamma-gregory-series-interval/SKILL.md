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

## 有限类似物的兼容入口

Matsusaka--Miyazaki--Yara 的 Dobiński/Gregory 有限环对象现由
[有限调和和递推技能](../math-harmonic-sum-recurrences/SKILL.md#有限-dobinskigregory-系数)
负责。旧脚本、样例和参考页路径仍保留为轻量转发，因而已有调用可以继续：

~~~sh
python3 -B scripts/dobinski_gregory_finite_recurrence.py --rank 2 --through 9 --self-test
~~~

它只产生有限整数系数；不是实数 \(\gamma\) 的有理逼近，也不提供无理性结论。
