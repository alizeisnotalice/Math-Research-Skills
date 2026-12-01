---
name: math-l17-filtered-linear-algebra-certificates
description: 精确核验有限维空间的首项基、共同降算子过滤以及整系数对称矩阵的 Krylov 列秩；不把有限样例或几何预印本主定理当作一般证明。
---

# L17 · 首项基与共同降算子证书

用于两类**有限代数**步骤：(i) 从有限维函数/多项式空间抽取首项指数；(ii) 用同一对升降算子比较两个有限过滤。它不证明 Seshadri、P=W 或任何几何主定理，也不替代对函数空间、Cohomology 或预印本中几何输入的核验。

## 固定来源与边界

- OpenAI, *Maximal Multipoint Seshadri Constants in Higher Dimensions*, version `openai/math@3344da59991ed94f9ba711217b29c1d760badfa6`, `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf`, SHA-256 `dc7a580f2b1d6cf6b62646bbee59e3b6a9f69628c0a23c9bff0452b6a2199997`, p. 5, Lemma 2.2.
- OpenAI, *P=W in composite rank for fixed determinant*, same pinned commit, `preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026.pdf`, SHA-256 `52c828f91521d93c3fe4dab01c3c1d8bdaa580c1470834711c6d97f1d73c1193`, pp. 8–9, Proposition 2.4.

两份来源在本技能中只提供问题动机。下述有限代数结论已按定义重推；来源的几何主结论、外部引用和更大证明链仍是“来源声称/待核”。

## A. 首项基：可认证的部分

令 `K` 为域，`W` 是 `K{x_1,...,x_q}` 的有限维子空间。必须固定一个**全序、良序且对加法相容**的单项式序；`ν(f)` 表示非零 `f` 的最小指数。则：

1. 消元地选取 `f_1,...,f_d`：先选 `W` 中最小可达首项并把该项系数归一，再取该系数泛函的核继续。每一步维数恰减一，所以 `d=dim W` 后停止。
2. 选出的首项严格递增。任一非零线性组合由首个非零系数的 `f_i` 决定首项，故 `ν(W\{0})` 恰为这 `d` 个指数，特别地其基数是 `dim W`。
3. 对非零 `f,g`，加法相容性使除首项对以外的乘积指数严格大于 `ν(f)+ν(g)`；该指数的系数为两个非零首项系数之积。因此 `ν(fg)=ν(f)+ν(g)`。

这也给出有标签乘法空间的安全接口：若 `W_{k,γ}W_{ℓ,η}⊆W_{k+ℓ,γ+η}`，逐标签抽取首项后只能断言首项单项式空间的乘法闭包。不得由此断言 jet-surjectivity、退化平坦性或任何 Seshadri 常数结论。

### 首项门槛

- 仅有浮点系数、未说明的 tie-break、非良序（例如任意 Laurent 支撑）或未知的被截断尾项时，不能出具首项证书。
- 对解析幂级数，有限截断只有在已证明没有遗漏的更小项时才可作证书；否则它只是探索。
- 乘积式还要求系数环无零因子。有限精确多项式可直接检查；一般收敛幂级数须说明其所在整环。

## B. 共同降算子：可认证的部分

令 `H` 是特征零域上的有限维空间，`F_•,G_•` 是有限、穷尽、分离的递增整数过滤。若 `e,f∈End(H)` 对任一 `A∈{F,G}` 满足

```text
e(A_k) ⊆ A_{k+2},       f(A_k) ⊆ A_{k-2},
E^i : Gr^A_{r-i} H → Gr^A_{r+i} H  是所有 i≥0 的同构,
[[f,e],e] = -2e,        [u,v]=uv-vu,
```

其中两份 associated graded 的 Lefschetz 中心同为 `r`，则 `F_k=G_k`。

重推要点如下。对任一 `Gr^A H` 的 primitive string，定义标准降算子 `F₀(E^jv)=j(ℓ-j+1)E^{j-1}v`。它满足 `[[F₀,E],E]=-2E`。在 `End(Gr^A H)` 的有限维 `sl₂` 模中，`(ad E)^2` 在 weight `-2` 部分单射；所以关系强制 `Gr^A(f)=F₀`。因而 `h=[e,f]` 保持两过滤，且在 `Gr^A_k` 上为标量 `k-r`。从

```text
(h-(k-r)) A_k ⊆ A_{k-1}
```

连乘得到以互异根分裂的湮灭多项式，故 `h` 半单并且

```text
A_k = ⨁_{j≤k} ker(h-(j-r)).
```

右端与 `A` 无关，得到比较结论。额外分次被 `e,f` 以 `+2,-2` 保持时，该等式逐分次成立。

### 共同降算子门槛

- 必须实际检查两份过滤的升/降包含、两份 associated graded 的全部 Lefschetz 同构、相同整数中心和完整交换子式；只看到一个 Lefschetz 算子不足以比较过滤。
- 有限维、特征零和穷尽/分离不可省略。无穷维完备化、近似过滤或只在部分次数已知的 Lefschetz 资料只能给条件性路线。
- 交换子方向容易出错：本技能使用 `h=[e,f]`，因而来源中写作 `[[f,e],e]=-2e`。若采用别的括号约定，先逐项换算。

## 有限精确检查

运行：

```sh
python3 scripts/check_finite_instances.py
```

脚本只用 `Fraction`，实际执行：一个精确首项 RREF/乘积实例；一个三维 `sl₂` string 上的两过滤、Lefschetz 映射和交换子检查；并确认故意破坏的降算子被拒绝。它是实现与门槛的有限证据，不是上述一般证明，也不是外部问题的证书。

用于新的有限实例时，交付精确系数、全序单项式表，或 `e,f` 矩阵和每个过滤子空间的一组精确基；逐项报告上述门槛的通过/失败。若任一门槛失败，只保留已检查的首项/RREF 或矩阵恒等式，不输出过滤相等结论。

## C. 成对交空间与三角矩阵枢轴

对有指定配对的有限子空间族，或按对角线逐项确定的三角矩阵，读[交空间和枢轴证书](references/intersection-rank-certificates.md)。该参考分别给出行列式消失阶数的交空间界，和有限块秩差定义的局部匹配。两种证书都要求精确域上线性代数，不能据此替代几何交数或无限矩阵算子的全局结论。

**Finite-field affine-line pairing (OpenAI 2026, Lemma 2.2; Proposition 2.3 bridge).** For a supplied `GF(2^r)` polynomial of total degree at most `q-2`, use `scripts/check_affine_line_sums.py` to validate the representation and enumerate all affine lines, obtaining exact zero line and full-space sums. In the characteristic-two hole-pairing route, apply this only after independently validating the low-degree interpolation basis and deletion/incidence hypotheses; it does not certify the global group-algebra construction.

## 双次数多项式的降算算子

给定变量组、双次数及可选有理系数时，用[Foulkes–Howe 降算证书](references/foulkes-howe-lowering.md)构造稀疏算子矩阵并核对精确秩。

## 表示论中的有限门槛

两个只作输入审计的构件分别对应已引用的 OpenAI 原稿。对于六次 Foulkes 的六维
gap vector，用 `scripts/check_foulkes_gap_closure.py` 检查非负性、`6 | w` 和调用方
已经提供的正 seed，再输出 Lemma 2.2 的条件性平移结论；它不计算 plethysm multiplicity。
对于特征二三角代数中的有限 `delta^a` 矩阵前缀，用
`scripts/check_ar_triangular_profile_f2.py` 检查 `delta^0` 满射且核非零，以及每个
**已提供**正次数的可逆性。后者绝不替代 Proposition 3.1 所需的所有正次数、稳定范畴
构造或双边投射性，因此不能从有限前缀宣布 Ext 消失。

## 有限平凡扩张的对称性

给定有限维有理代数的结构常数时，用
`scripts/check_trivial_extension_symmetry.py` 构造 \(R\ltimes DR\)，并精确检查
单位、结合律和 Frobenius 配对。输入需要给出完整的单位代数乘法表，输出只认证这
一有限代数层。它不构造 Proposition 3.2 所需的 totally acyclic complex，也不推出
Ext 消失或 Tachikawa 反例。来源和 JSON 格式见
[有限平凡扩张对称性](references/finite-trivial-extension-symmetry-wave27.md)。

## OpenAI 原稿中的方法

- [Finite rational-grid polarization](references/finite-rational-grid-polarization-wave5.md)

- [Crystalline filtered lifting](references/crystalline-filtered-lifting-arithmetic-1.md)
- [OpenAI algebra wave 200--206](references/openai-algebra-200-206.md)
- [Radial harmonic transfer comparison](references/openai-radial-harmonic-transfer.md)
- [Rational filtration base change and finite Koszul factor](references/rational-filtration-base-change-arithmetic-1.md)
- [Wave 4 algebra-1: quiver flavor base change and finite truncation](references/wave4-algebra-1-quiver-truncation.md)
- [Scoped reference. Positive part of a free contact line](references/wave4-algebra-2-contact-lines.md)
- [Scoped reference. Quintic Gepner numerical lattice](references/wave4-algebra-2-gepner-numerical-lattice.md)
- [Stable-action triangular conversion](references/wave4-combinatorics2-ar-triangular-conversion.md)
- [Finite-rank moment-graph comparison boundary](references/wave4-combinatorics2-kl-moment-graph.md)
- [Reflection-order R-polynomial path ledger](references/kl-reflection-order-path-ledger-wave22.md)
- [Totally-acyclic trivial-extension transfer](references/wave4-combinatorics2-tachikawa-trivial-extension.md)
- [Sixth-power Foulkes monotonicity](references/wave4-pa2-foulkes-monotonicity.md)

- [Commuting-unipotent coinvariants](references/commuting-unipotent-coinvariants.md)
- [Compatible vector-field jets and finite-presentation exit](references/free-tangent-jet-algebraization.md)
- [Jet matrices and ordered-chain bookkeeping](references/openai-jet-and-chain-interfaces.md)
- [Weighted stable backward recurrence](references/openai-weighted-stable-recurrence.md)

- [Projective point--hyperplane Gram certificate](references/openai-direct-wave-2.md)

## 补充来源中的方法

- [Weight-five Euler sums at one half (EXT-0067)](references/weight-five-half-euler-linear-system-ext0067.md)

## 补充来源中的方法

- [Modular rank certificates and endpoint propagation](references/wave5-c08-01-modular-rank-transfer.md)

## 文献复核采用的构件

- [Finite modular nonzero witness for an integer LRS](references/modular-lrs-nonzero-witness-skolem.md)

- [Exact Krylov certificate for switched main eigenvalues](references/recent-04-switching-krylov.md)

- [E-finite rank-two gate](references/enomoto-e-finite-rank-two.md)

For a rank-two algebra presented by finite-dimensional projective Hom spaces,
use the Stern--Brocot admission threshold in that reference.  The companion
script `scripts/check_enomoto_a2_rank_two.py` is an exact rational calculation
for the path algebra of `1 -> 2`; it checks the sole nontrivial mediant witness
in that example.  It does **not** decide presilting membership for a general
presentation: those witnesses must be supplied and checked by exact Hom-complex
linear algebra.

## 有限精确构件

- [有限截断理想的首项与 Hilbert 剖面](references/finite-truncated-monomial-extraction-wave19.md)

- [有限 Hasse jet 矩阵的精确秩](references/finite-hasse-jet-matrices-wave20.md)

对给定有限单项式表、点和 jet 阶数，`scripts/check_jet_rank.py` 保留原有的有理矩阵
输入，并新增 `Q`/`F_p` Hasse jet 输入：逐点把 `f(P+delta)` 在
`|alpha| <= jet_order` 截断，精确计算系数矩阵的秩。它在正特征中不以普通导数或
阶乘分母替代 Hasse 系数。交付时必须声明所给点、坐标、有限支持、截断阶数和域；
不要从一组有限点的秩推出 rank-openness、一般点、退化、principal-parts 或 Seshadri/Nagata
结论。具体 schema、来源页和可运行正/负例见该参考。

## 谱范数后向误差

固定右端向量，给定矩阵谱范数见证时，用[有理秩一后向误差](references/minberr-normwise-backward-error-wave39.md)精确比较残差与最优矩阵扰动。
