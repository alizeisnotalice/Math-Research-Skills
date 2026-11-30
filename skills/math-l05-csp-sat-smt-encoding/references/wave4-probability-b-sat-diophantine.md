# SAT and guarded Diophantine operations

Scoped reference. The balanced-comparisons recurrence in the fixed-clause SAT source is usable only after its near-supermin comparison and cited recurrence hypotheses are supplied; it outputs the stated threshold-sequence comparison, not a threshold oracle.

For nonnegative polynomial systems, guarded mutually exclusive cases whose inactive auxiliaries are uniquely zeroed can be composed, and finite conjunction can be compiled to one equation by a sum of squares. Do not use this compiler over unrestricted integers/rationals or overlapping guards without a separate uniqueness certificate.

Sources: *A Limiting Satisfiability Threshold for Every Fixed Clause Size*, SHA-256 `5318fe3d0e3db4e4c22f79dc8b342ae38fc1ddd60172ba78a00ee612c1576365`, physical pp. 15--16, Lemma 5.4; and *Single-fold Diophantine representations*, SHA-256 `0fa6bf81ce22ef3a220e0d05ef9dde5cd3af01fb2eb2c493b43dbcd5d79077f5`, physical pp. 4--6, Definition 2.1 and Lemma 2.2.

## 固定来源

- 物理页 15, 16。Lemma 5.4 SHA-256 `5318fe3d0e3db4e4c22f79dc8b342ae38fc1ddd60172ba78a00ee612c1576365`。[A Limiting Satisfiability Threshold for Every Fixed Clause Size](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/article.pdf)
- 物理页 4, 5, 6。Definition 2.1 and Lemma 2.2 SHA-256 `0fa6bf81ce22ef3a220e0d05ef9dde5cd3af01fb2eb2c493b43dbcd5d79077f5`。[Single-fold Diophantine representations](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Single-fold-Diophantine-representations-September-24-2026/paper.pdf)

## 平衡树的有限误差预算

给定整数 `s≥2`、`n≥s²`、非负有理 `A` 与正有理 `β`，写 `n=qs+t`。将 `n` 组织为 `q−t` 个大小 `s` 和 `t` 个大小 `s+1` 的叶块，内部按叶块数折半。每次合并用假设 `u_{a+b}≥min(u_a,u_b)−A min(a,b)^(−β)`，程序检查大小比落在 `[1/3,3]`。余数非零时另用 `u_{s+1}≥u_s−As^(−β)`。

从根往下，每个子树的叶块数至多为父树的 `2/3`。所以从叶向上第 `j≥0` 次合并时，父树叶块数至少为 `2(3/2)^j`，较小子树至少含父树叶块数的三分之一。沿路径求和，再加邻接误差，得到统一损失上界 `As^(−β)(1+(3/2)^β/(1−(2/3)^β))`。程序还对给定树返回更紧的最大路径损失包围。正有理 `β=p/q` 的损失用有理二分和整数幂比较包围，比较给定 `u` 时直接对正差取 `q` 次幂。指数的分母较大时整数幂成本会增加。

```bash
python3 scripts/check_balanced_minimum_budget.py examples/balanced-minimum-budget-positive.json
python3 scripts/check_balanced_minimum_budget.py examples/balanced-minimum-budget-rational-exponent.json
python3 scripts/check_balanced_minimum_budget.py examples/balanced-minimum-budget-rejected.json
```

可省略 `values` 计算条件式损失预算。传入 `values` 时提供用到的所有大小对应的整数或有理数字符串。第一例输出精确路径损失 `13/18`、有限下界 `7/9`。第三例因根节点比较失败而退出。结论的量词为输入中的有限树。随机公式的原始比较假设和渐近问题仍由各自的分析承担。
