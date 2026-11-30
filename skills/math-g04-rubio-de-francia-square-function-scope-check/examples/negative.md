# 重复区间按重数计

系数 (1,2) 的原能量为 5。若同一区间投影被列两次，平方函数能量变成 10，函数范数多出 √2 因子。因此 p=2 常数 1 的不交投影恒等式不能直接沿用到重复区间。

该有限反例已实际运行，见 `audit_current/g/case_results_20261007.json`（G04-negative-overlapping-interval-counted-twice）。

## Bounded Vilenkin gate rejects an invalid frequency family

`python3 scripts/verify_vilenkin_prefix_gate.py --case overlap` exits 2 after
showing that the duplicated frequencies increase the block energy. The
`noninterval` case also exits 2 because `{0,2,4}` is not an integer interval.
Neither rejection says that a different theorem for arbitrary frequency sets is
false; it records that this bounded-Vilenkin interval interface is unavailable.

The JSON file `workers/hist-analysis/vilenkin-input-reject-missing-support.json`
omits the nonzero frequency 7 from its interval family. It is rejected with
`VILENKIN_INPUT_REJECT`, reason `uncovered_nonzero_support: [7]`, and exit
2. This is an input-scope failure, not a claim about an arbitrary-set theorem.
