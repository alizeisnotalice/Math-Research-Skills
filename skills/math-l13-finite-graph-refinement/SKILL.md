---
name: math-l13-finite-graph-refinement
description: 复核显式有限图的 Weisfeiler--Leman 元组颜色与 F2 同态奇偶提升，或以有理坐标精确审计有限距离类、分离多项式、给定半径着色及圆对关联。
---

# L13 · 有限图的元组颜色与奇偶提升

选择一个明确的更新约定并在比较的两个图上保持相同。用[元组颜色和奇偶同态](references/wl-and-parity.md)核对共同颜色字典、稳定性和固定投影上的提升纤维。按图阶截断过大的输入维数。

若一个有限二部模板的色细化已在每一侧离散，且需要把指定类型映射压过全部允许的非单射映射，读[颜色固定与有限核抽样](references/finite-kernel-pinning.md)。其中的分数核到简单图传递只在已有严格核密度缺口时使用，并显式支付顶点碰撞项。

本入口适用于给定的两个图，或给定同态上的计数证书。识别一个图所需的最小维数及任何一般求解器的时间下界有另外的量词和模型。

## OpenAI 原稿中的方法

- [Finite unit-distance constraints to plane coloring](references/wave4-combinatorics-1-plane-coloring-compactness.md)
- [Distance-set separator ledger](references/wave4-combinatorics2-distance-separators.md)
- [Large distance-class fibre preprocessing](references/wave4-combinatorics2-pinned-distance-fibers.md)
- [Unit-circle cutting and balanced rectangle ledger](references/wave4-combinatorics2-unit-circle-cutting.md)
- [Exact finite distance-pattern audit](references/openai-finite-distance-pattern-audit.md)

- [Projector metric and support-complex reduction](references/openai-borsuk-projector-obstruction.md)
- [Finite matching cancellation for chromatic quasisymmetry](references/openai-chromatic-qsf-matching-cancellation.md)
- [Signed cycle intersections in a normalized drawing](references/openai-crossing-signed-cycle-intersection.md)
- [Canonical weighted path-forest enumeration](references/openai-cycle-clique-pattern-enumeration.md)
- [Exact degeneracy splitting](references/openai-degeneracy-splitting.md)
- [Connected-matchings to clique-minor bookkeeping](references/openai-hadwiger-connected-matching.md)
- [Constrained list-coloring induction interface](references/openai-list-coloring-constrained-induction.md)
- [Paired states and planar forest extraction](references/openai-paired-states-planar-forest.md)
- [Augmented matching and rank-factorization route](references/openai-seymour-augmented-matching.md)

- [MUB6 finite terminal graph checks](references/openai-mub6-terminal-search-2026.md)

## 文献复核采用的构件

- [Finite individualization--refinement canonical-form contract](references/active-01-individualization-refinement-canonical.md)

For a supplied finite rational point configuration, use
`scripts/audit_distance_configuration.py` to calculate squared-distance classes,
the Lemma 3.1 separator table, a finite unit-distance coloring check, and the
two pair-incidence counts for supplied circles.  Its output is an exact finite
certificate only: it neither constructs an algebraic realization nor transfers
a coloring, cutting, or asymptotic distance estimate to an unrestricted plane.
