# 已核验的历史文献构件 · 第 38 批

每条记录给出采用的局部方法、原件版本和可执行入口。

## Augmented Lagrangian Functions for Cone Constrained Optimization

- 原件 SHA-256 `f93c905861aac0cfd4e40ec43362626f1b078ba729a9decd51bf4a660913af94`。物理页 physical p. 14, Proposition 1。
- 复核记录。2026-12-01T11:03:18+08:00。adopted-local。component。
- 已采用构件。For the displayed scalar kernel, the checker proves A1--A3 and the global saddle inequalities by exact rational factorization, then adopts only the saddle-to-feasible-global-optimality implication。 [math-b04-qualification-facial-minimax](../../../math-b04-qualification-facial-minimax/references/scalar-cone-saddle.md)
- 采用范围。Dolgopolik, arXiv:1707.05747v6, 2024-09-11。物理页 physical p. 14, Proposition 1。 [主来源](https://arxiv.org/abs/1707.05747)

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-b04-qualification-facial-minimax@973d31f5a5a7dd0b77a4005a999f15751bf7baeefc0eea790f43f39cc32f9b92。
- 处置依据。实物 arXiv:1707.05747v6（2024-09-11，68 页）SHA-256 重算一致；重读 p.14 Proposition 1：在 A1--A3 下 global/local augmented-Lagrangian saddle 蕴含相应可行最优性（p.15 的 Proposition 2 另需 A8）。精确重放标量锥 fixture：A1--A3 直接成立，x=3、mu=5、c=7/3，目标值 7，给出的因式分解认证 global saddle。仅采纳这个显示的标量核的 saddle-to-optimality，不采纳一般 localization、乘子或对偶定理。

## Information from coincidences

- 原件 SHA-256 `b5713a69bc2b9d7d3eaed202b6838fdac8ade233fbd62736d34cb53391f9ab63`。物理页 原稿物理页 7–8，Theorem 2.1。
- 复核记录。2026-12-01T11:03:18+08:00。adopted-local。component。
- 已采用构件。对有限严格正有理概率向量及整数指数，以素数对数系数逐项核验 product-of-powers 正规化与混合恒等式。负指数关闭 coincidence 解释，非平凡分数指数的 KL barycenter 不由该有理工具执行。 [math-d02-gibbs-entropy-duality](../../../math-d02-gibbs-entropy-duality/references/finite-log-linear-pool.md)
- 采用范围。Balsubramani, Information from coincidences, arXiv:2606.25042v1。物理页 原稿物理页 7–8，Theorem 2.1。 [主来源](https://arxiv.org/abs/2606.25042)

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-d02-gibbs-entropy-duality@569c84d3bd64d1ae45569482ca1f19ec855bc13b60be38df49339a788666a824。
- 处置依据。实物 78 页 author manuscript SHA-256 重算一致；本机首页无版本号，故只以索引记录的 arXiv:2606.25042v1 标识，不把它当作本机 PDF 的可见版本。重读 pp.7--8：Z(alpha) 的 coincidence/product normalizer、四视角及 simplex 条件。精确重放有限正有理、整数指数 fixture：Z=1/2，prime-log 两边相同，coincidence gate=true，而分数权重 KL-barycenter gate=false。仅采纳该有限代数恒等式；不采纳任意实指数、非归一因子或一般 KL-barycenter。

## Similarity-Sensitive Entropy under Representation Change and Inference

- 原件 SHA-256 `dd7b357687ef4d3c807f910b5e37c39df7ba66791b6fba55f6aeb2a7f7ceedd6`。物理页 physical pp. 5–9, Definition 3.1 and Theorem 4.1 with finite specialization (4.1)。
- 复核记录。2026-12-01T11:03:18+08:00。adopted-local。component。
- 已采用构件。For a finite positive law and deterministic map, take the maximum similarity over each pair of fibres, verify typicality domination with exact rationals, and return a rational logarithm certificate for the entropy loss。 [probability-similarity-kernel-entropy](../../../probability-similarity-kernel-entropy/references/finite-deterministic-coarse-graining.md)
- 采用范围。Miller, Similarity-Sensitive Entropy under Representation Change and Inference, arXiv:2601.03064v2, 27 May 2026。物理页 physical pp. 5–9, Definition 3.1 and Theorem 4.1 with finite specialization (4.1)。 [主来源](https://arxiv.org/abs/2601.03064)

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。probability-similarity-kernel-entropy@b65e7d01c0e6431ab9137e91f51f4c255a38f27de92bc23aed14096149bcbc13。
- 处置依据。实际依赖 arXiv:2601.03064v2 pp.5–9 的 Definition 3.1、Theorem 4.1 与有限特化。三态确定性粗粒化重放给出 3(H_K-H_KY)=log(605/252)，零质量输入拒绝。官方记录现有 v3，当前采用明确固定为 v2，未据此声称 v3 已复核。范围仅为正有限质量与确定映射。 [v2](https://arxiv.org/abs/2601.03064v2)
