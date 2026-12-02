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
| 有限正有理数集合的子集和支持或近极小计数 | 用[有限子集和检查器](../math-additive-structure-certificates/references/finite-subset-sum-support.md)核对空集项、整数格尺度和精确计数。 |
| 有限加权图的离散 Neumann 条件 | 用[边界黏合检查](../probability-planar-isoperimetry/references/discrete-neumann-boundary-gluing.md)核对分量通量、有理势及外边界接触。 |
| 欧拉常数 γ 的无理性、严格区间或指定分母排除 | 由[欧拉常数专题](../math-euler-constant-irrationality/SKILL.md)按输入选择逼近、同余或分母证书，有理数检查用 Python。 |
| 相邻 Bessel 中心的严格夹逼 | 用[连续中心区间](../math-euler-constant-irrationality/references/bessel-consecutive-brackets.md)验算端点、严格嵌套和区间中的最小分母。 |
| Laguerre 既约分母、相位、稀疏幂次或导数输出格 | 用[多重 Laguerre 工作台](../math-gamma-multiple-laguerre-approximants/SKILL.md)选择有限和、模局部量、相位或本原格预算证书。 |
| 相邻 Wolfs 指标的和格 HNF、共同倍数或最近整数缺陷 | 用[相邻和格与舍入](../math-gamma-multiple-laguerre-approximants/references/wolfs-adjacent-lattice-embedding-r132.md)精确核对两个格的包含和最近整数。 |
| 在同一尺度比较 Euler 常数的两种取整 | 用[共同舍入](../math-euler-constant-irrationality/references/sondow-wolfs-common-rounding.md)逐项核对最近整数及模素数平方的结果。 |
| 半素数幂中心的 Sondow 调和项与固定权重消极点 | 用[共同调和极点](../math-sondow-log-fractional-certificate/references/sondow-prime-tower-common-pole.md)核对指定高度的余数与组合整性。 |
| 需要独立复算 Sondow 共同核或比较半截二项式和 | 用[Andersen 半截和](../math-sondow-log-fractional-certificate/references/sondow-andersen-half-prefix.md)比较两个精确公式和完整截断的区别。 |
| 指标 \(p^k-1\) 上的 Sondow 高层调和余数 | 用[完整端点压缩](../math-sondow-log-fractional-certificate/references/sondow-full-endpoint-compression.md)核对短截断与层差校正。 |
| 相邻 Padé 对数权重的局部可实现性 | 用[局部 Sylvester 像](../math-sondow-log-fractional-certificate/references/sondow-sylvester-local-image.md)核对逐素数系数条件及实际公分母。 |
| 丢番图系统的二元下降、局部点换元或稀疏四次平方和 | 用[有限有理四次证书](../math-l21-local-to-global-lattice-certificates/references/finite-rational-quartic-workflow.md)核对给定曲线点、局部方程或发布的多项式系数。比较余项与具体高度前提可读 [V22 依赖复核](../math-l21-local-to-global-lattice-certificates/references/zq-v22-dependency-audit.md)。 |
| 单纯形齐次多项式的正系数证书 | 用 [Pólya 乘子](../math-c03-moment-sos-certificates/references/polya-simplex-coefficients.md)核对有理展开与定量门槛的正下界。 |
| 独立部件单调系统的可靠度 | 用[精确分支定界](../math-c04-branch-and-bound/references/coherent-system-reliability.md)核对最小路集及已分类和未判定的概率质量。 |
| 有限二分匹配的 BK 不等式 | 用[精确匹配枚举](../probability-determinantal-dependence/references/bipartite-matching-bk.md)检查离散见证和指定范围内的概率比较。 |
| 三缓冲再入生产线负荷 | 用 [Dai–Weiss 有理门槛](../probability-queueing-heavy-traffic/references/dai-weiss-three-buffer-load.md)核对站点分配、严格负荷与流体定理的输入。 |
| 有理安全值、单色矩形分割树、边卡组反演、静态价格 LP、有限群关系与平方根见证 | 按 [Google Cogentic 构件索引](../math-research/references/google-cogentic-2026-11-25.md) 选择精确算术或枚举脚本。 |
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
| 中心欧式球（欧氏球）极大算子的弱型端点 | 从[中心欧式球专题](../math-euclidean-ball-maximal/SKILL.md)按支撑结构、严格见证及半径范围选证书。有理几何用 Python 核算。 |
| 有限欧式球半径窗的单场兼容性或已知半径上界的局部费用 | 用[最大权反链](../math-euclidean-ball-maximal/references/radius-window-lipschitz-antichain.md)核对共用半径场。已有局部上界和正测度分区时，用[有理费用账本](../math-euclidean-ball-maximal/references/local-laplacian-rational-accumulator.md)核算条件费用。 |
| 非等权原子的近邻关系和森林分块 | 先用[临界半径近邻图](../math-euclidean-ball-maximal/references/weighted-near-neighbour-graph.md)核对点对和图条件，再给定根与周期，用[模层切边](../math-euclidean-ball-maximal/references/forest-witness-cut.md)核对团见证保留率。 |
| 近邻图有环或需要多个尺度的稠密核心 | 用[退化度和核心质量](../math-euclidean-ball-maximal/references/near-neighbour-core-r317.md)剥离原图与同尺度子图，再用[团窗体积界](../math-euclidean-ball-maximal/references/clique-weighted-degree-budget.md)核算条件费用。 |
| 多套欧式球厚团分解重用同一来源 | 用[共享纤维质量](../math-euclidean-ball-maximal/references/shared-thin-cluster-mass.md)核对每套分解占用的区间与跨分解的并集主项。 |
| 欧式球见证带有分数标记且共享原子来源 | 用[来源邻域包络](../math-euclidean-ball-maximal/references/source-neighbourhood-witness-budget-r343.md)按实际共享关系核对核外质量和第一层代表预算。 |
| 已给定欧式球的可捕获原子和紧核，要判断分数标记能否同时严格越阈 | 用[固定支持模式的原对偶](../math-euclidean-ball-maximal/references/fixed-support-marking-lp-r344.md)核对严格余量和完整模式覆盖。 |
| 共享来源标记的覆盖率及遗漏体积 | 用[共享来源覆盖障碍](../math-euclidean-ball-maximal/references/shared-source-coverage-barrier-r345.md)核对公共云反例中的观察片比例上界。 |
| 超平面原子输入在指定底点的活跃投影窗 | 用[投影窗截断](../math-euclidean-ball-maximal/references/projected-window-truncation-r348.md)核对最后成功半径、严格截断和切片区间。 |
| 欧式球中任意半径减半的闭球至多捕获一半质量 | 用[远源对比例](../math-euclidean-ball-maximal/references/far-source-pair-bound-r324.md)在明确的距离比例门槛下核对单球的有序源对下界。 |
| 给定捕获球和排除球约束 | 用[混合球包围证书](../math-euclidean-ball-maximal/references/mixed-ball-envelope-r328.md)核对最优有限包络、空集判据和余维条件。 |
| 欧式球来源搬运且查询半径无上截断 | 用[无上截断搬运](../math-euclidean-ball-maximal/references/unbounded-transport-tail-r334.md)按精确间隙筛查并包围逐对径向尾项。 |
| 欧式球例外观察点有单原子占临界质量超过给定比例 | 用[伙伴环带和球透镜](../math-euclidean-ball-maximal/references/atom-partner-annulus-r340.md)把给定环带质量变成单原子的外体积预算。 |
| 每个成功欧式球内大部分质量由 \(H\ge2\) 个半径 \(hr\) 小球覆盖，且 \(h(2H)^{1/n}<1\) | 用[反向配对的球内覆盖](../math-euclidean-ball-maximal/references/opposite-pair-local-cover.md)取得 \(nb^2\) 型条件费用；输入未通过严格半径门槛时不要外推该界。 |
| 指定阶数的多对数 Laurent–Padé 构造 | 用[Hankel–Padé 证书](../math-hankel-pade-certificates/SKILL.md)求正规化多项式及精确首项余量。 |
| 分布型 OUQ 在给定支撑单元内合并原子 | 用[同分支原子合并](../math-l02-adversarial-input-search/references/ouq-supported-branch-merge.md)核对重心属于支撑及约束、目标变化。 |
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
