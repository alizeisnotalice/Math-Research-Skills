---
name: math-tool-router
description: 按任务、精度和实际可用性调用本机数学工具，执行或核验数学推导、符号计算、数值计算、优化及计算实验。适用于在 Python、MATLAB、Mathematica/Wolfram、本机 CPU/GPU 和已授权设备间选路，也支持直接指定工具，也可选择 Lean 4 形式化证明、附件复跑和定理审计。
---

# 数学工具引导

先确定计算要回答什么问题、所需精度及可接受误差。用户指定软件、后端或设备时优先落实，检查本轮接口、可执行文件、解释器、许可和所需库。选定一条执行路线后读取对应技能。具体数学方法和专题由 `math-research` 选择。

| 工作 | 执行路线 |
| --- | --- |
| Lean 4 形式化、证明修复或模块重放 | 用 [Lean 4 形式化证明](../lean-formal-proof/SKILL.md) 核对工具链、构建目标和证明。 |
| 核对 Lean 定理声明与论文、限制传递公理 | 用 [Lean 定理审计](../lean-theorem-audit/SKILL.md) 检查已构建定理、独立目标命题、显式等价桥接及各自的公理名单。 |
| 精确整数、有理数、有限枚举、数据处理 | `python-math`。优先使用项目已有解释器，能用标准库精确完成时直接运行。 |
| 欧拉常数 γ 的无理性、严格区间或指定分母排除 | 由[欧拉常数工具](../math-euler-constant-irrationality/SKILL.md)按目标分流。有理区间之后用 Farey 证书。中点短窗用[望远镜与二进分母](../math-euler-constant-irrationality/references/sondow-centered-telescope.md)。用[Todd 区间](../math-euler-constant-irrationality/references/sondow-todd-scaled-interval.md)排除整除指定公分母的候选。整系数余项仍核对完整分母。 |
| Hasse 正 Laurent 块的矩区间，或普通系数整数块的尾界 | 矩数据用[正矩区间](../math-euler-constant-irrationality/references/hasse-laurent-next-moment.md)；稀疏整数候选用[逆阶乘尾界](../math-euler-constant-irrationality/references/hasse-dyadic-integer-blocks.md)。 |
| Hasse 稀疏 Laurent 块的原始或既约误差区间 | 用[Gregory 余项包围](../math-euler-constant-irrationality/references/hasse-dyadic-gregory-remainder.md)核对有理矩、正交权重、有限尾项和变号。 |
| Hasse 整数块的端点素数整除 | 用[素数带证书](../math-euler-constant-irrationality/references/hasse-dyadic-prime-band.md)核对原整系数对和给定窗口内的非零剩余类。 |
| Hasse 有界整数块的素数间隙与主阶轮廓 | 用[素数单元消去](../math-euler-constant-irrationality/references/hasse-prime-cell-cancellation.md)核对算术前提、尾和同余与高度间隙条件。固定有限尺度的整个 \(s=1,k=0\) 输入族可用[Farey 零输出](../math-euler-constant-irrationality/references/hasse-prime-cell-zero-output.md)筛除。 |
| 普通调和整系数的二次权形式、有向清分母或指定输出 | 用[二次权调和符号](../math-euler-constant-irrationality/references/quadratic-harmonic-forms.md)核验有限非零性。用[调和输出格](../math-euler-constant-irrationality/references/harmonic-output-image.md)计算允许的输出及定向修正。 |
| 远端调和窗口、保持逆矩的修正或奇数乘数优化 | 依次查[远端支撑](../math-euler-constant-irrationality/references/harmonic-bulk-output.md)、[逆矩修正格](../math-euler-constant-irrationality/references/harmonic-inverse-grid.md)和[精确奇数乘数](../math-euler-constant-irrationality/references/harmonic-odd-minimum.md)，保留余项与算术条件。 |
| 标准几何调和滤子、实逆幂与二进正幂消去 | 用[标准几何滤子](../math-euler-constant-irrationality/references/harmonic-two-place-filters.md)核对余项和既约分母。另加整数修正时单独核对新的实位移。 |
| Hasse–Jacobi 消对数短平移与非零余项 | 用[短平移证书](../math-euler-constant-irrationality/references/hasse-jacobi-finite-shift-block.md)核对全部素数、相邻调和方程及精确变号根数。 |
| Sondow 有理输出逐素数消元或奇偶位检查 | [张量正修正](../math-euler-constant-irrationality/references/sondow-tensor-rounding.md)验算最小正步长及最后分母，另用[可变深度奇偶位](../math-euler-constant-irrationality/references/sondow-binary-witness.md)检验指定次数的整数条件。 |
| 平方型 Sondow 核、带符号单元或最小正误差上界 | 分别用[平方核间隙](../math-euler-constant-irrationality/references/sondow-gram-gap.md)、[单元插值与 Todd 修正](../math-euler-constant-irrationality/references/sondow-cell-todd-corrections.md)及[单侧全局最优](../math-euler-constant-irrationality/references/sondow-one-sided-optimum.md)。 |
| 丢番图系统的二元下降、局部点换元或稀疏四次平方和 | 用[局部到整体的格子证书](../math-l21-local-to-global-lattice-certificates/SKILL.md)核对给定曲线点、局部方程或发布的多项式系数。比较余项与具体高度前提可读 [V22 依赖复核](../math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)。 |
| 从整数多项式核查谐和项的素数幂分母 | 用[素数幂余数](../math-euler-constant-irrationality/references/harmonic-denominator-prime-power.md)筛查约分后的深度。最高层消去时逐步提升模数。 |
| 单纯形齐次多项式的正系数证书 | 用 [Pólya 乘子](../math-c03-moment-sos-certificates/references/polya-simplex-coefficients.md)核对有理展开与定量门槛的正下界。 |
| 独立部件单调系统的可靠度 | 用[精确分支定界](../math-c04-branch-and-bound/references/coherent-system-reliability.md)核对最小路集及已分类和未判定的概率质量。 |
| 有限二分匹配的 BK 不等式 | 用[精确匹配枚举](../probability-determinantal-dependence/references/bipartite-matching-bk.md)检查离散见证和指定范围内的概率比较。 |
| 三缓冲再入生产线负荷 | 用 [Dai–Weiss 有理门槛](../probability-queueing-heavy-traffic/references/dai-weiss-three-buffer-load.md)核对站点分配、严格负荷与流体定理的输入。 |
| 有理安全值、单色矩形分割树、边卡组反演、静态价格 LP、有限群关系与平方根见证 | 按 [Google Cogentic 构件索引](../math-research/references/google-cogentic-2026-11-25.md) 选择精确算术或枚举脚本。 |
| Sondow 的相邻 Todd 短移位及逐素数幂清除 | 用[相邻短移位](../math-euler-constant-irrationality/references/sondow-adjacent-short-shifts.md)核对模关系和误差。用[素数幂清除](../math-euler-constant-irrationality/references/sondow-prime-power-clearing.md)核对实际剩余分母。 |
| Diophantine 逼近的精确有限证书 | 目标为 γ 时先用欧拉常数入口隔离 γ 和核对真实分母。其他目标用 [整数线性形式](../math-integer-linear-form-rates/SKILL.md) 转换已证高度与余项界，用 [Hankel–Padé](../math-hankel-pade-certificates/SKILL.md) 审查有限系数和正矩投影下界，用 [交错倒数连分数](../math-alternating-reciprocal-criteria/SKILL.md) 核对分母增长与截断。 |
| 单比值子模性、有限 Markov 桥、树度量输运 | 分别用 [单比值判据](../math-a01-fractional-normalization/references/han-2020-submodularity.md)、[终点桥](../math-h02-exponential-tilting-saddlepoint/references/aguilar-gatto-finite-bridge.md) 和 [树输运](../math-d01-kantorovich-duality/references/tree-metric-transport.md) 生成精确证书。 |
| 有限原子后验树的停止证书 | 用 [后验树与停止见证](../math-e04-snell-envelope-optimal-stopping/references/finite-atomic-posterior-tree.md) 校验精确重心、停止后验和树内 Snell 值。 |
| 一元区间非负、固定原子矩极点、有限链退出、独立 Bernoulli 原子比较 | 分别用 [区间平方和](../math-b02-semi-infinite-exchange/references/papp-univariate-interval-positivity.md)、[矩多面体](../math-b03-generalized-moments/references/finite-moment-face-guide.md)、[ETFSP 区间](../math-j03-nonlocal-balayage-exit-measure/references/etfsp-finite-certificate.md) 和 [精确原子比较](../probability-bernoulli-extremal-orders/references/kleiner_distance_two_exact.md)。 独立 Bernoulli 和的分布、尾概率及四种顺序用[精确分布比较](../probability-bernoulli-extremal-orders/references/exact-bernoulli-sum.md)。 |
| 二元线性码的均匀边缘、给定 SDP 与秩一切 LP 同值 | 分别用 [低阶列关系](../probability-boolean-fourier-invariance/references/binary-code-marginals.md) 和 [秩一切证书](../math-c01-semidefinite-lifting/references/roux-carr-ravi-rank-one-cut-certificates.md)。 |
| 离散矩的形状、有限 e-process、齐次 Mahler 转移 | 分别用 [概率形状](../math-b03-generalized-moments/references/discrete-shape-exact-guide.md)、[逆矩](../probability-martingale-stopping/references/finite_inverse_moment_type_ii.md) 和 [间隙转移](../math-hankel-pade-certificates/references/badziahin-mahler-gap-transfer.md)。 |
| 齐次化 QCQP、稀疏矩、全时域退出或 Wishart 矩 | 使用 [QCQP 同值](../math-c01-semidefinite-lifting/references/arima-kim-kojima-finite-qcqp-certificate.md)、[原子团分解](../math-b03-generalized-moments/references/ideal-sparse-finite-guide.md)、[相型退出](../math-j03-nonlocal-balayage-exit-measure/references/finite-exit-phase-type.md) 或 [精确 Wishart 矩](../probability-random-matrix-tensor/references/wishart-polynomial-moments.md)。 |
| 一维分段 ODE 的严格残差界 | 用 [分段 ODE 证书](../math-l03-rational-and-interval-certificates/references/piecewise-ode-residual.md)核对接缝、正零阶系数和端点输入，给出函数误差界。 |
| 可逆链的指数尾、附加等式输运、结构双二次型 | 用 [有限马尔可夫尾界](../probability-markov-spectral-mixing/references/finite-markov-chernoff.md)、[有限输运证书](../math-d01-kantorovich-duality/references/finite-constrained-transport.md) 或 [双二次 Gram](../math-c03-moment-sos-certificates/references/qi-cui-xu-monic-xsymmetric-gram.md)。 |
| 给定离散开关网络、环面有限谱包或除子表 | 分别使用[条件置换核](../probability-switch-network-cylinders/SKILL.md)、[环面谱密度](../math-torus-packet-spectral-density/SKILL.md)或[除子账本](../math-ag-divisor-intersection-ledger/SKILL.md)精确核验。 |
| 精确算子代数、有限上同调或几何方程 | 按输入选择[算子代数证书](../math-operator-algebra-certificates/SKILL.md)、[同调与上同调转移](../math-cohomological-transfer/SKILL.md)或[几何方程及归约](../math-geometric-pde-reductions/SKILL.md)。 |
| 非阿基米德解析 jet、完备逆塔或 Weil–Deligne 谱输入 | 按[非阿基米德转移](../math-nonarchimedean-analytic-transfer/SKILL.md)或[局部 L 因子证书](../math-weil-deligne-purity-lfactor/SKILL.md)核对完备性、谱数据和取值范围。 |
| 有理多项式在有理区间上的严格定号 | 用[精确 Bernstein 系数](../math-l03-rational-and-interval-certificates/references/rational-polynomial-sign.md)核对显式分割及开闭端点。 |
| 有限边连通概率、符号约束的区间及算术幂级数 | 给定独立边和接线规则用[精确连通概率](../probability-percolation-renormalization/references/openai-wave3.md)。核验严格上界记录用[有理区间](../math-l03-rational-and-interval-certificates/references/openai-semidecidable-bracketing.md)。核验有限 Taylor 前缀用[Mahler 的有限 Hankel 阶](../math-hankel-pade-certificates/references/mahler-function-transcendence-admission.md)。 |
| 两个实轴有限概率律的 Wasserstein–1 | 用[单调耦合与 1-Lipschitz 势函数证书](../math-d01-kantorovich-duality/references/finite-scalar-wasserstein.md)精确比较有理原子律。 |
| Grover 振幅放大、有限量子检索或振幅估计 | 用[量子振幅检索](../math-quantum-amplitude-search/SKILL.md)复算有限迭代成功率，区分已知标记率、未知标记率及查询资源。 |
| 中心欧式球（欧氏球）极大算子的弱型端点 | 从[欧式球工具](../math-euclidean-ball-maximal/SKILL.md)分流。有限下界用严格见证和接收体积；条件上界先核对支撑、局部覆盖或来源重叠的量词。 |
| 任意位置的有限正原子，或低维仿射支撑 | 仅知维数和原子数用[近远搭档上界](../math-euclidean-ball-maximal/references/near-far-atomic-count-bound.md)，已知质量可比较[方向与熵](../math-euclidean-ball-maximal/references/far-direction-entropy-budget.md)，已证仿射支撑时用[仿射维数上界](../math-euclidean-ball-maximal/references/atomic-affine-dimension-budget.md)。 |
| 欧式球的低维多分支、稀疏坐标、正交盒顶点或低方差新增行 | 根据支撑用[仿射分支与坐标稀疏](../math-euclidean-ball-maximal/references/affine-union-sparse-support.md)或[正交盒顶点](../math-euclidean-ball-maximal/references/orthogonal-box-vertex-budget.md)。已有完整新增区分区时用[近距质量对](../math-euclidean-ball-maximal/references/close-pair-new-volume-budget.md)。 |
| 低方差或临界近点对见证的完整观察并集 | 严格局部统计用[完整并集界](../math-euclidean-ball-maximal/references/full-witness-union-budgets.md)。临界情形可另查[凸核心与方向质量](../math-euclidean-ball-maximal/references/critical-convex-core-and-direction.md)和[势函数有向环](../math-euclidean-ball-maximal/references/critical-neighbor-potential.md)。 |
| 球面次高斯输入捕获较大质量的真实层集 | 用[球面大质量预算](../math-euclidean-ball-maximal/references/spherical-large-mass-budget.md)检查给定捕获比例和可选半径截断。 |
| 独立乘积、给定小半径上限的原子、有限混合团簇 | 分别用[连续半径乘积界](../math-euclidean-ball-maximal/references/product-input-radius-bounds.md)、[小半径捕获](../math-euclidean-ball-maximal/references/small-radius-capture-bounds.md)或[团簇标签熵](../math-euclidean-ball-maximal/references/cluster-label-entropy-budget.md)。保留绝对半径窗口和质量抽样。 |
| 欧式球的位移搬运、热近峰见证或平滑比较 | 用[运输半径带](../math-euclidean-ball-maximal/references/transport-radius-band.md)或[热近峰并集](../math-euclidean-ball-maximal/references/near-peak-all-scale-budget.md)。先核对同尺度的缺额与原始阈值。 |
| 中心球见证中的小直径质量核 | 用[锐直径阈值](../math-euclidean-ball-maximal/references/diameter-threshold-weak-one.md)核对常数 1 的适用门槛。单团相对半径不超过 1/2 时，可直接接到局部覆盖预算。 |
| 中心球见证的局部小团覆盖与全半径上界 | 用[局部覆盖预算](../math-euclidean-ball-maximal/references/all-scale-local-cover-budget.md)计算给定团数、相对半径及捕获比例下的弱型比上界。 |
| 加权有限欧式格点支撑与间距收缩 | [加权格点门槛](../math-euclidean-ball-maximal/references/weighted-lattice-thresholds.md)用最大单原子临界半径归一化，并核对固定间距或临界常数 8 的渐近范围。 |
| 中心欧式球的删点积支撑和任意正权重 | 用[加权分离积](../math-euclidean-ball-maximal/references/weighted-deleted-product-support.md)核对逐坐标分离、质量归一化及全半径界的渐近门槛。 |
| 中心欧式球的等权格点临界间距 | [近邻窗口](../math-euclidean-ball-maximal/references/lattice-critical-window-budget.md)核对格点边数、主项符号和适用余量。固定等权输入及单原子单位球阈值。 |
| 中心欧式球的小团簇树或跨尺度共享来源 | 有合格小团簇见证时用[小团簇树预算](../math-euclidean-ball-maximal/references/small-cluster-tree-budgets.md)。需要逐项去重时用[跨尺度来源打包](../math-euclidean-ball-maximal/references/cross-scale-source-packing.md)。 |
| 欧式球列表的辅助测度刺穿或相交图的局部预算 | 全列表用[分数刺穿](../math-euclidean-ball-maximal/references/fractional-piercing-budget.md)，按开来源球相交做局部分组时用[图邻域预算](../math-euclidean-ball-maximal/references/graph-local-piercing.md)。 |
| 严格嵌套的单原子临界球 | 用[临界球森林](../math-euclidean-ball-maximal/references/critical-ball-forest.md)重建祖先关系，精确计算交叠二阶矩、子球体积比例与密节点深度。 |
| 一维原子严格超水平集、指定多维原子开球捕获 | 用[一维精确并集](../math-euclidean-ball-maximal/references/exact-line-atomic-superlevel.md)或[最小包围半径](../math-euclidean-ball-maximal/references/atomic-capture-radius.md)比较严格阈值。 |
| 指定阶数的多对数 Laurent–Padé 构造 | 用[Hankel–Padé 证书](../math-hankel-pade-certificates/SKILL.md)求正规化多项式及精确首项余量。 |
| 分布型 OUQ 在给定支撑单元内合并原子 | 用[同分支原子合并](../math-l02-adversarial-input-search/references/ouq-supported-branch-merge.md)核对重心属于支撑及约束、目标变化。 |
| 三维双原子的完整严格超水平集 | 用[双原子包围](../math-euclidean-ball-maximal/references/two-atom-strict-superlevel-volume-3d.md)计算开球透镜和归一化弱型比。 |
| 优化三维等质量双原子间距 | 用[全间距最优化](../math-euclidean-ball-maximal/references/equal-two-atom-separation-optimizer-3d.md)得到唯一最优间距和严格弱型比区间。 |
| 平面 Lipschitz 方向场的短 Hilbert 变换 | 用[短尺度方向场](../math-short-directional-hilbert/SKILL.md)检查冻结方向、单位向量、全局 Lipschitz 常数和外截断。 |
| 周期径向观测域与单条 Fourier–Bessel 频带 | 用[精确单位窗密度](../math-fourier-bessel-high-frequency-sampling/SKILL.md)计算所有平移的最小重叠并核对抽样定理前提。 |
| 有限滤过树上的矩阵权 Carleson 嵌入 | 用[矩阵 Carleson 证书](../math-matrix-carleson-embedding/SKILL.md)检查 Loewner 预算和全局块二次型。 |
| 有限二元群 Fourier 平方和、矩阵谱范数后向误差与有限条件鞅耦合 | 分别用[Walsh 系数核验](../math-c03-moment-sos-certificates/references/finite-walsh-fourier-sos.md)、[后向误差](../math-l17-filtered-linear-algebra-certificates/references/minberr-normwise-backward-error-wave39.md)和[分层鞅耦合](../math-d01-kantorovich-duality/references/finite-conditional-martingale-coupling.md)。 |
| 有理对数线性池、有限相似性核熵 | 用[精确对数线性池](../math-d02-gibbs-entropy-duality/references/finite-log-linear-pool.md)核验整数指数的正规化；给定确定性表示映射 时用[相似性核熵](../probability-similarity-kernel-entropy/SKILL.md)计算诱导核和熵差。 |
| 标量单侧约束的指定增广拉格朗日鞍点 | 用[标量鞍点证书](../math-b04-qualification-facial-minimax/references/scalar-cone-saddle.md)核对全局鞍点和原目标最优值。 |
| 给定有限偏序的先决关系和精确线性扩张计数 | 用 [有限偏序理想计数](../probability-poset-counting-sampling/references/finite-poset-ideal-count.md) 验证有向无环约束并精确计数。 |
| 用有理级数核对欧拉常数区间 | [欧拉常数的 Gregory 系数区间](../math-euler-constant-irrationality/SKILL.md#gregory-系数的严格有理区间)计算指定项数的精确系数及尾界。 [任意整数底的 Addison 区间](../math-euler-constant-irrationality/references/base-b-addison-gamma-enclosure.md)按底数和截断块数计算严格有理区间。 |
| 条件层匹配或有限路径因果输运 | 用[信息约束输运](../math-d01-kantorovich-duality/references/finite-information-transport.md)编译等式并核验有理原始和对偶见证。 |
| Hardy 算子在有理阶梯函数上的二次亏损 | 用 [亏损证书](../math-m03-near-extremizer-stability/references/hardy-quadratic-deficit.md) 逐段积分，计入无穷尾段并返回精确对数式。 |
| 有端点消失条件的 Euler–Maclaurin 求积 | 用 [求积误差证书](../math-euler-maclaurin-quadrature-certificates/SKILL.md) 检查多项式、网格及误差的有理包围。 |
| 标准化单峰分布的尖锐尾界 | 用 [单峰尾界证书](../probability-unimodal-tail-certificates/SKILL.md) 检查事件方向、阈值和取等构造。 |
| 符号求导、恒等式、参数求解、高精度 | `mathematica-math` 或 `python-math` 的已验证符号环境。声明定义域、分支与精确输入。 |
| 给定整数核方向的可分离凸整数优化 | 用 [Graver 增广](../math-l04-mathematical-programming-workflow/references/graver-augmentation.md) 查可行增广及方向表的最优性条件。 |
| 正有理数的乘法独立、显式整数递推的有限剩余区间 | 运行[素赋值矩阵秩核验](../math-rational-logarithm-independence-gate/SKILL.md)或[有限递推核验](../math-recurrence-finite-screening/SKILL.md)。 |
| 有限树的总外连通支配、整数集小倍增与覆盖 | 对树用 [总外连通支配动态规划](../math-tree-outer-connected-domination/SKILL.md)求最小见证。对整数集用 [Ruzsa 覆盖与 GAP](../math-additive-structure-certificates/SKILL.md)返回覆盖关系并核对给定广义算术级数。 |
| 已知扩张 Markov 模型的矩阵区间 | 用 [共形维数的 Perron 检查](../math-conformal-dimension-perron-brackets/SKILL.md)给出有理谱半径区间和严格单位比较。 |
| 给定小图的三直径或装饰树独立多项式、自由群表示的给定变换轨迹 | 运行[有限图族见证](../math-finite-graph-family-witnesses/SKILL.md)或[自由群表示轨迹回放](../math-free-group-presentation-traces/SKILL.md)。 |
| 首一多项式在无穷远的形式 Böttcher 共轭 | 用[精确 Laurent 递推](../math-local-bottcher-formal-conjugacy/SKILL.md)计算有理系数并代回截断方程。 |
| 给定有限格与边颜色、平衡合并比较或互素整除条件 | 用 [有限约束证书](../math-l05-csp-sat-smt-encoding/SKILL.md#可运行的有限证书)核对给定候选、误差预算或整除商。 |
| 给定多项式单项式、点及截断阶的秩 | 用 [Hasse 喷射矩阵](../math-l17-filtered-linear-algebra-certificates/references/finite-hasse-jet-matrices-wave20.md)在有理数或素域上精确核对。 |
| 给定有限转移的正谱、迹尾或对易反射 | 用 [正转移算子有限证书](../probability-markov-spectral-mixing/references/openai-positive-transfer-spectral.md)核对迹尾量、平方亏损和奇偶探测量。 |
| 给定有限三角复形链接的有理角度或有限测度共同参数 | 用 [角链接证书](../math-m06-covering-space-obstructions/references/triangle-link-metric-certificates.md)核对闭路与转角，用 [有限测度转移](../probability-measure-convergence/references/finite-sampling-and-common-parameter-transfer.md)核对 GHP 和中心覆盖预算。 |
| 指数对轨道上有正分母的分式目标 | 用 [指数对轨道搜索](../math-exponent-pair-search/SKILL.md) 核验可行点、射影多边形裁切与分支下界。 |
| 无向简单图的分组路径与商图部件覆盖 | 用 [路由和提升证书](../math-edge-disjoint-routing-certificates/SKILL.md) 做有限搜索或按边精确核验。 |
| 给定二元拟阵的自对偶表示及混合装填/覆盖 | 用 [二元拟阵证书](../math-binary-matroid-certificates/SKILL.md) 核验限制张成、收缩独立性，并返回两组独立覆盖。 |
| 鞅的时间一致穿越、有限 Lotka–Nagaev、Milstein 或两样本 U 统计量 | 选 [鞅穿越账本](../probability-martingale-stopping/references/time-uniform-crossing.md)、[Galton–Watson 条件证书](../math-h01-uniform-cramer-moderate-deviations/references/lotka-nagaev-gw-moderate-deviation.md)、[Milstein 离散化](../probability-sde-discretization-deviations/SKILL.md) 或 [两样本 U 统计量](../probability-two-sample-u-statistics/SKILL.md)。 |
| 有限点及标签的投影覆盖、有限可逆链的谱隙 | 用 [加权投影](../math-g02-outer-lp-size-and-tree-stopping/references/openai-direct-wave-25-bochner-projection.md) 精确核对球、区间和积质量，或用 [路径拥塞](../probability-markov-spectral-mixing/references/reversible-path-congestion.md) 核验给定路由及谱隙下界。 |
| 有理半空间多面体的右端项扰动、面维数和最短步行 | 用 [多面体关联室](../math-polytope-incidence-chambers/SKILL.md) 做完整独立基的精确比较。 |
| 数值线性代数、ODE、优化、MAT 数据 | 按工具箱、已有代码和精度在当前 MATLAB MCP、MATLAB CLI 或 Python 数值栈之间选择。MATLAB 执行细节见 [MATLAB 工具说明](../math-research/references/tools.md#matlab)。 |
| MATLAB 绘图和 FIG | `matlab-plotting`。保存可复现源码及实际导出文件。 |
| 已成为瓶颈的批量数组、矩阵或 FFT | 使用 `local-hybrid-math` 实测 CPU 和可用 GPU 的端到端性能，在满足精度与内存预算的后端中选择。 |
| 已授权借用 MacBook 或 USB iPad | 分别使用 `remote-math-compute` 和 `ipad-math-node`，以当前身份、连接和实际支持的任务为准。 |

## 运行和核验

- 先查看本轮实际暴露的 MCP 工具。需要探测本机 CLI、应用候选或 Python 解释器时，复用 [probe_tools.py](../math-research/scripts/probe_tools.py)。`--python /path/to/python` 指定已有解释器，`--smoke python` 和 `--smoke wolfram` 执行有界试算。发现路径和模块只是候选，实际导入、调用和结果检查分别记录。 Wolfram 包装器探测失败时，按 Mathematica 技能核验已安装内核的直接批处理。
- 从最小有用计算开始。复现所需脚本、最小输入、实际版本、精度和关键参数随结果保存。核对约束、残差、边界或精确身份。严格计算证书要检查算术与覆盖范围，浮点结果说明容差与适用范围。
- 软件缺失、连接失败或许可不可用时，说明失败在哪一步。用户允许替代且任务能保留所需语义时，用当前可用后端完成并报告实际路线。指定交付必须来自某软件时，准确记录尚未完成的部分。
- 临时文件按项目约定放在 data 盘。先保存并核验产物，再关闭本次启动的进程并检查退出。已有会话只释放本次创建的资源，保留用户的未保存工作。超时只清理本次进程组。

## 复跑论文关联代码

先固定公开代码提交、算术后端、输入、命令、实际执行范围和输出。区分算术样例、模型条件和形式定理；形式化结论要核对工具链、构建、所依赖公理及声明与论文的对应关系。对已定位代码先选择可复验的有界部件，记录精确算术或容差。参见[A25 有限代码回放](references/a25-crossover-replay.md)。
