---
name: math-additive-structure-certificates
description: 对有限整数集的小和集、Ruzsa 覆盖见证及调用者给定的广义等差级数容器做精确核验。也核验有限正有理数集合的子集和支持、格子尺度和近极小计数条件。
---

# 有限加法结构证书

给定有限个互异正有理数时，用[有限子集和支持](references/finite-subset-sum-support.md)计算不同子集和数与原始格子尺度。使用近极小阈值前核对空集项、集合基数和允许的整数余量。

给定有限整数集 `A` 与非空有限整数集 `B`，运行 `scripts/check_ruzsa_covering.py`。
它贪心构造使平移 `x+B` 两两不交的极大集合 `X⊆A`，并返回每个
`a∈A` 的精确见证

```text
a = x + b_right - b_left,  x ∈ X, b_left,b_right ∈ B.
```

因此它核对 `A⊆X+(B-B)`、`|X||B|≤|A+B|`，也给出实际覆盖数
`|X|≤|A+B|/|B|`。这是 Ruzsa 覆盖步骤的有限整数实例。

若输入含 `gap`，脚本还逐点枚举调用者给定的广义等差级数，检查坐标
表示是否单射及 `A⊆P`。这个检查不构造级数，也不从小倍增推出级数。

```sh
python3 scripts/check_ruzsa_covering.py examples/ruzsa-covering-gap.json --exhaustive-maximal
```

`--exhaustive-maximal` 仅在 `|A|≤18` 时枚举所有极大不交平移族，验证每一
个这样的族都给出同一覆盖关系。超出该范围时保留贪心见证和解析不等式。

Chang 的论文给出多项式量级的 Freiman 容器结论。其已出版版本、原文
定位和本工具覆盖的有限步骤见[来源与范围](references/chang-freiman-covering.md)。
不要把一次有限覆盖、一个给定 GAP 或穷举写成论文的容器定理。

[正例](examples/ruzsa-covering-gap.json) 给出覆盖、proper GAP 和穷举验证。
[拒绝例](examples/ruzsa-covering-gap-rejected.json) 的 GAP 坐标表示碰撞，脚本应非零退出。
