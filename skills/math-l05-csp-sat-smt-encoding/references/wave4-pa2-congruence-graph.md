# Finite congruence-lattice graph criterion

Source: OpenAI, *Finite congruence lattices: characterization and undecidability*, SHA-256 `d26d6cd6285de4f24158d37d1583bdee84a6426190e1b6df67853128e57d80f9`, physical pp. 7--8, Definition 2.1 and Theorem 2.2.

For a supplied nonempty finite lattice `L`, finite vertex set `A`, and symmetric coloring `d:A×A→L` with zero diagonal, check: nonzero off-diagonal colors and `d(p,q)<=d(p,u) join d(u,q)`; every `a not<= b` has a pair colored at most `a` but not `b`; and every nonempty edge set `S` connects all pairs of color at most `a_S` in the graph of images of `S` under all color-nonincreasing self-maps. The theorem identifies these finite conditions with realization as a full congruence lattice. Construct the witnessing unary algebra only after enumerating every admissible self-map. Failed bounded search is not a nonrepresentability certificate.

## 固定来源

- 物理页 7, 8。Definition 2.1; Theorem 2.2 SHA-256 `d26d6cd6285de4f24158d37d1583bdee84a6426190e1b6df67853128e57d80f9`。[Finite congruence lattices: characterization and undecidability](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/paper.pdf)

## 有限图见证检查

`check_congruence_graph_witness.py` 接收格元素索引上的布尔偏序矩阵 `order[a][b]`（表示 `a≤b`）和对称整数颜色矩阵 `colors`。它先检查偏序、二元并、最小元、非对角颜色、并三角不等式与偏序反映，再枚举所有不增色自映射。

记 `θ_a` 为颜色不大于 `a` 的边关系（补上对角）。并三角不等式使其成为等价关系。把所有非空边集的检查化为两组：

1. 每条边 `e` 的像图连通关系等于 `θ_{d(e)}`。不增色与并三角性给出正向包含，原条件用于单边集给出反向包含。
2. 每对格元素 `a,b`，`θ_a∪θ_b` 的传递闭包等于 `θ_{a∨b}`。偏序反映蕴含不大于 `a` 的已用颜色之并为 `a`。对 `θ_a∪θ_b` 的边应用原条件得到反向包含，因为恒等映射给出原边，而所有像边都留在并集中。

反过来，一般边集的像图连通关系是其各单边连通关系在等价关系格中的并。对二元并重复应用第 2 步，得到 `θ_{∨_{e∈S}d(e)}`。自映射枚举仍随顶点数指数增长，程序适合小型显式见证。单张候选图失败只说明该图违反相应条件。

```bash
python3 scripts/check_congruence_graph_witness.py examples/congruence-graph-boolean-square.json
python3 scripts/check_congruence_graph_witness.py examples/congruence-graph-missing-join.json
```

布尔方格通过，检查 16 个允许的自映射和 10 个二元并。反例在标签 1 和 2 的二元并失败。
