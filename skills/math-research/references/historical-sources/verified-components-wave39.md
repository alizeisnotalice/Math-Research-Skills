# 已核验的历史文献构件 · 第 39 批

每条记录给出采用的局部方法、原件版本和可执行入口。

## Effective Brascamp-Lieb inequalities

- 原件 SHA-256 `21d6841fc17289076f5caf87efd804e1c5b2f378fba47f8d1a4e7c2a16f944d7`。物理页 Definition of essential rank and metric perceptivity, physical pp. 3--4; Theorem 1.1, physical p. 4; proof via Theorem 1.4 and limits, physical p. 19, §5.2。
- 复核记录。2026-12-01T11:36:23+08:00。adopted-local。component。
- 已采用构件。For only the canonical R^2 Young datum with maps x, y, x-y and equal weights 2/3, the gate proves common-alpha metric perceptivity from 5 alpha^2 < 1 using exact rational arithmetic and returns the paper's sufficient upper bound 3 alpha^-2. It neither solves general continuous BL data nor transfers any conclusion to the finite/discrete HBL-presentation checker。 [math-hbl-finite-presentation](../../../math-hbl-finite-presentation/references/effective-young-r2-gate.md)
- 采用范围。Bénard--He, Effective Brascamp--Lieb inequalities, arXiv:2511.11091v2 (9 Apr 2026); no published version identified in the primary arXiv record checked 2026-12-01。物理页 Definition of essential rank and metric perceptivity, physical pp. 3--4; Theorem 1.1, physical p. 4; proof via Theorem 1.4 and limits, physical p. 19, §5.2。 [主来源](https://arxiv.org/abs/2511.11091v2)

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-hbl-finite-presentation@741734efca388581ea7a6f41c6183c681716f6b95944c676cf9f7479c4afe0af。
- 处置依据。Bénard–He，arXiv:2511.11091v2 物理页 3–4、19。对 R^2 的 x、y、x-y 三映射与权重 2/3，alpha=1/3 时重放 5alpha^2=5/9<1、metric perceptivity 及 BL(D)<=27。alpha=1/2 的严格阈值等号拒绝。范围限这一连续 Young datum，不处理一般 BL 数据或离散 HBL 表示。

## Lower Bounds of Functions on Finite Abelian Groups

- 原件 SHA-256 `296ad388648fff6fb9ff43fc458e315ce5c8e6f17e3d32b3850e5bda737ed941`。物理页 local physical pp. 2-6; published volume pp. 157-170。
- 复核记录。2026-12-01T11:36:23+08:00。adopted-local。component。
- 已采用构件。Exact rational Walsh weighted-square checker: it verifies the directly supplied FSOS identity on (Z/2)^n. It intentionally excludes the paper's numerical SDP, residual/eigenvalue bound, and rounding workflow。 [math-c03-moment-sos-certificates](../../../math-c03-moment-sos-certificates/references/finite-walsh-fourier-sos.md)
- 采用范围。arXiv:2302.02188v1 (4 February 2023); published COCOON 2023, LNCS 14465, pp. 157-170。物理页 local physical pp. 2-6; published volume pp. 157-170。 [主来源](https://doi.org/10.1007/978-3-031-49193-1_12)

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-c03-moment-sos-certificates@24b74098083dc87710b56a5fff3a8415002dbac033feb5f98ae5316dec2a05fa。
- 处置依据。核对 arXiv:2302.02188v1 的有限群 Fourier SOS 恒等式。登记会议版 DOI 10.1007/978-3-031-49193-1_12，157–170 页。重放有理 XOR 系数与全部四个群元素，最小值 1 在编码点 1、2 取得。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-c03-moment-sos-certificates@c09169da68f02d378a84f91a697fc3d54cacff00e7af221c3a9604a32b5b8037。
- 处置依据。沿用 arXiv:2302.02188v1 的有限群 SOS 恒等式，实际重放给定 XOR 系数及四个群元素的值，最小值 1。

## Towards Universal Convergence of Backward Error in Linear System Solvers

- 原件 SHA-256 `9b72dfbb79eaa866d61cc7665cfb30b114a568b61c7a31ea5861a272a0944d4c`。物理页 Definition 3.1 and Lemma 3.2, pp. 5--6; implementation reduction, pp. 13--16。
- 复核记录。2026-12-01T11:36:23+08:00。adopted-local。component。
- 已采用构件。Independently rederived and exact-rationally checked the matrix-only rank-one residual perturbation witnessing the paper's spectral-norm backward-error definition; the solver algorithms and convergence theorems remain out of scope。 [math-l17-filtered-linear-algebra-certificates](../../../math-l17-filtered-linear-algebra-certificates/references/minberr-normwise-backward-error-wave39.md)
- 采用范围。Dereziński--Nakatsukasa--Rebrova, arXiv:2604.16075v2 (22 May 2026); no published version identified in the primary record checked 2026-12-01。物理页 Definition 3.1 and Lemma 3.2, pp. 5--6; implementation reduction, pp. 13--16。 [主来源](https://arxiv.org/abs/2604.16075v2)

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-l17-filtered-linear-algebra-certificates@98e41a3427305f2b2aa464ac453acab0f2374281b3460167dc18f54aeac901a9。
- 处置依据。实物 SHA-256 重算一致，29 页。Dereziński--Nakatsukasa--Rebrova, arXiv:2604.16075v2（2026-05-22）：实读 Definition 3.1/Lemma 3.2 的页5--6；重放秩一残差扰动，残差平方=9、||x||^2=2、||A||^2=25，exact_berr_squared=9/50 且 (A+Delta A)x=b。仅是方阵矩阵扰动的精确见证，不含 MINBERR 算法或收敛结论。

## Conditional Convex Orders and Measurable Martingale Couplings

- 原件 SHA-256 `53b118e3dc9c223efe110348c3fef7dd9894eea05808165b6dfd077681ea16e9`。物理页 physical pp. 2--3, Theorems 1.3--1.4; pp. 8--13, measurable-selection proof。
- 复核记录。2026-12-01T11:36:23+08:00。adopted-local。component。
- 已采用构件。For finite scalar rational conditional laws with a supplied plan, verify stratum-preserving marginals and every rowwise martingale identity exactly; conditional Jensen then certifies only the resulting finite conditional convex-order implication. The checker reports finite stop-loss diagnostics but does not construct a plan or claim the source's measurable-kernel selection theorem。 [math-d01-kantorovich-duality](../../../math-d01-kantorovich-duality/references/finite-conditional-martingale-coupling.md)
- 采用范围。Leskelä--Vihola, Conditional Convex Orders and Measurable Martingale Couplings, arXiv:1404.0999v3 (30 Oct 2015)。物理页 physical pp. 2--3, Theorems 1.3--1.4; pp. 8--13, measurable-selection proof。 [主来源](https://arxiv.org/abs/1404.0999v3)

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-d01-kantorovich-duality@8eea577e4abb4808be0f22f1b3467666c610a12c20d35ca67c286052f110e71f。
- 处置依据。实物 arXiv:1404.0999v3（30 Oct 2015，21 页）SHA-256 重算一致；重读 p.2 的 Strassen 前提、p.3 Theorem 1.4（有限一阶矩及可测参数空间）及 pp.8--13 的 Wasserstein/可测选择证明。精确重放有限条件鞅计划：两侧边缘残差、层质量残差和逐行一阶矩残差均为 0，A 层 stop-loss 差为非负。仅采纳已给有理计划推出有限标量条件凸序；不构造耦合，亦不声称可测选择或一般核定理。
