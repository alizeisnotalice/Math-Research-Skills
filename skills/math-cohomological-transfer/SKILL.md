---
name: math-cohomological-transfer
description: 核验链复形权截断、Mayer–Vietoris 条件、图状神经上链延拓以及已给代数或谱数据上的局部化与张量消失。
---

# 同调与上同调的局部转移

先固定已给数据和目标结论，再读取相应证明及算例。

- [约化 cobar 的权与稀疏屏障](references/normalized-cobar-screen.md)。对给定权数据运行 `scripts/check_normalized_cobar_budget.py`，核对归一化、内部权支撑和相邻次数的加性比较。
- [Mayer–Vietoris 与同调类存活](references/mayer-vietoris-survival.md)。给定有限覆盖，分别核对包含映射在约化同调上的零条件。
- [图状神经上的一维上链延拓](references/graph-nerve-extension.md)。给定相对覆盖及图状神经，检查子图包含、重数和零延拓。
- [特征二的 primitive 平方根](references/polynomial-hopf-square-roots.md)。对有限给定的连通分次多项式 Hopf 展示，运行 `scripts/check_polynomial_hopf_square_root.py`，精确核对生成元余乘法的余单位、分次和余结合性，以及给定可分解 primitive 的平方根仍为 primitive；不核验 Steenrod 作用、空间实现或稳定 Hurewicz 结论。
- [球谱映射的条件局部化](references/completion-factorization.md)。先验证正高度 Morava-K 局部性，再使用给定的完备化和局部化普遍性质。
- [连续张量的逐素纤维消失](references/successive-tensor-vanishing.md)。给定 Noetherian 基环、相干性和逐素纤维条件，再核对有限阶段为零的推导。
- [截断幂级数局部环上的连续张量零化](references/truncated-local-tensor-vanishing.md)。对 \(\mathbb Q[\varepsilon]/(\varepsilon^N)\) 上显式的标量乘法序列，运行 `scripts/certify_truncated_local_tensor_vanishing.py`，精确核对每个因子在唯一剩余域上为零，并找出从指定位置开始的首个零连续乘积。它只是逐素纤维消失转移的一个有限 Artinian 特例。
- [有限逆系统投影](references/enomoto-inverse-system-projection.md)。对有理矩阵给出的有限向量空间逆链，精确计算逆极限和每个投影的秩。它只核验有限截面，不能把每个有限截面的结果当作无限逆系统的嵌入证书。
- [Hodge 张量的精确限制](references/hodge-tensor-exact-restriction-wave17.md)。给定有理极化、包含、Hodge 收缩和环境自同态的有限矩阵，精确核验 Kuga--Satake 的张量限制式；不判定输入是否真为 Hodge 映射或代数对应。
- [CM 四因子与行列式的全共轭平衡](references/openai-cm-balance-switch-wave24.md)。对给定 CM 嵌入、复共轭和符号函数，运行 `scripts/check_cm_balance_switch.py` 核验四因子切换或每个标量共轭处的行列式平衡。它保留 CM 供给、pair tensor、表示论和代数对应为调用方前提。
- [Coordinate-root character support and Gale ranks](references/gale-character-support-ranks.md)。给定根阶、有限角色、完全交维数和环境坐标数，精确核验角色支撑、\(\binom{s-2}{d}\) 秩、投影后的 Gale 对偶维数；仅在满支撑时记录来源给出的完美配对秩。
- [有限链转移证书](references/wave19-finite-chain-certificates.md)。对已给的有限基链/上链数据，精确核验有理 Mayer--Vietoris 覆盖、\(\mathbb F_2\) cocycle--coboundary 消失或标记边界基的链映射；不从有限证书推出稳定、无限或几何结论。
- [有限 \(p\)-群的最短循环商链](references/cyclic-pgroup-subnormal-chain-wave27.md)。对显式乘法表和嵌入子群，运行 `scripts/check_finite_pgroup_cyclic_chain.py`，穷举有限子群、逐段核验正规性与循环商，给出最短链及对应有限群输入上的色性损失数。它推广旧的加法阿贝尔群算例，不构造谱或计算 Morava K-同调。

## OpenAI 原稿中的方法

- [Albanese-maximal group-extension obstruction](references/openai-final-wave7.md)

- [Nearby-cycle specialization detection](references/nearby-cycle-specialization-detection-arithmetic-1.md)
- [Scoped transfer patterns from OpenAI arithmetic-2 sources](references/openai-arithmetic-2.md)
- [Unitary fixed-space incidence interface](references/openai-group-unitary-incidence-wave4-spectral2.md)
- [Boundary-only disk-embedding obstruction](references/openai-wave4-geoa2-boundary-disc.md)
- [Cosmetic-surgery chain interface](references/openai-wave4-geoa2-cosmetic-surgery.md)
- [Cyclic length and chromatic fixed-point loss](references/openai-wave4-geoa2-cyclic-chromatic.md)
- [Filtered products and torus compression](references/openai-wave4-geoa2-filtered-products.md)
- [Elementary expansion for coherator models](references/openai-wave4-geoa2-grothendieck-expansion.md)
- [Hilbert--Smith p-adic exclusion interface](references/openai-wave4-geoa2-hilbert-smith.md)
- [Prime-three Kervaire spectral-sequence interface](references/openai-wave4-geoa2-kervaire-three.md)
- [K(n)-local finite-generation interface](references/openai-wave4-geoa2-kn-local.md)
- [Marked tensor disk-embedding obstruction](references/openai-wave4-geoa2-marked-tensor-disc.md)
- [Maximal coarse-assembly kernel interface](references/openai-wave4-geoa2-maximal-coarse.md)
- [Marked PD4 chamber obstruction](references/openai-wave4-geoa2-pd4-marked-chamber.md)
- [Varying-prime Smith--Toda interface](references/openai-wave4-geoa2-smith-toda.md)
- [OpenAI assembly and Hochschild averaging references (Wave 4 geometry-a-1)](references/openai-wave4-geometry-a1-cohomology.md)
- [Coset-complex stabilizer and intersection ledger](references/wave4-combinatorics2-coset-complex-stabilizers.md)
- [Chosen-inverse fracture attachment signs](references/wave4-geoa3-fracture-filtration.md)
- [Ordered K-local cofiber filtration](references/wave4-geoa3-k-local-filtration.md)
- [Finite solid descent window for compact p-adic analytic groups](references/wave4-geoa3-solid-descent-window.md)
- [Subdivided attachment comparison in strict higher categories](references/wave4-geoa3-thomason-attachments.md)

- [Mod-p Milnor K reconstruction interfaces](references/milnor-k-characteristic-reconstruction.md)
