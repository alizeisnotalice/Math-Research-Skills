---
name: math-h01-uniform-cramer-moderate-deviations
description: 核验一致 Cramér 中偏差和三角阵尾估计，检查一致参数范围、矩条件和误差。
---

# H01 · 一致 Cramér 中偏差与三角阵

> 便携证据定位见[本Skill证据索引](references/handoff-evidence-index.csv)。读取外部文献时，将 `EVIDENCE_ROOT` 设为单独提供的数据包根目录，再按索引的 `resolved_portable_path` 定位文件。文献文件属于额外数据输入，不是本Skill目录内的必需文件。

当前证据状态：**部分可用**。Rademacher 实例、有限端点共轭和特定来源的假设范围已核；通用一致 Cramér 尾比定理未在本 Skill 中证明。Dai 等人的 H01 相邻来源 P-2a57ad2731b72cd2 已按精确 SHA 全读，但 PDF p.3 联合印出的全域耗散与全域未中心化梯度 sub-Gaussian 假设不相容；它只能提供证明架构线索，不能作为其 Theorems 2.4–2.6 的可用结论。详见[来源与阅读状态](references/provenance.md)。

## 路由边界

本 Skill 处理独立/三角阵的一致 Cramér 窗口及本目录明确列出的模型专项。若鞅分支实际需要 Fan–Grama–Liu 的相对正态尾展开，转 [H03](../math-h03-fan-grama-liu-martingale-expansion/SKILL.md) 并保留其 A1/A2、方差偏差和 \(x\) 范围；非渐近条件 Bernstein 尾界转 [I01](../math-i01-ordered-increment-conditional-bernstein/SKILL.md)。指数矩存在或一个倾斜恒等式本身不产生 Lugannani–Rice 相对误差；该条件独立、缩小阈值路线见 [H02](../math-h02-exponential-tilting-saddlepoint/SKILL.md)。完整选择表在[偏差体制路由](../probability-concentration-chaining/references/deviation-regime-routing.md)。

超临界 Galton--Watson 的 Lotka--Nagaev 估计量属于单独的随机样本量模型。先用[有限 offspring-law 门](scripts/check_lotka_nagaev_model.py)核验 \(p_0=0\)、\(m>1\)、非零方差和有限支撑时的 (2.2) 入口，再读[模型范围](references/lotka-nagaev-gw-moderate-deviation.md)。它只给所列定理的模型假设入口和条件归一化，不把有限数据的核验写成有限样本尾概率界。

## 输入与产出

三角阵或独立和、中心化与方差标准化、对数矩母函数及目标偏差区间。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 按模型选择结论

- 独立和或独立三角阵按已知 Cramér 定理逐行核对矩条件与方差。
- 鞅差阵使用 Fan–Grama–Liu 的条件 Bernstein 与预测二次变差接口。按所引 Theorem 2.1 或 2.2 检查半径与误差参数。在归一化和的相应推论中，比例趋一用 \(x=o(n^{1/6})\) 及该推论的其余条件，较宽的 \(o(\sqrt n)\) 窗只给相应对数尾比控制。
- 对有限支撑的超临界 Galton--Watson offspring law，先确认 \(p_0=0\)，\(m>1\) 和 \(v^2>0\)。若 \(\lvert X-m\rvert\le B\)，文献的条件 (2.2) 可取 \(c=B\)。这只打开加权 Lotka--Nagaev 标准化 \(H_{n_0,n}\) 的模型入口，定理中的 \(n\to\infty\)、\(x\) 窗和隐含常数仍须逐案保留。
- 临界 Curie–Weiss 用四次型目标。命中时间按轨迹对数 MDP 使用。BPRE 的一致性只覆盖对应定理规定的历史起点 \(n_0\)。

## 执行步骤

1. 逐行核验独立性、中心化、总方差归一化和统一 Cramér 指数矩条件；对三角阵记录所有界对行号/样本量的一致性。
2. 写出累计对数矩母函数 K_n(θ)，检查定义域、可微性和 K_n''(θ)>0；通过 K_n'(θ)=x 解倾斜参数，并限定目标偏差区间。
3. 按所引用定理的精确误差条件核对 moderate-deviation 范围、Lyapunov/最大单项控制及偏差下界；不可把固定偏差的大偏差结论直接延伸到随 n 变化的偏差。
4. 分别报告指数率、相对误差和一致性范围；若只有指数率，不能写成带精确前因子的等价式。
5. 若引用P-650b110a482de2b2 Theorem1.4，只能在经典±1 Curie–Weiss Gibbs模型β=1,h=0下取W_n=S_n/n^(3/4)，尾事件W_n>x、x∈[0,n^(1/12)]，比较四次指数密度p₁(t)=exp(−t⁴/12)的分布F。保留p₂=(t²/2−t⁶/30)p₁及G(x)=尾积分p₂/尾积分p₁−全积分p₂/全积分p₁：相对尾误差扣1+G(x)/√n后，原文界为C(x¹²+n^(1/3))/n。不可改成标准正态Φ或√n尺度；常数C与足够大n未数值化。
6. 若用He P-318df19635ebf8e5命中时间Theorem1.4，只在iid、μ>0、σ²>0、全实mgf且sup(−Λ)<∞、某v>1的Eexp(θ|X|^v)<∞下，固定0<r<μ,t>0和sqrt(n)<<a_n<<n，报告(n/a_n²)logP((n/a_n)(τr^n−r/μ)>t或<−t)→−μ³t²/(2σ²r)。其输出是对数MDP，不给Φ尾比或前因子；[0,1]无命中事件与路径扩展须先解决。

操作步骤与来源定理的逐项证据、证明状态及未覆盖接口见[H–I 操作证据与共享审计文件定位说明](references/portable-audit-access.md)。

## 证据与失败处理

有限维逐点收敛不推出对行号一致；缺少统一指数矩、凸性或变偏差范围时不能声称一致 Cramér 展开。 新邻近源P-5f8081d7cee04454只计算Rademacher ℓ¹级数的Cramér共轭，不给normal相对尾展开；有限m非零系数的支持端点共轭是m log2，零系数向量在α=0共轭为0，不能沿用原文“开区间外全为∞”。导数像与共轭有效域必须区分。 临界Curie–Weiss各spin相关；其quartic目标只在x=o(n^(1/12))自动给趋零相对误差，最大允许边界不自动趋零。原证明p₂大x单调方向和p₁/尾积分=Θ(1)字面错误；已检查局部修补保留格点网格项n^(-3/4)(1+x³)，可吸收到n^(-2/3)+x¹²/n，但不认证全uniform proof或近临界/其他spin模型。 He命中源的Exp/Poisson例子不满足所写假设，图前−log与负值图不一致；Λ*所有斜率必有有限唯一max也错，可用a=0导数修唯一零率，不依赖端点attainment。Hu–Lee/Schuette外引未独立核全。 已局部核quartic hazard：p₁(x)/∫_x∞p₁~x³/3，p₂(x)/∫_x∞p₁~−x⁹/90；p₂在充分大x时由负值增向0。网格预算须用这些正确量级，局部代数不认证整体uniform证明。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

For finite model-specific ledgers, use [the Milstein trajectory and bracket skill](../probability-sde-discretization-deviations/SKILL.md) or [the two-sample Studentized U-statistic skill](../probability-two-sample-u-statistics/SKILL.md). These validate concrete normalization or kernel premises before applying the source deviation theorem.
