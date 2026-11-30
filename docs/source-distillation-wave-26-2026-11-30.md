# 可逆链路径谱隙与有限代数证书

本批登记 18 份原件的可执行构件，其中 OpenAI 原稿 14 份、历史文献 2 份、欧拉常数来源 1 份、Google 原稿 1 份。各原件重新计算 SHA-256，另细化 10 份 OpenAI 原稿的限定参考。OpenAI 的 763 份本机归档中，533 份已关联安装构件，154 份为限定参考。 [OpenAI 逐篇索引](../skills/math-research/references/openai-sources/README.md) · [历史构件索引](../skills/math-research/references/historical-sources/verified-components-wave26.md)

## 统一可逆链的路径证书

将谱扰动技能中的 Diaconis–Stroock 单链示例接到可逆链的通用精确输入检查。对任何有限、正平稳权重的可逆链，程序可直接生成广度优先路由，可在最短路之间自动均分，也可检查逐个有序对的有限路径混合。选择单位度量或电阻度量，按有向边累计精确拥塞。原有两条演示命令和三态例的等号仍可复现。 [路径拥塞](../skills/probability-markov-spectral-mixing/references/reversible-path-congestion.md) · [正式来源](https://doi.org/10.1214/aoap/1177005980)

半惰性四环的广度优先下界为 \(1/5\)，分流提高到最优路径下界 \(1/3\)。同一链的精确谱隙为 \(1/2\)。独立 SymPy 校验对 96 组可逆链与度量组合，逐一算出 Poincaré 矩阵的全部主子式。 另对 96 组链与度量显式枚举最短路，核对压缩计算的每条有向边负载。确定性交替的两状态反例保留右谱隙下界 \(2\)，绝对谱隙字段为空。

## 固定 Lean 附件

从固定 Git 对象提取的 CM Hodge 工程已通过源码锁定。将 Lean 4.34.1 安装到隔离工作区后，核对官方发布包 SHA-256，并用该版本跑通两条 Lean 示例及其公理报告。Lake 对固定 Solution 模块的构建在 145 秒后结束，未返回编译结果。该附件的声明、公理及 Comparator 验收仍待完成。Lake 清单的哈希在构建尝试前后相同。 [上游说明](../skills/lean-formal-proof/references/openai-cm-hodge-upstream.md) · [Lean 官方发布](https://github.com/leanprover/lean4/releases/tag/v4.34.1)

## OpenAI 有限构件

- Fourfold nonvanishing by minimal metrics and moving jets。physical pp. 9--10, 12: full moving-jet evaluation kernels, their successive truncations, and the finite rank condition; only a supplied rational restriction diagram is checked。 [构件说明](../skills/math-ag-divisor-intersection-ledger/references/jet-truncation-lifting-wave26.md)
- Lifting sections from the reduced support of an adjoint。physical pp. 11, 15--21: A_(d+1) ->> A_d truncations and the subsequent filtered-frame lifting route; only finite matrix compatibility/surjectivity is checked。 [构件说明](../skills/math-ag-divisor-intersection-ledger/references/jet-truncation-lifting-wave26.md)
- Fiber functors for finite symmetric tensor categories in positive characteristic。Fiber functors for finite symmetric tensor categories in positive characteristic, physical p. 6, Proposition 3.2: exact finite prime-field evaluation/coalgebra subcalculation only; no general fiber-functor conclusion。 [构件说明](../skills/math-algebraic-transfer-certificates/references/openai-wave26-finite-additive-coalgebra.md)
- Lipschitz Equivalent Separable Banach Spaces Need Not Be Linearly Isomorphic。Physical PDF pp. 15--16, Lemma 5.2 and (5.2)--(5.3): exact finite fixed-slot Hilbert coordinate routing, inverse reconstruction, and pair-distance-square witness only。 [构件说明](../skills/math-m05-cut-metric-construction/references/frozen-slot-routing.md)
- The curve scaling limit of half-plane double dimers。Finite ordered uniform perfect-matching pairs on a rectangular square-grid: exact seam interval and rank-potential checks for source equations (16) and (25); no transfer, cap-positivity, tightness, or scaling-limit claim。 [构件说明](../skills/probability-determinantal-dependence/references/openai-wave4-pa3.md)
- Thermal FK–Ising interfaces and massive SLE。Physical pp. 15--16, Proposition 3.10: exact finite two-branch protected-sheet martingale normalization with declared rational probabilities, square-error budget, and nonzero projection; no FK--Ising construction, protection estimate, tightness, or massive-SLE claim。 [构件说明](../skills/probability-martingale-stopping/references/openai-wave26-fk-ising-protected-sheet.md)
- Nonuniqueness for bounded measurable scalar conductivities in three dimensions。Physical pp. 5-6. Exact rational eight-scalar-leaf coordinate-join witness for (3.4), including all three harmonic/arithmetic joining stages and strict supplied leaf interval. It excludes field construction and all boundary-data conclusions。 [构件说明](../skills/math-geometric-pde-reductions/references/openai-eight-leaf-coordinate-laminate.md)
- Marked polygon correlations and one-arc bounds。Physical pp. 4--7: finite disk connectivity and Lemma 3.1's marked-loop selector only; exhaustive fully occupied noncrossing matching skeleton, excluding vacuum weights, contours, and all one-arc/polygon estimates。 [构件说明](../skills/math-honeycomb-finite-boundary-flux/references/openai-marked-pair-connectivity.md)
- Virasoro Constraints for Projective Complete Intersections。physical pp. 5--6, Section 2.2 and Proposition 2.1: paired loop-space identities and ell_k=ell_0(z ell_0)^k; finite exact mode action only。 [构件说明](../skills/math-operator-algebra-certificates/references/openai-virasoro-finite-mode-relations.md)
- Virasoro Constraints under Projectivization。physical pp. 5--7, Sections 2.2--2.4 and Lemmas 2.2--2.3: common loop modes and coefficientwise finite quantization setting; finite exact mode action only。 [构件说明](../skills/math-operator-algebra-certificates/references/openai-virasoro-finite-mode-relations.md)
- Brownian continuum random tree limits of finite Fortuin–Kasteleyn maps above four。Physical pp. 14--17, Sections 4.1--4.3, equations (4.1)--(4.8), Lemma 4.1, Lemma 4.2, and Proposition 4.3. Source-bound critical Boltzmann block-tree transfer under the stated endpoint inputs。 [构件说明](../skills/probability-generating-function-boundaries/references/wave26-fk-critical-block-tree.md)
- The Mézard–Parisi formula for diluted spin glasses。physical PDF p. 3, equations (2.5)--(2.12): exact finite local factor-message diagnostic only; p. 4 Theorem 2.1 remains an asymptotic Poisson even-arity result under its stated hypotheses。 [构件说明](../skills/probability-information-cluster-expansion/references/openai-diluted-spin-glass-factor-tree.md)
- A positive solution to Tingley’s problem。Physical p. 9, Section 6: finite exact audit of supplied signed-coordinate ternary cube-shell data and its specified radial/midpoint extension; no finite-to-global or arbitrary-Banach extension claim。 [构件说明](../skills/math-m03-near-extremizer-stability/references/wave26-tingley-finite-radial-extension.md)
- The Stable Hurewicz Image of the Sphere at Two。Lemma 2.9, physical p. 13: finite connected graded polynomial Hopf presentations over F_2 only; checks supplied coproduct algebra and primitive square roots, excluding Steenrod actions, space realization, and stable-Hurewicz conclusions。 [构件说明](../skills/math-cohomological-transfer/references/polynomial-hopf-square-roots.md)

## 其他来源

- 有界 Vilenkin 来源的有限 Walsh 前缀工具可读入任意二的幂长度的有理系数和频率区间，用精确 Haar 归一化计算核对能量。正例两端均为 \(65/8\)。 [正式来源](https://doi.org/10.1070/SM9482)
- Latała–Nayar 的偶阶矩工具检查给定有理矩阵的秩门槛和 Hadamard 幂。四阶正例得到精确量 \(179\le 537\)。[发表版](https://doi.org/10.1016/j.aim.2020.107414)
- Mortici 的二次有理对数构造用于生成欧拉常数的渐近数值种子。\(n=1000\) 时对数参数为 \(1680396037/1681236305000\)，高精度复算了五阶缩放残差。严格区间仍使用已有余项证书。 [欧拉常数种子](../skills/math-euler-constant-irrationality/references/mortici-quadratic-asymptotic-seed.md)
- Google 双矩阵博弈的有限多尺度指数核账本按给定参数核验权重与残差。文献账本保留了原件与现行修订的不同哈希。 [指数核账本](../skills/math-bimatrix-kite-mixing/references/multiscale-exponential-kernel.md)

## 归档复核队列

已对照 5393 个去重归档身份，其中 5,392 个可追溯到逐篇索引，另有一份已登记的写作技能本机资料。现有方法和限定参考的下一批复核分别排入 1506 项和 496 项。

本批执行 45 项数学命令行用例，另复跑精确矩阵判断与仓库单元测试。安装检查覆盖兼容入口及其自动安装依赖。
