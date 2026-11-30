# 指数对的射影轨道与精确分支定界

来源为 Andrew V. Lelechenko, *Linear programming over exponent pairs*, Acta Universitatis Sapientiae, Informatica 5(2) (2013), 271–287。正式版第 2–3、5 节给出射影矩阵、三角形及回溯框架。归档副本为 arXiv:1402.1993v2，SHA-256 `b229047f8662ec4ed0e2a952c380f4627155252753f636f4cc29c90b0282c3d7`，查阅物理页 1–4、6–8。 [期刊正式版](https://acta.sapientia.ro/content/docs/linear-programming-over-exponent-pairs.pdf) · [作者归档版本](https://arxiv.org/abs/1402.1993v2)

## 问题与输出

`seeds` 是 \(T\) 中非空有理点列表，默认为 \((0,1)\)。输入线性表达式用 `[a,b,c]` 表示 \(ak+bl+c\)。`constraints` 的每项含 `form` 与可选的 `strict`，分别按 \(>0\) 或 \(\ge 0\) 使用。`objective` 每项含 `numerator` 和 `denominator`，目标为这些分式的最大值。系数、容差用整数或有理数字符串，`node_budget` 计展开节点数。

```bash
python3 scripts/certify_exponent_pair_search.py examples/constrained-max-of-ratios.json > exponent-result.json
python3 scripts/certify_exponent_pair_search.py examples/constrained-max-of-ratios.json --verify exponent-result.json
```

`path` 的 `0` 和 `1` 依次选择 \(A\) 和 \(BA\)。从左到右书写复合 \(M\)，作用到点时从最右边开始。`lower` 给整个可行轨道上的下界，`upper` 来自按原约束检查过的轨道点。`lower-bound-only` 表示尚未找到可行点，剩余路径仍被下界覆盖。`infeasible` 表示已排除全部分支。正例在 15 次展开后计算到区间 \([19907/129834,\ 22960/149741]\)，并由重放程序重新核对。

## 证书为何覆盖所有有限词

- \(A\) 和 \(BA\) 将 \(T\) 映入 \(T\)，可在三个顶点上检查。射影变换分母为正，因此对任意凸组合，变换后的点是各变换顶点按原权重乘分母、再归一所得的凸组合。每个后缀轨道在 \(M(T)\) 内。
- 每次展开 \(M\) 都检查 \(M\) 作用在全部种子上的点，再把更长的词交给 \(MA\) 或 \(MBA\)。证书的叶路径必须构成完整的二叉覆盖，重放会检查每个内部节点对应的种子。
- 先在 \(M(T)\) 上按闭半平面裁切。闭多边形为空，或某条严格约束在全部剩余顶点取零时，可以排除该节点。如果每条严格约束各自至少有一个正顶点，所有顶点的均值同时满足这些严格约束。用闭多边形计算下界，保留严格端点附近的极限。
- 每个正分母线性分式在闭多边形上的最小值可从顶点取得。各分式最小值的最大值是目标下界。下界达到当前可行点的值时可剪枝，其余叶保留各自的精确下界。重放重建裁切顶点、叶下界及全局区间，无需按搜索顺序执行。

本工具采用论文的 \(A,BA\) 矩阵与有界射影像，并对约束筛选、分支覆盖和退出界独立给出上述证明。始终按原始约束筛选上界，严格约束的等号点只用于下界。达到预算时保留当时的数学界；实际搜索复杂度和达到给定容差所需的预算取决于问题。
