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
