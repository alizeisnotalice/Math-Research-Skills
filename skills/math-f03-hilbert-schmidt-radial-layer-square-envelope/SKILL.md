---
name: math-f03-hilbert-schmidt-radial-layer-square-envelope
description: 审查 Hilbert–Schmidt 径向层叠与平方包络，检查层间求和和核的适用条件。
---

> **生产修订（2026-10-07）**：当前断言与证据等级记录位于 `audit_current/f/production_audit_20261007.md`（包内路径）；独立安装时按[包级审计访问说明](references/portable-audit-access.md)解析。此前交接状态和追加修订历史位于 `audit_current/f/history/pre-audit-20261007/`。示例运行只检验具体输入，不作为一般定理证明。

来源索引路径及便携解析方式见[来源访问说明](references/source-access.md)；解析器会校验单项来源 SHA，不能替代阅读与数学核验。


# F03 · HS 径向层叠与平方包络

当前断言与等级以原子账本为准；本条 Skill 不因某一基础引理通过就整体标记为已验收。

## 输入与产出

测度空间、径向分层、核/算子 Kⱼ、Hilbert–Schmidt 范数约定和项目 HS 接口或平方包络公式。

产出应包含适用性判断、使用的假设、数学步骤、证书或界的方向、常数依赖，以及尚未解决的缺口。

## 执行步骤

1. 在σ有限测度空间的实际Hilbert输入/输出空间核验可测核K_j及双积分|K_j|²<∞，确认产品测度/积分算子可按通常Fubini定义；这是HS范数平方，不是径向sup的自动控制。
2. 对有限HS块族，平方和公式含 `2 Re Σ_{i<j}⟨K_i,K_j⟩HS`。范数平方恰等于各块平方和，当且仅当总实交叉项和为0。两块时只要求交叉内积实部为0（复Hilbert空间里可有非零纯虚交叉内积）；实Hilbert空间两块时这等价于正交。三块及以上时非零交叉项可相消，故两两正交是充分条件但一般不必要，例如实向量(1,0)、(−1,1)、(0,1)的三个交叉项为−1、0、1。重叠同一块给出严格差异。径向变量换元保留Jacobian与频率局部化尺度。
3. 仅在核验了对应算子与假设的专题任务中使用 [arXiv:2609.30726v1](https://arxiv.org/abs/2609.30726v1) 的 Lemma 2.1（第 9–11 页）或径向 Schrödinger Theorem 4.1（第 19 页）。作为相邻的 Bessel–Schatten 构件，归一化Bessel族的合成T有||T||²=C_B，Γ=TΛT*给||Γ||Sβ≤C_B^{1−1/β}||λ||ℓβ。
4. 其Lemma2.1通过Schatten对偶将A_V的Sβ′界与系统平方函数L^p_tL^q_x界互换，限1<p,q<∞、1≤β<∞及可定义的二次型；引用的对偶/插值依赖单列。
5. Theorem4.1限d≥2、径向频率截断P_N及q*=(2d+1)/(2d−1)：||A^rad_{V,N}||S_(2d+1)≲N^{−2(d−1)/(2d+1)}||V||L^((2d+1)/2)，隐常数可依赖d和截断，不是维数一致HS界。
6. 作者证明骨架为球面平均→Hankel核局部/±振荡拆分→一维Schatten核/循环迹及加权多线性分数积分→尺度恢复；必要β范围和未解决sharpness按卡保留。
7. 对已明确的 `U(H)` 最高权 `ν`、随机 `r`-平面和槽位预算 `N≥|ν|`，可运行 `tools/random_plane_weyl_retention.py`。它以有理数计算第9页随机平面论证中出现的 Weyl 相对迹因子
   `dim U(H-r)[ν_{r+1},…,ν_H] / dim U(H)[ν]`，并核验该具体数据是否不少于 `(N+H)^(−rH)`。这是一个局部的有限维证书；它不构造论文的张量 test `T_A`，不推出 Lemma 4.2 的算子不等式，也不推出 regular-trace smoothing。
8. 项目HS平方包络仍缺具体核、层、size及逐点支配；此径向Strichartz定理不能替代中心立方体全尺度上确界。
9. 对坐标 sweep 的有限交替放置核，只有在**每个**真子集项（而非每种 \(|A|\) 只核对一个）已经另行核实可经其 “|A| 放置” 表示分解时，才可调用 [交替放置投影门](references/openai-alternating-placement-projection-gate.md)。若自由槽位为 \(M\)、追踪数为 \(k\)、投影分拆满足 \(\lambda_1=M-k\)，则每个 \(|A|<k\) 项的放置支撑阈值 \(M-|A|\) 严格高于 \(\lambda_1\)，因而被该中心正交投影消去；列情形仅在符号扭转后以 \(\lambda'_1=M-k\) 使用。脚本 \`tools/alternating_placement_projection_gate.py\` 只认证这些整数阈值和真子集完备性，且要求显式声明已经逐项核实该分解前提；它不认证分解本身、可行轨迹、Schatten 矩估计或解析转移。

## 证据与失败处理

HS、Schatten_(2d+1)、平方函数与径向最大值为不同对象；源常数依赖d，频率N幂次显式。私人HS定义缺失及层间交叉项未证时只保留有限HS核构件。

引用定理前按 [来源与阅读状态](references/provenance.md) 定位版本和证据。只有预印本支持的陈述须核对实际依赖的结论、证明步骤和假设。来源或适用范围未核实时，保留已独立推导的部分，并将相应陈述留作研究线索。
需要完整步骤时读 [方法说明](references/method.md)。只有当前请求明确涉及对应的中心立方体研究任务时，才使用 [历史课题接口](references/cube-interface.md)，并先复核当前问题与该接口的假设。
遇到定义缺失、条件不满足或来源未核验，指出具体缺项，保留可证明的弱结论。不得将迁移推断写成原文定理。
依赖表提供方法路线，不表示所有工具之间存在无条件定理蕴含。

用 [适用案例](examples/positive.md) 与 [条件缺失案例](examples/negative.md) 检查适用边界。

## OpenAI 原稿中的方法

- [Random-subspace trace reference](references/wave4-probability-b-random-subspace.md)

- [Exact random-plane Weyl-retention certificate](references/random-plane-weyl-retention.md)

- [Four-row permanent tensor interface](references/openai-four-row-permanent.md)
- [Coordinate-sweep finite interfaces](references/openai-sweep-representation-interfaces.md)

- [Exact alternating-placement projection gate](references/openai-alternating-placement-projection-gate.md)

- [Safe Hilbert--Schmidt power bound for a nonnormal sweep](references/openai-nonnormal-sweep-power.md)
