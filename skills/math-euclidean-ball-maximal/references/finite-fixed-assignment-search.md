# 有限固定归属的精确分配搜索

`solve_ball_fixed_source_budget.py` 为**给定**有限正原子来源、给定
owner 和给定 task-owner 标签构造一个可由
`check_ball_fixed_source_budget.py` 独立复核的有理证书。它不重选标签；
因此 Round 74 的固定标签费用与自由重选费用不同，不能把本工具当成后者的
优化器。

输入沿用固定来源验证器的字段，但 `owners` 不给 `allocation`，并新增严格正的
`strict_capture_slack`。每个 task 的闭 LP 需求为

\[
d_t=\theta\eta P(B_t)+s,\qquad s=\texttt{strict\_capture\_slack}>0.
\]

任务球仍为开球。程序先检查 `P(B_t)>tau r_t^d`；因此输出的
`R_{o(t)}(B_t)\ge d_t>\theta\eta P(B_t)` 保留真正的严格捕获。
若研究只需要由原见证的严格性推出较低阈值，也可以把 slack 取为一个经核对的
任意小有理数；零 slack 被拒绝，以免本工具把闭约束误写成严格证书。

## 完成与 LP

对 owner 的 closed owner cluster 先要求逐原子
\(R_j(a)\ge P(a)\)。所有可用原子还必须位于该 owner 的闭 support ball。
因此输出中
\[
 P_j=\max(R_j,P|_{A_j})=R_j
\]
逐坐标成立；不是仅在总质量意义上完成。按 owner 内 tasks 的成员模式和
“是否 cluster 原子”分 cell。扣除 cluster 下界后，有限 LP 是

\[
 0\le x_C\le u_C,\qquad
 \sum_{C\ni t}x_C\ge d_t-\sum_{C\ni t}\ell_C,
 \qquad\min\sum_Cx_C.
\]

程序仅用 `fractions.Fraction`，穷举每个有限多面体的顶点。同时穷举 hinge 对偶

\[
 \sup_{\lambda_t\ge0}\left\{
 \sum_t\lambda_t d'_t-
 \sum_Cu_C\bigl(\sum_{t\in C}\lambda_t-1\bigr)_+\right\}.
\]

只有有理 primal/dual 值相等时才报告 `accepted-optimal`。若某 task 的全容量
小于需求，则单 task 容量与其正乘子射线是精确不可行证书。若 basis 上限不足，
程序仍可输出由全部允许质量构成、且经独立 checker 通过的可行证书，但状态为
`accepted-feasible-optimality-undecided`；它不声称最优性、不可行性或通用预算。

`claimed_total_allocation_budget`（可选）只比较本次固定输入的标量
\(\sum_jR_j(\mathbb R^d)\)。输出证书另写入 checker 实际算出的逐源
`claimed_budget`；二者不可混同，也都不是一般 Euclidean-ball 常数。

## 精确回放

```sh
python3 scripts/solve_ball_fixed_source_budget.py \
  --input examples/fixed-assignment-search-positive.json \
  --output /tmp/fixed-assignment-certificate.json
python3 scripts/check_ball_fixed_source_budget.py \
  --input /tmp/fixed-assignment-certificate.json
python3 scripts/solve_ball_fixed_source_budget.py \
  --input examples/fixed-assignment-search-infeasible.json
python3 scripts/solve_ball_fixed_source_budget.py \
  --input examples/fixed-assignment-search-positive.json --max-bases 1
```

第一组的固定最优标量质量为 `8/5`：共享 atom `a` 被两 owner 各使用 `3/10`，
而 owner atoms `b,c` 各完整保留 `1/2`。第二组以 `3/5` slack 使需求 `11/10`
超过可用质量 `1`，应以退出码 1 给出不可行证书。最后一组故意把顶点枚举上限
降为 1，应只报告可行、最优性未决。

`--output` 只写 verifier-compatible 证书；标准输出的求解报告保留 cells、严格
需求、primal/dual 与独立 checker 摘要。所有结论限于该有限输入；它不证明对所有
Radon 测度存在固定分配，也不证明中心欧式球极大算子的弱型界。
