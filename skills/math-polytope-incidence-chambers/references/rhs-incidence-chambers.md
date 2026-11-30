# 有理右端项的关联室与面步行

OpenAI 的 *Superpolynomial graph diameter of simple polytopes*，物理页 4–6，Lemma 2.2 的一般化、顶点关联持续性与面步行段。物理页 1 给出面步行的距离约定。SHA-256 `82b49afafdb3f08ff435a41b69a80884969454d02496fe5a3119b08200088548`。 [固定原稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf)

## 输入

用 `normals`、`rhs` 表示 \(Ax\le b\)，系数取整数或有理数字符串，行号从零开始。`strict_point` 必须满足 \(Ax<b\)。`positive_balance` 是严格为正的行权重 \(y\)，且 \(A^{\mathsf T}y=0\)。行空间维数须为 \(d\)。任一无界射线的方向 \(v\) 满足 \(Av\le0\)，由正权重关系可知 \(Av=0\)，再由满列秩得 \(v=0\)。

- `mode` 为 `preserve` 时，额外给出 `direction` \(h\) 与 `t`，定义新右端项 \(b+th\)。基准的每个顶点恰有 \(d\) 条紧约束。
- `mode` 为 `regularize` 时，给正数 `max_rhs_change`。程序生成有理方向和步长，使所有右端项允许移动，且每项位移严格小于所给上限。
- 可附加 `walk` 对象。`start`、`end` 为目标多面体的基行号列表，`max_face_dimension` 是整步允许经过的最大共同面维数。
- `--max-bases` 控制完整枚举需检查的候选基数。默认 50000；超限表示该次枚举未执行。

## 精确证明与输出

每个独立的 \(d\) 行基 \(B\) 给出 \(v_B(t)=A_B^{-1}(b_B+t h_B)\)。它成为顶点的可行参数集合是全部非基线性松弛量非负的交，因而是闭区间、点、射线、整条直线或空集。最靠近零的正、负可行区间端点就是初始开室的边界。程序返回边界参数和一个相应候选基。在这个开室内，恰有相同的基可行，且全部非基行保持严格松弛。

一般化模式沿 \(h_i=M^i\) 试取整数 \(M\ge2\)。在任一当前零松弛的非基行 \(i\)，方向导数作为 \(M\) 的多项式含 \(M^i\) 的系数 1，其他指数来自基行。因此只有有限个 \(M\) 会使任何这类导数为零。找到合格方向后，在所有正的松弛量零点及位移预算之前取步长，逐基核验每个可行顶点只有 \(d\) 条紧行。

在有界、满维且简单的目标多面体，每个非空面由其所有含该面的侧面决定。两个顶点的最小共同面由两基的公共行定义，维数为 \(d-|B\cap C|\)。广度优先按公共行子集遍历，返回最短步行和每段维数。此处固定的是显式有限输入。需要变动法向量、固定某些右端项的进一步扰动、保留原文水平集穿越代价或得到一般图直径下界时，各自需给出相应证据。

~~~sh
python3 scripts/certify_rhs_chamber.py examples/rhs-chamber-square.json
python3 scripts/certify_rhs_chamber.py examples/rhs-chamber-wall.json
python3 scripts/certify_rhs_chamber.py examples/rhs-generic-nonsimple.json
python3 scripts/certify_rhs_chamber.py examples/rhs-invalid-balance.json
~~~

单位方形例的斜约束在 \(t=1\) 首次接触顶点，\(t=1/2\) 时两个对角顶点的面维数 1 步行为 2 步。\(t=1\) 的请求以退出码 1 报告越出严格开室。无效平衡证书以退出码 2 拒绝。
