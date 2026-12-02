---
name: math-euclidean-ball-maximal
description: 研究 Lebesgue 测度上的中心欧式球（欧氏球）极大算子弱型端点。核对有限接收区域下界、全半径高度带、临界球嵌套、小直径质量核的锐阈值，以及低方差、临界近邻或球面大质量见证的完整观察并集。对有限原子可核对原子数、固定正余维比例的仿射支撑和正交盒支撑。给定有限来源球列表时，可复核分数刺穿、来源开球相交图、多尺度小团簇与来源质量预算。
---

# 中心欧式球极大算子

固定维数 \(d\)，记 \(\omega_d=|B_2^d|\)，用中心开球
\[
M_B^c\mu(x)=\sup_{r>0}\frac{\mu(B(x,r))}{\omega_d r^d}.
\]
输入为有限正 Radon 测度或非负 \(L^1\) 密度。计算时用 \(\tau=\alpha\omega_d\) 归一化阈值。接收体积用 Lebesgue 测度，来源质量用 \(\mu\)。无维问题要求常数对所有维数、全部允许输入和全部阈值统一。

## 按本次任务选择

- **证实有限弱型下界。** 用[接收盒与平滑化余量](references/finite-receiver-box-certificate.md)证明每个接收盒都在严格水平集内。只对已核对互不相交的观察体积求和。若指定原子以小支撑光滑团块代替，保留余量并复算每个团块的质量。
- **核对真实高度带。** 用[全半径高度带](references/atomic-height-band.md)同时核对 \(\alpha<M_B^c\mu\le\beta\)。下界使用最远距离，上界使用最近距离，并按同距源全部加入后的质量检查所有半径。单个半径的平均值只能提供下界。非退化盒的界过宽时可对子盒细分。
- **检查小直径质量核。** 用[小直径来源的锐阈值](references/diameter-threshold-weak-one.md)认定每个严格见证中的质量核直径是否不超过查询半径。对这类见证，归一化上界为 1。若只知道截获比例，再按同一阈值除以该比例。
- **处理见证中的可变小团。** 用[全半径局部覆盖预算](references/all-scale-local-cover-budget.md)评估至多 \(H\) 个半径 \(\eta r\) 的小团在任一严格见证球内截获 \(\theta\) 比例质量的代价。若 \(H\ge2\) 且 \(b=\eta(2H)^{1/n}<1\)，优先试[反向配对的球内覆盖](references/opposite-pair-local-cover.md)：它以 \(nb^2\) 而非指数型近段费用计费；不满足该门槛或 \(H=1\) 时仍用原预算的相应分支。固定支撑覆盖条件可给该输入类的完整层集上界；查发散候选时也可用已知弱型比下界量化例外观察体积分数。
- **查共同辅助来源。** 用[分数刺穿预算](references/fractional-piercing-budget.md)核对同一辅助概率在各来源开球内的质量，再评估联合见证或有限列表的上界。
- **查来源球相交链。** 用[相交图局部分数刺穿](references/graph-local-piercing.md)验证图邻域的增长和各局部辅助质量。跨组只对来源并集使用不交性，允许观察区域重叠。
- **证明集中来源的条件上界。** 用[集中支撑门槛](references/concentrated-support-gate.md)检查正子测度的总质量、支撑半径和同一阈值下的临界半径。先验证完整极大水平集所需的支撑条件，再使用外域反演和二阶积分。
- **核对嵌套临界球的重叠。** 用[临界球森林](references/critical-ball-forest.md)验证相交球严格包含、半径间隔和临界质量，再计算二阶重数、填充率与密节点链深。对给定有限原子族可直接定位哪条重叠门槛需要额外证明。
- **比较不同任务的共享来源。** 保存每个观察任务原来的见证球、实际捕获质量、拟分配的固定来源及其坐标级总负载。扩大后的邻域即使分别来自不交小球，仍可能重复覆盖同一来源。在体积求和前核对[固定来源预算流程](references/source-budget-workflow.md)和[精确原子分配](references/fixed-source-budget.md)。
- **按共享标记核算邻域。** 原子可按不同份额供各球使用时，用[来源邻域包络](references/source-neighbourhood-witness-budget-r343.md)核对严格开球见证、核外分量的最小包络和第一层代表预算。
- **寻找同时严格越阈的分数标记。** 可用原子集合、半径和紧核已给定时，用[固定支持模式的原对偶](references/fixed-support-marking-lp-r344.md)核对标记余量与上界，区分一个模式的上界和全模式结论。
- **核对共享标记能覆盖多少观察体积。** 在公共云和分离私人云的构造中，用[共享来源覆盖障碍](references/shared-source-coverage-barrier-r345.md)比较可触及的同体积观察片比例及其对总弱型比的贡献。
- **按最后成功半径截断超平面投影窗。** 原子在同一超平面上且已给定底点时，用[投影窗截断](references/projected-window-truncation-r348.md)合并同距前缀并核对活跃窗、截断及切片高度。

- **比较多尺度小团簇的预算。** 已有合格见证、小团簇及其包含关系时，查[小团簇树预算](references/small-cluster-tree-budgets.md)。共享来源跨尺度重复时，查[跨尺度来源打包](references/cross-scale-source-packing.md)，按每个来源的实际质量核对总费用。

- 在同一仿射支撑上比较有限原子的捕获窗口时，用[质量窗和同心截面](references/affine-mass-window-slices.md)核对真实并集、交集以及新增截面体积。
- 给定共同半径的连续来源或全维拉普拉斯测度时，先按[变差与局部见证费用](references/local-laplacian-maximal-budget.md)独立验证正则性和严格见证半径。已有正部测度分区及局部半径上界后，用[有理费用账本](references/local-laplacian-rational-accumulator.md)累计条件费用。
- 给定多处半径窗并要用同一个 Lipschitz 场选择时，用[半径窗兼容与最大权反链](references/radius-window-lipschitz-antichain.md)核对严格边界和有限覆盖最优值。要将单场预算推及完整水平集，先查[两源透镜损失](references/single-field-lens-obstruction.md)。
- 给定有限非等权点云和阈值时，用[临界半径近邻图](references/weighted-near-neighbour-graph.md)核对分离、连通分量和森林条件。半径包围不足时保留未判定点对。
- 已有完整近邻图时，用[同尺度退化度与核心质量](references/near-neighbour-core-r317.md)核算同尺度子图和原图 K-core，保留原图的染色上界。
- 同一测度有多套厚团分解或直径见证时，用[共同底层质量的纤维并集](references/shared-thin-cluster-mass.md)核对每套分解的来源容量和共享覆盖。分解的几何条件及其误差费用另证。
- 任意半径减半的闭球与成功球相交所捕获的质量均至多是成功球的一半时，用[远源对比例](references/far-source-pair-bound-r324.md)核对给定距离比例与有序源对下界，跨尺度积分另证。
- 已给定观察点必须落入的捕获球和必须避开的排除球时，用[混合球包围证书](references/mixed-ball-envelope-r328.md)检查有理乘子、最优平方半径和低仿射维数下的锋利性。
- 要控制所有大半径上的搬运尾项时，用[无上截断搬运](references/unbounded-transport-tail-r334.md)核对给定来源对的正间隙和误差上界。
- 离开直径质量核的例外观察点若有一个原子占临界质量的比例严格超过给定阈值，用[伙伴环带和球透镜](references/atom-partner-annulus-r340.md)核对局部伙伴容量与单原子的外体积上界。
- 已有团窗族和质量加权度数上界时，用[团窗并集体积](references/clique-weighted-degree-budget.md)计算有理上界。由同尺度定向推导指数衰减时，核对该卡的严格指数门槛。
- 已有跨组分离和染色上界时，用[跨团体积界](references/cross-component-ball-budget.md)复算小原子费用与局部阈值折减。已有近邻森林时，用[模层切边证书](references/forest-witness-cut.md)逐个偏移核对完整质量与团见证保留。

## 从几何输入到新证书

- [固定归属的分数分配求解](references/finite-fixed-assignment-search.md)接受已给的原子、归属、支撑与松弛，输出供原核验器重放的精确分配。最优性和不可行性各需对应的证书。
- [自适应全半径体积夹逼](references/adaptive-height-band-volume.md)按有理接收盒细分，把无法判定的体积列为上下界之差。先核对全空间覆盖，再将计算体积用于弱型比。
- [仿射平面支撑证书](references/affine-plane-support.md)核对精确仿射维数和投影。需要按余维比例统一的界时，用下方高斯尺度运输。厚层来源另需估计。
- [球平均的单尺度热核比较](references/ball-heat-domination.md)认证给定尺度或最小尺度处的显式比较系数。热极大函数的端点估计单独处理。

在径向谱或径向观测问题中，用[Fourier–Bessel 单位频带抽样](../math-fourier-bessel-high-frequency-sampling/SKILL.md)精确核对周期观测区间的最小重叠。其用途是径向谱抽样。

## 按见证条件控制完整观察并集

- 有严格质量阈值的局部见证若包含低方差质量、或近距点对达到指定比例，用[完整合格见证并集](references/full-witness-union-budgets.md)。任一观察点可选择自己的合格见证。
- 临界距离等于查询半径时，用[凸核心与方向质量](references/critical-convex-core-and-direction.md)处理局部对数凹、中心对称小球和等权正交立方体。有指定近邻关系时，用[势函数与有向环](references/critical-neighbor-potential.md)核对凸组合的距离门槛。
- 球面概率已证各向次高斯且只研究捕获至少 \(\alpha\) 质量的见证时，用[球面大质量层集](references/spherical-large-mass-budget.md)比较全部半径和截断半径。高维极限需保留质量门槛。
- 若使用热核比较，先查[平滑球核的两步逐点损失](references/ball-smoothing-heat-comparison.md)。有同尺度小热核缺额的真实见证用[全尺度近峰并集](references/near-peak-all-scale-budget.md)。高外部质量合格点对可核对单个 dyadic 层的体积费用。

## 按来源结构和查询半径选上界

- 单个任意协方差高斯输入、法向高斯增厚或次线性余维使用[高斯协方差与全半径界](references/gaussian-covariance-maximal-budget.md)，核对具体测度类别后选相应估计。
- 各向同性分量混合用[带宽与中心位置矩](references/gaussian-mixture-centre-moments.md)比较共同参考点、相对带宽和中心矩。固定带宽测试及球壳路线先区分已证界和验收条件。

- 独立乘积且 \(r\) 至少为给定常数乘 \(\sqrt n\) 时，用[连续半径乘积界](references/product-input-radius-bounds.md)。在固定非退化同分布情形，有限比例半径区间的整个并集为 \(\Theta(n^{-1/2})\)。等权符号立方体可另查指数捕获质量门槛。
- 有正权原子坐标和查询半径上限 \(R\) 时，用[小半径捕获预算](references/small-radius-capture-bounds.md)，按实际原子质量抽样、核对交叠与局部捕获倍数。
- 已知有限混合分量、支撑球和标签条件熵，且半径有限制 \(r_0\le r\le R\) 时，用[团簇标签熵界](references/cluster-label-entropy-budget.md)。标签熵和分量支撑扩张各自计费。
- 有已证的位移耦合或逐源方向二阶矩时，用[运输与半径带比较](references/transport-radius-band.md)，同时保留球的半径变化和同一阈值下的误差。

用固定距离球面平均交叠比较形状时，先用[双球反例](references/fixed-shift-spherical-overlap.md)检查该层是否允许对称重排。

## 完整有限原子水平集

- 原子位置、质量和半径任意时，先比较[按原子数给出的近远搭档上界](references/near-far-atomic-count-bound.md)。它只需环境维数和正原子数，适合筛掉弱型比目标过高的输入族。
- 有各原子质量和支撑方向信息时，再比较[远方向并集与质量熵](references/far-direction-entropy-budget.md)给出的上界。有理原子可复核质量和仿射秩。
- 用见证半径给来源点对分层时，读[选定半径的点对尺度尾](references/selected-radius-pair-tail-and-double-window.md)。保留中心窗的费用及对角能量，比较多个窗后复算全半径层集的实际增量。
- 已使用全部来源子集的按半径降序新增区时，用[近距离质量对预算](references/close-pair-new-volume-budget.md)控制原分区中的低方差行。保留完整排序与先前覆盖。
- 给定三维的两个有理正原子，用[双原子完整超水平集](references/two-atom-strict-superlevel-volume-3d.md)直接核对开球并集与透镜相交，用有理根包围严格计算体积和弱型比。
- 若三维的两个原子质量相等，用[全间距最优化证书](references/equal-two-atom-separation-optimizer-3d.md)查归一化的唯一最优间距，并用有理区间核对最高弱型比。一般给定双原子仍用开球并集。
- 平面圆盘的端点 Sobolev 正则性用[有符号半径带局部化](../math-centered-cube-endpoint-budget/references/signed-band-localization.md)核对有限带输入、局部可积性与绝对连续梯度。适用对象是二维中心圆盘的平均。
- 实轴有理原子用[精确严格超水平集](references/exact-line-atomic-superlevel.md)枚举全部连续原子块，保留仅在端点相接的开区间孔洞，复算完整测度。
- 有坐标分离的乘积位置集，允许删点并用任意相关正权重时，查[加权删点积支撑](references/weighted-deleted-product-support.md)。固定阈值和最大原子的临界半径，分清全半径一致有界、等权盒和渐近趋 1 的不同门槛。
- 格点质量不等时，用[加权格点间距门槛](references/weighted-lattice-thresholds.md)按最大单原子临界半径归一化，判断固定间距、超临界或亚临界小质量条件。检查器给渐近假设，有限维体积仍需独立证书。
- 等权有限格点且阈值固定为单原子单位球时，用[临界近邻窗口](references/lattice-critical-window-budget.md)分离最近邻边主项和多点配置误差。保留有限间距与高维主项符号的区别。
- 给定多维原子子集，用[最小包围半径证书](references/atomic-capture-radius.md)判断其质量能否独立产生严格开球见证，区分直径门槛和多点几何。
- [直径端点体积夹逼](references/atomic-level-ratio-diameter-bounds.md)给出归一化完整水平集的上下界。对多点见证，用两端点共同邻域的质量控制半径。单点见证用容斥控制重叠。切触的开透镜精确为空。
- 原子用顶点标签给出时，先用[正交立方体支撑](references/orthogonal-cube-support.md)核对平移、旋转、尺度与 Hamming 距离。稀疏高维输入从双计数公式得到全锚点费用，高维时仅计算实际支撑锚点的局部账本。
- 只需一对球的中心交集时，用[透镜包含](references/pair-lens-container.md)核对给定半径和体积比例。重叠多时，改用接收盒细分以利用实际几何。

## 仿射支撑、稀疏坐标与正交盒

- 承载整个测度的仿射平面满足固定比例 \(k/n\le b<1\) 时，用[高斯尺度运输](references/affine-gaussian-scale-transport.md)核对解析的全半径一致界及跨尺度几何预算。一般正 Borel 测度须先证明实际集中于该平面。
- 需要有限维显式界时，用[仿射维数与全层集上界](references/atomic-affine-dimension-budget.md)计算尺度窗、方向尾与重复次数。其范围为 \(k/n<1/2\)，其中 \(k/n\le3/10\) 对应指数趋近 1 的上界。
- 多个可交叠、不同方位的低维仿射分支，或同一正交坐标系中的稀疏支撑，用[仿射分支及坐标稀疏门槛](references/affine-union-sparse-support.md)核对分支维数、分支数及逐源方向预算。
- 支撑于正交长方体的顶点时，用[正交长方体顶点预算](references/orthogonal-box-vertex-budget.md)核对任意边长与权重的统一上界。条件按仿射秩给出的工具可同时比较。

## 共点线族与球面方向

- [共点线族的谱证书](references/common-line-frame-gate.md)核对原子落在指定直线上，并用精确 Schur 递推认证方向投影之和的谱上界。对等号和不正交方向都沿同一接口核验。
- [球面边缘的偶次矩](references/spherical-marginal-even-moments.md)给出任意单位方向在指定角度的命中概率上界。将该有理上界和方向谱上界交给[球面多方向命中数](references/spherical-cap-chernoff.md)，检验指定阈值的概率预算。把计数估计用于极大函数还需要证明质量分层、半径和真实捕获之间的关系。

## 有限旋转轨道混合

- [旋转轨道的开球质量](references/axial-orbit-ball-mass.md)把固定平面上的位置差和横向球冠分开。退化半径与两点轨道精确处理边界。一般球冠按横向维数选择有理包围或精确多项式积分。 [球冠概率区间](references/spherical-cap-mass-interval.md)
- [固定查询的全半径包围](references/axial-orbit-maximal-value.md)输出归一化极大值的平方区间和见证半径。横向维数为三时，用[精确半径极值](references/exact-axial-orbit-radius.md)计算有理上确界，并区分实际取到和开球跳跃处的单侧极限。
- 给定轴向盒与横向环带时，用[接收区域体积证书](references/axial-orbit-receiver-volume.md)对整块统一核对严格水平，合计互不重叠的观察体积并获得弱型比下界。
- 横向维数为奇数时，用[固定查询的精确阈值判定](references/odd-orbit-radial-threshold.md)处理等阈值和分母不适于直接最大化的情形。对整个接收区域，可用[全半径高度上界](references/axial-orbit-receiver-upper.md)逐半径区间验证，无法判定的区域可细分。
- [自适应全空间水平集包围](references/axial-orbit-superlevel-volume.md)为有限旋转轨道混合先构造全空间外包，再按接收区域的上下证书分类子块，输出体积区间和未判定体积。

## 分块支撑与牛顿势

- 在闭支撑球已给定时，用[严格见证的点态牛顿势](references/pointwise-newton-potential-transfer.md)检验开排除球之外的查询。一个固定的分块加权测度处理不同查询和不同见证半径。
- 用[牛顿势体积预算](references/atomic-newton-volume-budget.md)合计排除球体积与外部势层集。共享的分块输入须满足每块的支撑和实际质量。
- 用户给定相对边缘宽度时，用[精确尺度搜索](references/newton-margin-scale.md)把候选尺度和证明区间交回体积检查器。尺度最优性限于给定分块和相对宽度。

## 图面上的同半径捕获

- 对有限个有理仿射函数的逐点最大值或最小值，用[共同椭球差商](references/affine-envelope-ellipsoid.md)核对每个斜率所需的半正定余量。共同矩阵允许降秩。
- 用[图面收缩证书](references/ellipsoid-graph-same-radius-transfer.md)逐项核对开球见证在同一半径下保留的来源和雅可比。给定共同矩阵时，可先[优化变换参数](references/graph-contraction-lambda.md)，再检查所选查询。若要传递连续层集的弱型界，仍需换元与底测度的密度估计。

## 证据范围

理论上界须说明覆盖的输入类及量词。研究维数发散时，有限接收盒只给定维的下界。要用条件上界排除候选族，检查覆盖数、半径比例、质量比例或重叠参数能否在整族统一。

一般弱型用 \(\alpha|\{M_B^c\mu>\alpha\}|/\mu(\mathbb R^d)\)。限制弱型只比较特征函数的相应比值。原子证书与小支撑的光滑化余量可转成有限 \(L^1\) 下界，特征函数模型另需构造。强 \(L^p\) 和离散格点球的结论须核对底空间与指数再引用。

固定 \(1<p<\infty\) 且维数趋于无穷时，用[球与高斯的强型比较](references/high-dimensional-strong-ball-comparison.md)核对球体积归一化、坐标方差和适用指数。该路线的结论是强 \(L^p\) 算子范数极限。

基线文献中，Spector–Stockdale v2 在连续中心欧式球上给出 \(O(\sqrt d\log(1+d))\) 弱型上界。应用其热极大算子路线时单列球核比较与热端点估计。 [Spector–Stockdale v2](https://arxiv.org/abs/2609.05377v2)
