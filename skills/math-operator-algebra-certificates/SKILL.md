---
name: math-operator-algebra-certificates
description: 核验算子代数中的幺正压缩修复、平移卷积核、谱相位迹、自伴谱编码及 C* 截断转运。按已给投影、严格谱隙、迹或比较见证选择。
---

# 算子代数中的极分解、谱计算与条件转移

先固定已给数据和目标结论，再读取相应证明及算例。

- [近固定子空间的极分解修复](references/block-polar-repair.md)。对给定幺正算子与正交投影，验证压缩可逆性和扰动的范数范围。
- [平移交换子的有限核比较](references/translation-commutant-distance.md)。根据给出的行列界检查有限卷积核的平方和。
- [谱相位迹的乘积次可加性](references/spectral-phase.md)。保留有限迹、Borel 支和单位点的分支约定。
- [自伴生成元与交换投影的谱编码](references/spectral-encoding-contract.md)。按严格谱隙检查块恢复，或在已给定的交换投影族上使用三进制编码。
- [遗传 C* 子代数的谱截断转运](references/hereditary-cutdown-transport.md)。输入严格截断阈值和已验证的 Cuntz 比较见证。
- [投影的极分解公共角转运](references/projection-polar-corner-transport.md)。对给定有理正交投影和严格平方间隙证书，验证其极分解在有限维中将一个角转运到另一个角。
- [有限强纯无限三项见证](references/finite-strong-pure-infiniteness-witness.md)。对已给的有理实正半定矩阵及系数，用精确半正定余量同时认证两个对角压缩和一个混合项的严格误差界；不从有限证书推断一般 C* 代数的纯无限性。

## OpenAI 原稿中的方法

- [Conditional finite group and algebra interfaces](references/openai-finite-group-algebra-wave4-spectral-1.md)
- [Kirchberg--Rordam character criterion](references/openai-wave4-geoa2-kirchberg-rordam.md)
- [OpenAI operator, field, and free-entropy certificates (Wave 4 geometry-a-1)](references/openai-wave4-geometry-a1-operator.md)
- [Scoped OpenAI quantum and QAC0 interfaces (wave4 spectral-3)](references/openai-wave4-spectral3-quantum.md)
- [Rational Satake-orbit decomposition bookkeeping](references/rational-satake-orbit-decomposition-arithmetic-1.md)
- [Wave 4 algebra-1: two-generator invariant-measure obstruction](references/wave4-algebra-1-invariant-measure.md)
- [Group-ring idempotent shear determinant ledger](references/wave4-combinatorics2-group-ring-determinant-shear.md)
- [Exact trivial-group block-shear specialization](references/wave4-combinatorics2-group-ring-determinant-shear.md).  Use `scripts/check_group_ring_shear.py` when a rational orthogonal projection and lifted modular factorization are supplied; it proves only the finite matrix specialization, not the group-ring or Fuglede--Kadison conclusion.

- [Finite compression and perturbation certificates from OpenAI operator-algebra sources](references/finite-compression-and-stability.md)
- [Finite spectral block, character, and wedge interfaces](references/openai-finite-spectral-blocks-2026.md)
- [Exact finite integer-spectrum Chebyshev/root filters](references/openai-finite-integer-spectral-filters-wave19.md).  Given a declared finite diagonal integer-count spectrum, use `scripts/check_integer_spectral_filter_certificate.py` to check only the rational root/Chebyshev algebra and the resulting diagonal spectral action.
- [Order-six cubic Hadamard phase cancellation](references/openai-finite-spectral-blocks-2026.md).  For a supplied dephased 6-by-6 cube-root phase matrix, run `scripts/check_order_six_cubic_hadamard.py`; it exactly checks the row/column difference cancellations for both the matrix and its entrywise square, and reports specified balanced character sums.  It is a finite input certificate, not an equivalence-classification proof.
- [Spin-one coupled purity update](references/openai-finite-spectral-blocks-2026.md#spin-one-coupled-purity-update). Given four rational defects, run `scripts/check_purity_coupled_update.py` to verify the ordered update in Lemma 4.2.
- [One-mode fermionic loss channel](references/openai-finite-spectral-blocks-2026.md#one-mode-fermionic-loss-channel). Given rational survival and loss amplitudes, run `scripts/check_fermionic_loss_channel.py` to verify trace preservation and the exact dual multipliers of one CAR mode.
- [BFSS transverse oscillator cutoff](references/openai-bfss-transverse-oscillator-cutoff.md).  Given a declared Spin(9) second weight, a finite fermion-weight cap, an excluded oscillator level, and positive rational radial frequency, run `scripts/check_bfss_transverse_cutoff.py`; it verifies only the strict finite weight gate and its exact 16-dimensional oscillator lower energy.
- [Boundary-colouring magnetization tail ledger](references/boundary-colouring-magnetization-tail.md). Given a finite box's boundary-site count, slot multiplicity, inverse temperature, pin-failure probability, and supplied conditional magnetization lower bound, run `scripts/check_boundary_magnetization_tail.py`. It checks the finite Jensen and conditioning arithmetic behind Lemma 8.1, while loop representation and uniform pin estimates remain caller-certified.
- [Ordinary Lie lattice fiber](references/ordinary-lie-lattice-fiber.md)
- [Projective covariance for a quantized loop-space operator](references/projective-virasoro-covariance.md)
- [Rank expansion, determinant normalization, and finite paving certificates](references/rank-determinant-and-paving.md)
- [Trace-cone alignment and approximate-intertwining reference](references/trace-cone-intertwining.md)
- [Trace, rank, and finite partition interfaces from OpenAI operator-algebra sources](references/trace-rank-and-absorption.md)
- [Finite positive Virasoro coefficient rule](references/virasoro-coefficient-rule.md)
- [Finite Virasoro loop-mode relations](references/openai-virasoro-finite-mode-relations.md).  Given an exact finite paired state space and selected Laurent modes, run `scripts/check_virasoro_mode_relations.py` to verify the \(\mu,R\) adjoint/commutator assumptions and the finite Witt actions.  This precedes, but does not perform, the sources' quantization or constraint proof.

- [Finite Heisenberg matrix-unit sector](references/openai-direct-wave-2.md)
- [Finite symmetry, Fock, CP, and loop-trace components](references/openai-finite-symmetry-fock-cp-2026.md)

## 文献复核采用的构件

- [Identity-corner commutator assembly](references/identity-corner-commutator.md)

- [Hua–Bellman counterexample: verified scope](references/hua-counterexample-source.md)
- [WYD p=2/3 boundary obstruction: verified scope](references/wyd-boundary-obstruction-source.md)

- [Decomposable-curvature Schur-form source contract](references/sra-decomposable-schur-forms.md)
- [Kubo--Mori scalar-curvature source contract](references/sra-kubo-mori-concavity.md)
- [Tsallis S-divergence metric source contract](references/sra-tsallis-s-divergence.md)

- [Finite-rank inertia count by a Schur complement](references/recent07-inertia-count.md)

## 斜 Hadamard 有限矩阵族

给定构造层数时，用[斜 Hadamard 递推](references/skew-hadamard-source.md)精确核对斜对称、正交乘积及零对角 Hermitian 归一化。最优铺分与全域交换子界需要另有论证。
