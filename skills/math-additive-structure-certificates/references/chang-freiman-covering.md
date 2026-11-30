# Chang 的 Freiman 容器与有限覆盖步骤

本卡对应 Mei-Chu Chang, *A polynomial bound in Freiman's theorem*, Duke
Mathematical Journal 113 (2002), 399–419，DOI
[10.1215/S0012-7094-02-11331-3](https://doi.org/10.1215/S0012-7094-02-11331-3)。
作者保留的[论文 PDF](https://math.ucr.edu/~mcc/paper/111%20Freiman.pdf)与本机
副本同题名。本文机副本 SHA-256 为
`6fdf29c98cf7ae77f7e791b21552224408cc0ad75e1d7acf04b28fd5aa92cd29`，共 25 个
物理页。

物理第 8 页的 Theorem 2 处理有限 `A⊂Z` 和 `|2A|≤α|A|`，给出包含 `A` 的
proper 广义等差级数，维数不超过 `[α−1]`，并控制 `log(|P|/|A|)`。该论断依赖
论文后续的 Fourier、几何数论和 Freiman 同构步骤，本技能不尝试复现它。

物理第 5 页的式 (0.18) 说明 Ruzsa 路线的覆盖机制。若 `P0` 已给定，取使
`ai+P0` 两两不交的极大 `ai∈A`，则每个 `a∈A` 与某个 `ai+P0` 相交，从而
`a∈ai+P0−P0`。物理第 12 页式 (1.24) 在论文实际构造出的 `P0` 上重复该步骤。

这里的脚本把 `P0` 替换成任意调用者提供的有限整数集 `B`。它逐点给出交集
等式 `a+b_left=x+b_right`，并以不交平移的计数核对

\[
|X||B|\le |A+B|,\qquad A\subseteq X+(B-B).
\]

这证明的是一个有限 Ruzsa 覆盖实例。`gap` 字段只审计已给定的广义等差级数
坐标单射和包含关系。它没有从倍增常数构造 `P0` 或 `P`，也没有给出 Chang 的
多项式维数和体积界。
