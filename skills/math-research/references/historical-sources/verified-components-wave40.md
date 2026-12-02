# 已核验的历史文献构件 · 第 40 批

每条记录给出采用的局部方法、原件版本和可执行入口。

## EXT-0307 · On an integral identity

- 原件 SHA-256 `89d557504cf688833e5c8795fedaca8a6f96a8869a92d0fca6c8b9180818c221`。物理页 physical pp. 1--3; identity (1), §§1--2。
- 复核记录。2026-12-01T11:59:34+08:00。adopted-local。component。
- 已采用构件。采用有理换元与共同生成函数的精确复算，输入满足 a>b>0。该恒等式的适用范围为指定的两支积分及有限系数。 [math-g-function-restricted-approximation](../../../math-g-function-restricted-approximation/references/bostan-chamizo-sundqvist-integral-identity.md)
- 采用范围。arXiv:2002.10682v1; published Amer. Math. Monthly 128 (2021), no. 8, 737--743, DOI 10.1080/00029890.2021.1944754。物理页 physical pp. 1--3; identity (1), §§1--2。 [主来源](https://arxiv.org/abs/2002.10682v1)

## Extreme occupation measures in Markov decision processes with a cemetery

- 原件 SHA-256 `31afba7e98fa0ddc1d068fc56dedf63a5b2d3dc9b8f873f2dc7eb67db281ac3f`。物理页 arXiv v1 HTML §§1–5 and §7 appendix; read model, Theorems 1–2, Lemma 2 balance equation (10), proof of Theorem 1, and opening reduction of proof of Theorem 2。
- 复核记录。2026-12-01T11:59:34+08:00。adopted-local。component。
- 已采用构件。Source claim is recorded only: Borel-space extreme finite occupation measures/deterministic stationary strategies and a constrained J+1 result have broader hypotheses. This component independently derives and checks only finite exact-rational supplied-policy flow/transience certificates; no global theorem is adopted。 [math-e01-occupation-measure-flow-lp](../../../math-e01-occupation-measure-flow-lp/references/finite-cemetery-occupation.md)
- 采用范围。arXiv:2307.03158v1。物理页 arXiv v1 HTML §§1–5 and §7 appendix; read model, Theorems 1–2, Lemma 2 balance equation (10), proof of Theorem 1, and opening reduction of proof of Theorem 2。 [主来源](https://arxiv.org/abs/2307.03158v1)

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-e01-occupation-measure-flow-lp@c3a968643a92985be8e465c10f6e7622a5e677827810c2242c5041b62f0eb6ec。
- 处置依据。实物 arXiv:2307.03158v1（25 页）SHA-256 重算一致；重读 p.4--7 的 cemetery MDP、occupation measure 与平衡式 (6)，p.11--13 的 Lemma 2 平衡式 (10) 证明，均是 Borel/有限占用测度语境。精确重放 finite-cemetery-proper：每个可达态有正概率至 cemetery 路径、流残差为空、吸收质量 1、start/middle 访问数为 2/1。仅采纳给定有限有理策略的流与暂留证书，不采纳极点、确定平稳表示或 J+1 结论。

## Approximations of Countably-Infinite Linear Programs over Bounded Measure Spaces

- 原件 SHA-256 `92b542665234ed99a83af24bd903a18980895207ca6d1f3e26fc09c10e6dae13`。物理页 direct local SHA-256 and PDFKit read: 353166 bytes, 22 pages; Assumption 2.2 p.4, L_r pp.8--9, Theorem 3.5 p.10, Theorem 4.1 p.12。
- 复核记录。2026-12-01T11:59:34+08:00。adopted-local。component。
- 已采用构件。adopted only as a conditional outer-truncation lower certificate; it neither verifies omitted-state assumptions nor produces an infinite feasible point, global upper bound, or Theorem 4.1 minimal-point certificate。 [math-e01-occupation-measure-flow-lp](../../../math-e01-occupation-measure-flow-lp/references/cilp-outer-truncation.md)
- 采用范围。arXiv:1810.03658v3 (2020-12-01); SIAM Journal on Optimization 31 (2021), 604--625, DOI 10.1137/19M1268847。物理页 direct local SHA-256 and PDFKit read: 353166 bytes, 22 pages; Assumption 2.2 p.4, L_r pp.8--9, Theorem 3.5 p.10, Theorem 4.1 p.12。 [主来源](https://arxiv.org/abs/1810.03658v3)

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-e01-occupation-measure-flow-lp@c3a968643a92985be8e465c10f6e7622a5e677827810c2242c5041b62f0eb6ec。
- 处置依据。实物 arXiv:1810.03658v3（2020-12-01，22 页）SHA-256 重算一致；正式发表版本仅核对 SIAM J. Optim. 31 (2021) 604--625、DOI 10.1137/19M1268847。重读 p.4 Assumption 2.2，pp.8--10 的 L_r 外截断及尾界，p.12 的 minimal-point 额外条件。精确重放 accepted outer-truncation 得 finite dual lower bound=1、tail error=1、global lower bound=0；仅在显式声明全局 Assumption 2.2/尾界时采纳下界，不给无限可行点、上界或 Theorem 4.1 结论。

## Exact solutions to linear programming problems

- 原件 SHA-256 `8a00346086b977c8ff211b9c3c406147078fb8e464471fa23b4be5eb97836ad9`。物理页 physical pp. 1--3, Algorithm 1; complete local author manuscript physical pp. 1--6。
- 复核记录。2026-12-01T11:59:34+08:00。adopted-local。component。
- 已采用构件。Adopted only the rational post-verification gate for a supplied floating/simplex candidate. The shipped checker independently verifies the narrower equality-standard-form primal/dual/basis certificate; it does not adopt performance, termination, unboundedness, infeasibility, or complexity claims。 [math-l04-mathematical-programming-workflow](../../../math-l04-mathematical-programming-workflow/references/exact-rational-lp-basis-verification.md)
- 采用范围。Operations Research Letters 35(6) (2007), 693--699, DOI 10.1016/j.orl.2006.12.010; local complete author manuscript version-linked。物理页 physical pp. 1--3, Algorithm 1; complete local author manuscript physical pp. 1--6。 [主来源](https://doi.org/10.1016/j.orl.2006.12.010)

## Z is Diophantine in Q, Version 22

局部证明工具核对物理页 physical pp. 13-14, Lemma V22.2.1。主张状态见[近期来源索引](../recent-non-openai-sources.md)。 [赋值障碍证书](../../../math-l21-local-to-global-lattice-certificates/references/zq-v22-local-valuation-obstruction.md)
