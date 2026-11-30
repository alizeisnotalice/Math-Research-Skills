---
name: math-c02-completely-positive-copositive
description: 分析完全正锥和共正锥表述，核对锥对偶、有限近似及最优性证书范围。
---

> **本轮审核状态（2026-10-10）**：C02-HIER-02 的条件迁移已针对 `K=R₊ⁿ`、`f_A(x)=xᵀAx` 与乘积 Exp(1) 测度核验：支撑恰为闭正交锥、所有多项式加权积分有限，且每个坐标的每个固定移位 Carleman 级数发散。使用的非紧正性结果为 Lasserre arXiv:1009.0125v1（2010-09-01）Theorem 3.3，PDF pp.6–7；后续 v2/v3 将对应结果编号为 Theorem 3.4。无限交结论仍为标准引用结果：Berg Proposition 2.1 与 Nussbaum 的 Carleman 扩展未被独立重证。有限维 `CP=COP*` 等式由下文独立证明闭合；不主张有限阶精确性或收敛率。候选来源相关性筛查仍在进行。
> 外部文献证据由第二证据包提供，是独立数据输入，不随单个 Skill 安装。合并交接包中 `EVIDENCE_ROOT` 指向完整包根（同时含 `workspace_revised/`、`audit_current/` 与 `evidence/`）；单独安装时由调用方传入该包根，按本地[证据索引](references/handoff-evidence-index.csv)中的 `portable_path` 查找。无需全局安装，也不要把外部 PDF 当作 Skill 内文件。


# C02 · 完全正锥与共正锥

当前证据状态：**定义与锥对偶断言有条件支持；层级收敛有外部定理依赖**。本状态不表示候选来源筛查已结束。

## 输入与产出

非负变量二次模型、矩阵维数、锥表示及需要的上下界方向。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. CP 定义为有限和 `Σ_k v_kv_kᵀ`（`v_k≥0`），COP 定义为 `xᵀAx≥0` 对所有 `x≥0`；采用迹内积。CP=COP* 可由有限维锥对偶直接证明：CP 的迹 1 截面是紧集 `B={uuᵀ:u≥0,‖u‖=1}` 的凸包，因而紧；若 `X_j∈CP` 且 `X_j→X`，令 `t_j=tr X_j`，当 `t_j→0` 时 PSD 性给 `X=0∈CP`，当 `t_j→t>0` 时将 `X_j/t_j` 取迹 1 截面的收敛子列，得 `X∈CP`，故 CP 闭。迹内积下 `CP*=COP` 由定义，双极定理得 `COP*=CP**=CP`。先验证提升保留非负可实现性。
2. 不把逐项非负PSD(DNN)普遍视为CP；需要可行非负分解或适用的低维定理。
3. P-8656e750bc1e0cf5以R₊ⁿ上独立均值1指数测度构造y_α=∏α_i!及C_d={A:M_d((xᵀAx)y)⪰0}。
4. 方向为 `C₀⊇C₁⊇…⊇COP` 且 `∩_d C_d=COP`；固定 `d` 可行仅是 COP 必要条件，不能当有限阶共正证书。C02 来源 P-8656 的 PDF p.4 印作 [12, Theorem 3.2]，该紧集定理无法覆盖非紧正交锥。这里实际使用的非紧版本为 Lasserre arXiv:1009.0125v1（2010-09-01），Theorem 3.3（PDF pp.6–7）；后续 v2/v3 与 repository author copy 将对应结果编号为 Theorem 3.4。对 `K=R₊ⁿ`、`f=f_A`、`dμ=∏ᵢe^(−xᵢ)1_{xᵢ≥0}dxᵢ`、`y_α=∏ᵢαᵢ!`，闭性、连续性、`supp μ=K`、每个 `x^αf_A` 的绝对可积性和每个坐标每个固定整数移位 `s≥0` 的 Carleman 发散均已核验；`M_d(z)=M_d(f_Ay)`，故此处可引用其无限交结论。证明仍依赖未独立重证的 Berg Proposition 2.1 与 Nussbaum Carleman 扩展；不升级为独立证明。
5. 对偶C_d*是CP的嵌套内逼近，保留PSD矩像的闭包及CP=cl(∪C_d*)；不能删cl或声称任意CP矩阵有限阶可表示。
6. 写明PSD基大小binom(n+d,d)与阶数，不把渐近收敛说成速度或普遍有限终止；核验每个优化界方向与数值证书。

## 证据与失败处理

共正不是PSD，CP不是一般DNN。该来源外COP/内CP层级必须保留闭包，无通用有限层精确性或显式速率；更换底锥/测度时需重证支持与矩增长。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

## 单困难坐标的共正检验

当去掉一个坐标后的矩阵块正定时，用[单困难坐标证书](references/one-difficult-coordinate.md)核验精确最小值所需的非负矩形域、KKT 与边界输入。

## Horn 矩阵的两锥证书

给定该例的分支顺序时，用[有理两锥证书](references/horn-two-cone-spn.md)检查正交体覆盖及各分支的正半定加逐项非负分解。

## 文献复核采用的构件

- [Jordan-frame restriction to an orthant copositive cone](references/symmetric-cone-jordan-frame-restriction.md)

- [Lorentz-cone copositive facial cases](references/lorentz-copositive-facial-guard.md)
- [Ordered off-diagonal copositive matrices](references/ordered-offdiagonal-copositive-spn.md)。先用 `scripts/check_ordered_offdiagonal.py` 对给定有理矩阵逐项核验 `M_n` 的排序前提；此脚本只给出排序守卫，调用者仍须单独提供共正性证书，才可调用 Theorem 3.5 的 `COP ∩ M_n = SPN ∩ M_n` 推论。
