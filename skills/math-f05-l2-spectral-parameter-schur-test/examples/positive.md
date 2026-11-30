# 适用案例

取 A=[[1,1/2],[1/2,1]]、p=q=(1,1)，行和列和均为 3/2，故 ||A||₂≤3/2；特征值为 3/2、1/2，达到该界。

已执行检查：`audit_current/f/cases.json` 中的 `F05-POS`；逐项输出见 `audit_current/f/example_execution_20261007.txt`。这些有限计算只核验该例，不证明一般定理。

Wave 19 added two exact finite replays:

- `python3 -B scripts/check_passive_port_averaging.py examples/passive_port_zero_mean.json` checks the two-port zero-mean closure/averaging identity from the scoped OpenAI source.
- `python3 -B scripts/check_symmetric_weighted_schur.py examples/symmetric_weighted_schur_positive.json` gives the rational certificate `R=7/9` and `C=3/4`, hence `||T||^2 <= 7/12` for its finite weighted kernel.
