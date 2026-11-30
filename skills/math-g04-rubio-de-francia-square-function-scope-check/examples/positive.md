# 不交频率块的 p=2 恒等式

系数向量 (1,2,3,4) 分到两个互不相交正交频率块 {1,2} 与 {3,4}。两块能量和 1²+2²+3²+4²=30，等于输入总能量；这是 p=2 Parseval/正交分解的有限检验，常数为 1。

本例已实际运行，见 `audit_current/g/case_results_20261007.json`（G04-positive-disjoint-projection-Parseval）。它不证明 p>2 Rubio 定理，也不建立空间树迁移。

## Bounded Vilenkin finite-prefix gate

For the Walsh prefix `G=(Z/2Z)^3` with normalized counting measure, take Fourier
coefficients `(2,-1,3,0,1,-2,0,1)` and the disjoint integer intervals
`[0,2]`, `[3,5]`, `[6,7]`. Running
`python3 scripts/verify_vilenkin_prefix_gate.py --case positive` checks with
integer arithmetic that the three block projections have total squared norm 20,
equal to the input squared norm. This is only the finite `p=2` orthogonality
gate for the bounded-Vilenkin setting of Tselishchev; it is not a computation
of the paper's `p>2` constant or an Euclidean tree estimate.

## Reusable exact-rational input

The JSON file `workers/hist-analysis/vilenkin-input-positive.json` contains
eight dense rational coefficients and four disjoint inclusive intervals. From
the skill directory, run
`python3 scripts/verify_vilenkin_prefix_gate.py --input ../../workers/hist-analysis/vilenkin-input-positive.json`.
The exact output is input and block squared norm `65/8`, with marker
`VILENKIN_INPUT_PASS`. The finite checker evaluates the Walsh character table
directly and therefore does not use a floating-point FFT.
