# 有限逆系统投影

令

\[
D_0\xleftarrow{A_0}D_1\xleftarrow{A_1}\cdots\xleftarrow{A_{m-2}}D_{m-1}
\]

是有限个有理向量空间与线性映射。把逆极限表示为直积中的核

\[
\varprojlim D_i=\ker\bigl((x_i)_i\mapsto(x_i-A_i x_{i+1})_{i<m-1}\bigr).
\]

`scripts/check_inverse_limit_projections.py` 报告每个转移矩阵的秩、逆极限维数和投影秩。有限链中，任取最后一项的向量可唯一确定兼容元组，因此逆极限维数等于最后一项的维数。逐级复合到前面的坐标，再用 `Fraction` 消元求投影秩。允许零维向量空间。输入的每个矩阵按 `D_{i+1}\to D_i` 排列，行数必须为 `dimensions[i]`，列数必须为 `dimensions[i+1]`。`require_surjective: true` 会拒绝不是满射的输入。

```sh
python3 scripts/check_inverse_limit_projections.py \
  examples/enomoto-finite-chain-positive.json
```

若链有限且所有转移映射满射，全部坐标投影也满射。这个结论也可由从最后一项逐步提升元素得到。脚本的消元同时提供给定有限链的精确检查。

## 来源与采用范围

Haruhisa Enomoto, *An extriangulated category with no triangulated embedding*, Hexagon `2611.00805v2`, 2026-11-21, SHA-256 `8ea4a5986f14dd2be2a975c33ba6895149c8d08f85bc0a23ceed834cb437d153`, physical pp. 2--3, Theorem B. 原稿给出的对象是由序数指标的满射逆系统构成的外三角范畴 `C(D)`。它声称 `C(D)` 有三角嵌入当且仅当每个投影 \(\varprojlim D\to D_i\) 满射，并等价于存在代数实现。 [作者记录](https://haruhisa-enomoto.github.io/papers/extriangulated-no-triangulated-embedding/) · [v2 预印本](https://hexagonmath.org/2611.00805v2)

本技能只采用线性代数的有限逆链计算。Theorem B 的范畴论等价、无限序数系统的全局投影、Aronszajn 树的逆极限消失，以及“无三角嵌入”的结论，都需要原稿中给定的外三角构造及无限系统证明。有限前缀全部通过，不推出无限逆极限向每一项的投影满射。
