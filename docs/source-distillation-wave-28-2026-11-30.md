# 欧拉常数与欧式球极大算子工具

本批从 9 份原件提炼可执行构件，其中 OpenAI 原稿 6 份、历史文献 1 份、欧拉常数文献 2 份。另有 19 份 OpenAI 原稿更新了限定范围。当前 763 份 OpenAI 归档中，544 份已采用构件，148 份保留为限定参考。 [OpenAI 索引](../skills/math-research/references/openai-sources/README.md) · [历史构件](../skills/math-research/references/historical-sources/verified-components-wave28.md)

## 欧拉常数

Sondow 新工具对同一个稠密支撑向量联检素数行消对数、Abel 定号、整系数、长度和有限分母条件。公开公式生成的 N=30 例子有非零定号余项，向量的 ℓ¹ 长度有 1,257 位十进制数。Elsner 的两条路线复用同一个整数权重生成器，联合常数的调和部分用精确的成对加和。对 a/b=2、d=42、m=2，优化前后的精确有理数和命令行结果一致。原 d=3、m=5 区间输出也一致。多重 Laguerre 工具在 n=2、x=3/2 给出 399−412(γ+log(3/2))。构造无穷多组足够短的关系仍是开放步骤。 [Sondow 定号门槛](../skills/math-sondow-log-fractional-certificate/references/dense-kernel-finite-verifier.md) · [Elsner 联合常数](../skills/math-euler-constant-irrationality/references/elsner-gamma-log-approximants.md)

## 欧式球

中心开球采用 Lebesgue 体积，阈值显式乘单位球体积。新技能提供接收盒的严格下界和平滑余量、原子的全半径高度带、集中支撑的条件上界，以及固定来源子测度的配额核对。二维接收盒得到有限弱型比下界 3/(5π)。坐标盒上下界用 240 组输入共 6,670 个点的精确直接累积核对。来源重复例在声称 K=1 时发现实际 K=2。一般来源分配的存在性和非集中余量仍未解决。 [欧式球技能](../skills/math-euclidean-ball-maximal/SKILL.md) · [固定来源预算](../skills/math-euclidean-ball-maximal/references/fixed-source-budget.md)

## 逐篇引用与背景用途

在已有 138 条带日期与依据、当前无技能路线的复核结果之外，本批核对 57 条来源的实际用途。仅作出处 15 条，具有明确数学依赖的 33 条，限定为邻近背景的 9 条。当前角色有可追溯处置的共 195 条，待处置队列有 4,193 个身份。新的处置记录保存技能文件指纹，技能内容或路线变化时重新入队。 [现行引用记录](../skills/math-research/references/active-citation-audit-2026-11.md) · [队列维护](maintenance.md)

## 偏序的精确通用计数

通用计数器接受给定标签及前驱边，拒绝有向环，按可达序理想做精确递推。两行分拆定理的专用公式仍可独立回放。普通正例精确输出 4，另对四点上的 543 个无环原始关系逐一用全排列复算，全部相同。 [有限偏序计数](../skills/probability-poset-counting-sampling/references/finite-poset-ideal-count.md)

## 可执行构件
- Canonical ampleness of compact hyperbolic Kähler manifolds。physical p. 26: exact finite ray-by-ray certificate for the N + eta H Kleiman-positive conclusion, conditional on a supplied complete closed polyhedral curve cone and geometric attestations.。 [构件说明](../skills/math-ag-divisor-intersection-ledger/references/polyhedral-kleiman-ampleness-wave28.md)
- The metric Blaschke theorem。Physical pp. 6--7, Proposition 3.1 and Equations (3.6)--(3.8): exact supplied rational Jacobi--Lagrangian graph matrix determinant and Schur factorization only; excludes construction of Jacobi fields, periodicity, graph-chart and cut-incidence hypotheses, polar density, and the metric Blaschke theorem.。 [构件说明](../skills/math-geometric-pde-reductions/references/openai-jacobi-lagrangian-graph-wave28.md)
- Global Arthur Enhancements of Cuspidal Excursion Parameters。physical p. 64, Lemma 8.4: exact finite Artinian principal-local model of successive tensor-product vanishing only。 [构件说明](../skills/math-cohomological-transfer/references/truncated-local-tensor-vanishing.md)
- Every complex K3 surface is Oka。physical p. 13, Lemma 3.2: exact arithmetic audit of caller-supplied C h^(-p)e split and C h^(-p)e^2 correction budgets after the buffered holomorphic-spray hypotheses have been supplied.。 [构件说明](../skills/math-holomorphic-local-to-global-transfer/references/buffered-spray-exact-budget-wave28.md)
- Renewal and changes of law for critical honeycomb walks。Installed a rational finite-coefficient checker for the strict-bridge renewal and one additive-reward convolution. It requires a supplied complete normalized finite irreducible law and makes no claim about actual honeycomb factorization, infinite normalization, or exponents.。 [构件说明](../skills/math-honeycomb-finite-boundary-flux/references/openai-irreducible-renewal.md)
- Weak pure infiniteness and O-infinity absorption。physical pp. 1--2, equation (1.1): exact finite rational-real certificate for an already supplied three-error witness only。 [构件说明](../skills/math-operator-algebra-certificates/references/finite-strong-pure-infiniteness-witness.md)
- f27046bc87b1 · An Efficient Data Structure for Counting All Linear Extensions of a Poset, Calculating Its Jump Number, and the Likes。For a supplied finite acyclic prerequisite relation, count linear extensions exactly by a bounded order-ideal recurrence. Wildcard-row compression, rank/jump statistics, any complexity guarantee, and use as the two-row theorem proof are excluded.。 [构件说明](../skills/probability-poset-counting-sampling/references/finite-poset-ideal-count.md)
- 32 · On Rational Approximations to Euler's Constant and to γ + log(q)。Exact Fraction implementation of the Bernoulli-corrected rational transform for gamma+log(a/b), with a deliberately coarse but explicit rational finite error certificate obtained from the published bounds using pi>3. It preserves gamma/log separation and makes no denominator, nonvanishing, or irrationality claim.。 [构件说明](../skills/math-euler-constant-irrationality/references/elsner-gamma-log-approximants.md)
- 38 · Rational approximation of Euler's constant using multiple orthogonal polynomials。For supplied n>=1 and x=a/b>0, verifies the exact n-th derivative transition from the type-I Laguerre pair to the mixed pair coefficient by coefficient, then supplies the Proposition 2.6 integer normalization for the finite form in gamma+log(a/b). No error, nonvanishing, irrationality, or general asymptotic claim.。 [构件说明](../skills/math-gamma-multiple-laguerre-approximants/references/mixed-laguerre-operator-normalization.md)

本批执行 30 项数学命令行验收，另执行偏序的独立穷举、复核重开回归测试及仓库和部分安装检查。

## 固定 Lean 附件

带 Git 跟踪的固定目标检查已完成，记录约 20,989 个待构建目标。118 次短 Git 探测没有克隆或抓取延迟。已构建官方 Mathlib 缓存客户端，取到 646 个缓存文件并解包 636 个，随后达到本轮时限。锁定清单哈希一致。目标编译、声明、公理和 Comparator 仍待验收。 [固定目标](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json)
