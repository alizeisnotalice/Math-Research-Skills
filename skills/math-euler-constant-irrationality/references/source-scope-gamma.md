# 欧拉常数相关本机文献逐篇核对

本页收录从三组本机索引按题名相关性筛出、按 SHA-256 去重的 59 份非 OpenAI PDF。按主要方法归类。表内的页码是本机文件的物理页，期刊页码按正式题录使用。范围栏保留候选构造、源文献声称及本轮的依赖门槛。已形成工具的来源另附调用入口。

先读 [方法和来源选择](methods.md)。检查线性形式是否真的隔离 \(\gamma\)，再比较公分母、高度、非消失和趋零。直接使用正式出版定理时，按本页版本引用。对预印本候选，先核验实际论证及所用依赖。

## 计算区间、误差与历史

### 01 · A bound for the error term in the Brent-McMillan algorithm

- 版本与身份。local arXiv:1312.0039v1, 10 pp; published Richard P. Brent and Fredrik Johansson, Mathematics of Computation 84(295) (2015), 2351-2359, doi:10.1090/S0025-5718-2015-02931-7 (author erratum records the x&gt;=1 condition for (2.7)). SHA-256 为 `0f91cf7757be471d4e7d34f1248f1ae8ffedb4791919d44bf7661ede24985ce0`。
- 本机原文定位。\['local PDF p.7, Theorem 1, (30)-(32); p.8, Corollary 2', 'published Math. Comp. 84 (2015), 2351-2359, Theorem 4.1/Corollary 4.3'\]
- 核对范围。For integer n&gt;=1 and an admissible truncation N, gives the certified numerical bound \|gamma_tilde-gamma\|&lt;24 exp(-8n); Corollary 2 permits N&gt;=4.970625759544 n for n&gt;=138. This is a computation/error theorem, not an irrationality criterion.
- 依赖与状态。Bessel-function identity for gamma / finite Taylor sums and optimal asymptotic truncation / Theorem 1 excludes rounding and log(n)-evaluation error published-scoped-numeric-only
- 调用入口。[Brent–McMillan 区间](brent-mcmillan-enclosure.md)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。Theorem 1 and Corollary 2 certify numerical error for the Brent–McMillan algorithm. They supply no arithmetic linear form or irrationality criterion.。版本 Brent and Johansson, Mathematics of Computation 84 (2015), 2351–2359, DOI 10.1090/S0025-5718-2015-02931-7. The archived copy is arXiv:1312.0039v1.。页码或卷页 10。 [主来源](https://doi.org/10.1090/S0025-5718-2015-02931-7)

### 04 · An asymptotic expansion for the error term in the Brent-McMillan algorithm for Euler's constant

- 版本与身份。local arXiv:1809.04342v2 (16 Feb 2019), 9 pp; published R. B. Paris, Journal of Mathematics Research 11(3) (2019), 60-66, doi:10.5539/jmr.v11n3p60. SHA-256 为 `ac75af081586e59595491e6da33b8ca5064783fd38c3ebd7c89044566a4ae75f`。
- 本机原文定位。\['local PDF p.6, Theorem 1 (3.7); p.7, Theorem 2 (4.2)', 'published J. Math. Research 11(3) (2019), 60-66, Theorems 1-2'\]
- 核对范围。Derives asymptotic expansions as x-&gt;+infinity for the optimally truncated Bessel-product remainder and the resulting Brent-McMillan error. It refines numerical error analysis only; it neither states nor implies irrationality of gamma.
- 依赖与状态。terminant-function asymptotics/hyperasymptotics / optimal truncation N=x or 2x / asymptotic expansion for I_0(2x)^{-2} published-scoped-numeric-only

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The two asymptotic error expansions refine Brent–McMillan numerical analysis. They do not introduce a classical gamma irrationality criterion.。版本 Paris, Journal of Mathematics Research 11 (2019), 60–66, DOI 10.5539/jmr.v11n3p60. The archived copy is arXiv:1809.04342v2.。页码或卷页 9。 [主来源](https://doi.org/10.5539/jmr.v11n3p60)

- 对应研究构件。R94 以已发表的最小项渐近为来源背景。公开工具用独立有理区间验证给定中心的端点、严格嵌套和最小分母。 [连续中心 Bessel 区间](bessel-consecutive-brackets.md)

### 09 · Approximation Of Logarithm, Factorial And Euler Mascheroni Constant Using Odd Harmonic Series

- 版本与身份。local undated 13-pp PDF, author metadata Narinder Kumar Wadhawan and Priyanka Wadhawan; textual identity with arXiv:2511.21102 was verified, but the exact local arXiv revision is not encoded in the PDF. No formal publication located. SHA-256 为 `5da7f8809978b87008046d30dd458e8c0e784b21ae0bcefe1e64d70920b7ffe1`。
- 本机原文定位。\['local PDF pp.11-13, (2.28)-(2.33) and conclusion', 'arXiv:2511.21102 (submitted 26 Nov 2025)'\]
- 核对范围。The local text uses heuristic ≃ substitutions to propose logarithm/factorial/gamma approximations. Its own p.12 reports gamma approximately 0.5736309333 with about 0.6% error, while p.13 subsequently asserts 0.577215664901; it supplies no controlled remainder resolving that conflict. It is not usable as a proof or as an irrationality input.
- 依赖与状态。heuristic replacement of finite sums by integrals / truncated expansion with omitted higher powers / empirical fitted corrections; no rigorous error bound hold-unverified-heuristic
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The undated 13-page local preprint uses approximation signs and replaces finite sums by integrals without a controlled remainder. Its own p.12 reports 0.5736309333 (about -0.6% from gamma), while p.13 later prints 0.577215664901 after further unsupported omissions. No finite certificate or proof input is available.。定位。local PDF pp.11-13, (2.28)-(2.33), p.12 error admission, and conclusion。全卷 13 页。后续条件。A separately proved finite error bound for every approximation/replacement, with the exact local version identified, would be required before a computational interface could be adopted.。
- 复核记录。2026-11-26T19:04:42+08:00。excluded。statement。
- 本次依据。The expression displayed for gamma on physical p.13 is rigorously in (58197/100000, 58198/100000). Use the first 10 atanh terms for log(2), whose tail is at most 1/97629963228, and retain the positive series through n=20, whose tail is at most 1/720000. The installed 100-term Gregory enclosure gives gamma in (576/1000, 579/1000). The intervals are disjoint and the displayed value 0.577215664901 is also excluded.。定位。physical pp. 10--13, (2.25)--(2.33), p.12 stated error admission, and conclusion。全卷 13 页。后续条件。Reopen for mathematical adoption if a version-identified correction supplies the exact expression and a proved remainder.。

### 10 · Approximations to Euler's constant

- 版本与身份。local arXiv:0708.2771v1 (21 Aug 2007), 11 pp; formal article Kh. Hessami Pilehrood and T. Hessami Pilehrood, Mathematical Inequalities & Applications 13(4) (2010), 761-773. Published statement and local theorem were both checked. SHA-256 为 `46d219d527ee9f5cc82f332c80dab55d296bf62e3fd9b115f5a4c41e0d8f62d3`。
- 本机原文定位。\['local arXiv PDF pp.3-5, Theorem 1 and Corollaries 2-6', 'published Mathematical Inequalities & Applications 13(4) (2010), 761-773, Theorems 1-2'\]
- 核对范围。Under explicit integer parameter inequalities, Theorem 1 gives an exact double-integral remainder representation for a transformed linear combination of harmonic/logarithmic approximants to gamma; Theorem 2 gives an explicit geometric error bound. These are convergence-acceleration results, not an irrationality proof.
- 依赖与状态。hypergeometric/binomial transformation / adjoint differential operators and Fubini / positive integral kernel and maximization lemma for the bounds published-scoped-numeric-only
- 复核记录。2026-11-30T19:20:00+08:00。adopted-local。component。
- 本次依据。Published Corollary 3 was reread in the local arXiv copy on physical pp.3--4 and matched to the journal record. It gives the displayed finite transformed \(S_{k+4n}\) form and \(4n(2^4/3^{12})^n\) error. The installed tool retains every logarithm and combines a rational atanh enclosure with that explicit bound.。定位。physical pp.3--4, Theorem 2, Corollaries 2--3; journal pp.763--764。全卷 11 页。后续条件。The tool is a finite logarithmic-linear-form enclosure. An irrationality use needs a common denominator, nonzero scaled form, and a shrinking estimate after that scaling.
- 已采用构件。物理页 3, 4。Exact transformed harmonic/logarithmic form and explicit geometric remainder, with rational logarithm interval arithmetic. [方法说明](transformed-harmonic-gamma-interval.md)。 [math-euler-constant-irrationality](../SKILL.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。已重算 SHA-256 一致。使用 arXiv:0708.2771v1（2007-08-21，11 页）物理 pp.3–4 的 Theorem 2/Corollary 3；正式文献为 Kh. Hessami Pilehrood–T. Hessami Pilehrood, Mathematical Inequalities & Applications 13(4) (2010), 761–773。精确有理重放 n=1、64 项对数包围：published remainder=64/531441，候选 1/2 被排除；仅为有限变换调和/对数区间，非无理性证明。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 exact rational replay of transformed_harmonic_gamma_interval.py at n=1 with 64 log terms passed. The published remainder is 64/531441 and candidate 1/2 is excluded. Scope remains a finite transformed harmonic and logarithmic interval only.

### 11 · Collection of formulae for the Euler constant γ

- 版本与身份。Gourdon–Sebah web manuscript, local 2008-11-11 revision; no peer-reviewed primary version identified. SHA-256 为 `5f854a49dbfd21e88afb962af3141cd33a048cf83c773cebeab925944bf145cf`。
- 本机原文定位。local PDF pp. 1–10 (dated 11 Nov 2008), especially p. 1 integral identities; formula catalogue, not theorem/proof text
- 核对范围。Unrefereed collection of integral, series, product, and continued-fraction formulae for γ; individual identities are not independently proved in this document.
- 依赖与状态。The document attributes individual formulae to its bibliography, but gives no derivations sufficient to audit them here. / Any formula selected for a tool must be rechecked against its cited primary source or independently proved. blocker: bibliography/lead only; do not ingest catalogue formulas as certified skill rules.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。This is a formula catalogue whose listed integral and series identities have no derivations sufficient for theorem-level reuse. It remains a bibliography and context source.。版本 Gourdon--Sebah web manuscript, revision dated 2008-11-11. No refereed primary version was identified.。页码或卷页 10。 [主来源](https://numbers.computation.free.fr/Constants/Gamma/gammaFormulas.pdf)

### 15 · Euler's constant: Euler's work and modern developments

- 版本与身份。Published primary: Jeffrey C. Lagarias, Bull. Amer. Math. Soc. 50 (2013), no. 4, 527–628, doi:10.1090/S0273-0979-2013-01423-X; local copy is arXiv v6 (2013-10-25). SHA-256 为 `f1b94683051164c14cd2f3151cb97599578e7dc4dc64ddb69d0de2198b2c5e81`。
- 本机原文定位。local arXiv:1303.1856v6 pp. 1–3 (Introduction; Conjectures 1.0.1–1.0.2), table of contents pp. 1–2; the γ Diophantine-approximation survey is §3.15
- 核对范围。Historical and modern survey. It records, rather than resolves, the irrationality conjecture and the stronger non-period/transcendence conjecture; its value here is source routing and status control.
- 依赖与状态。Broadly dependent on the cited literature; it is not a self-contained proof source for the surveyed results. / No numerical or proof claim from a survey subsection should be promoted without checking the cited primary paper. held: status/bibliography anchor only; no standalone tool rule extracted.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。Published survey/status source, not a source for an independent callable proof rule. It explicitly records gamma irrationality as unknown and routes numerical/Diophantine material to primary papers.。定位。local arXiv:1303.1856v6 pp.1-3, Conjectures 1.0.1-1.0.2; pp.65-66, section 3.15 and Theorem 3.15.1。全卷 93 页。后续条件。Use only after checking any cited primary theorem; no adoption from this survey.。

### 20 · Fast convergences towards Euler-Mascheroni constant

- 版本与身份。Published primary: Cristinel Mortici, Comput. Appl. Math. 29 (2010), no. 3, 479–491, doi:10.1590/S1807-03022010000300009. SHA-256 为 `877790629d7d786016face917e2ec69476d032f74eeed6a066256982ec0b3985`。
- 本机原文定位。published local PDF pp. 480–485: Lemma 1 (p. 481), Theorem 2 (pp. 482–483), Theorem 3 (pp. 484–485)
- 核对范围。Gives parameterized logarithmic corrections to H_n−log n. In particular, the stated quadratic correction μ_n has lim_{n→∞} n^5(μ_n−γ)=3959/806400; it is an asymptotic acceleration result, not a finite-n certified bound.
- 依赖与状态。Lemma 1 converts a limit for successive differences into an error asymptotic. / The coefficient expansions used in Theorems 2–3 are symbolic power-series computations; their conclusions certify rates/limits, not interval-enclosed errors for a specified finite n. adopted-local — exact rational logarithm argument and the stated quadratic asymptotic seed only. A rigorous digit certificate still needs an independent explicit remainder bound or interval check.
- 复核记录。2026-11-30T21:05:00+08:00。adopted-local。component。
- 本次依据。The re-hashed 13-page published local PDF was read at physical journal pp. 483--485. Theorem 3(vi) gives the displayed quadratic logarithmic correction and \(\lim n^5(\mu_n-\gamma)=3959/806400\), while its proof supplies only a power-series successive-difference asymptotic through Lemma 1. Independent 100-digit arithmetic gives scaled residuals 0.004323681816... at n=10, 0.004849947237... at n=100, 0.004903515558... at n=1000, approaching 3959/806400=0.004909... . This validates the finite formula as a numerical seed, not a finite error certificate.。定位。physical pp. 483--485, Lemma 1, Theorem 3(vi), and equation (5)。全卷 13 页。后续条件。Use an independent directed interval before reporting digits, a sign, a rational-candidate exclusion, or any denominator claim.
- 已采用构件。物理页 483--485。The exact \(H_n+\log(R_n/n)\) seed and its source-stated fifth-order asymptotic only. [方法说明](mortici-quadratic-asymptotic-seed.md)。

### 27 · On Euler's Constant

- 版本与身份。Local title page: Michel Waldschmidt, “On Euler’s Constant”, 2 Mar 2023, 77 slides; no formal publication/citable theorem article verified. SHA-256 为 `9923178a710a579e853d37f47bafbdc8bc295371cd030ddfdd281c34a01cc7ba`。
- 本机原文定位。08:G50; local slides 1, 37–38; https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/EulerConstant.pdf
- 核对范围。Actual local item is a 77-slide lecture note dated 2 Mar 2023. Its “Irrationality of Euler’s constant” slide labels irrationality a conjecture and reports only computational continued-fraction data plus a lower bound on a hypothetical denominator.
- 依赖与状态。numerical continued-fraction computation/OEIS data / cited surveys and known transcendence results held — status/reference source only; numerical observations and a conditional denominator lower bound are not a proof mechanism.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。77-slide lecture/status presentation. It labels irrationality a conjecture; the displayed continued fraction and hypothetical-denominator lower bound are reported numerical results, not a reproducible derivation in this source.。定位。local slides 1 and 37-38, especially slide 38 'Irrationality of Euler's constant'。全卷 77 页。后续条件。Consult the cited primary computation before adding a numerical or continued-fraction method.。

### 35 · Precise error estimate of the Brent–McMillan algorithm for the computation of Euler's constant

- 版本与身份。Jean-Pierre Demailly, Moscow Journal of Combinatorics and Number Theory 7(4) (2017), 271–306; local copy is HAL hal-01377144v2, submitted 2016-10-08, hash-verified (663,032 bytes). SHA-256 为 `54e02390d45d08dd2962a57349c37bea8cee67d959dfe43c94f1618620c783d6`。
- 本机原文定位。local HAL cover leaf (hal-01377144v2); article p. 1, abstract and (0.1)–(0.3)
- 核对范围。A rigorous error analysis for a numerical algorithm computing γ via I_0, K_0 and an optimally truncated divergent expansion. It supplies no irrationality criterion and no Diophantine-height bound; its role is numerical evaluation only.
- 依赖与状态。Bessel identities for I_α and K_0 and Γ′(n+1)=(H_n−γ)n! (article p. 1) / Hankel integral for 1/Γ and the paper's asymptotic/error analysis / formal statement/version check only formal-version-citation-checked; numerical-error tool only
- 复核记录。2026-11-30T23:29:22+08:00。adopted-local。component。
- 已采用构件。adopted-local; finite directed numerical enclosure only. SHA identity was rehashed against the author-hosted HAL v2 manuscript; preprint dependency is the same text, not a new irrationality criterion.。 [math-euler-constant-irrationality](../../math-euler-constant-irrationality/references/demailly-b3-directed-enclosure.md)
- 采用范围。HAL hal-01377144v2 (submitted 2016-10-08); Moscow J. Combin. Number Theory 7(4) (2017), 271-306。物理页 article p.4 / PDF physical p.6, equations (0.18)-(0.20); normalization (0.1)-(0.6)。 [主来源](https://hal.science/hal-01377144v2)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。citation。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。正式发表版本仅作版本/题录核对：Demailly, Moscow J. Combinatorics and Number Theory 7(4) (2017), 271--306；本机为 HAL hal-01377144v2（2016-10-08），663,032 bytes，重算 SHA-256 一致。PDF 物理页 6 标明 (0.18)--(0.20) 的截断误差；不把它作为 γ 无理性判据。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 rehashed the available 663032-byte HAL hal-01377144v2 PDF (27 physical pages); the current source-scope record retains Demailly, Moscow Journal of Combinatorics and Number Theory 7(4) (2017), 271--306, and limits it to numerical truncation-error context. It is not an Euler-gamma irrationality criterion.

### 36 · Ramanujan and Euler's constant

- 版本与身份。Richard P. Brent, CARMA Workshop presentation, 2010-07-08; local slide deck hash-verified (875,255 bytes); no journal article citation is present on the PDF. SHA-256 为 `ca538695d44f536b6309d5289177e8e834ae1942a201bbc537c8b601cbe2e74a`。
- 本机原文定位。local PDF slide 2 (Motivation; γ=−Γ′(1) and open-status statement); slides 62–64 (Conclusion)
- 核对范围。This is a 2010 workshop presentation surveying computation and Ramanujan-related formulas. It explicitly states that irrationality/transcendence of γ was not known; it is not a primary proof source or a new irrationality criterion.
- 依赖与状态。presentation-level review of continued fractions and computation rather than a self-contained theorem/proof dependency presentation-audited; background only, no proof component selected

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The slides survey Ramanujan-related formulas and computational history and explicitly retain the open status of irrationality. They are not a proof-bearing primary source.。版本 Brent, CARMA Workshop presentation, 8 July 2010. The local 66-page slide deck is the checked source.。页码或卷页 66。 [主来源](https://maths-people.anu.edu.au/~brent/pd/Euler_CARMA_10.pdf)

### 47 · Some new algorithms for high-precision computation of Euler's constant

- 版本与身份。Formal citation and DOI checked; local file is a later author-hosted one-page abstract, not the 1980 full text. SHA-256 为 `e4290e83059ffd586850d06c1b474b93d7dc22bf2362abe946e04bc6593da7dc`。
- 本机原文定位。Local author-hosted PDF p.1 only (explicitly an abstract/comments page). Formal article: Math. Comp. 34 (1980), 305-312, DOI 10.1090/S0025-5718-1980-0551307-4.
- 核对范围。The available local source reports algorithms for high-precision computation and conditional continued-fraction denominator lower bounds if gamma or exp(gamma) is rational. It is numerical/computational evidence and does not establish irrationality; the full formal article was not present in the audited local PDF.
- 依赖与状态。Only the abstract-level Bessel-function algorithm and computed regular continued fractions are locally verified. Any exact algorithmic theorem, error bound, or reproduction step must be checked against the 1980 primary article before use. held-version-only
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The local PDF is explicitly a one-page author-hosted abstract/comments sheet, not the 1980 article. It reports the Bessel algorithm and conditional denominator statement but contains no definitions, error theorem, or proof that could be replayed safely.。定位。local PDF p.1 only, abstract/comments and reference [2]。全卷 1 页。后续条件。Obtain and inspect the complete Brent--McMillan Math. Comp. 34 (1980), 305-312 primary article before extracting an algorithmic component; existing modern Brent--McMillan sources remain the usable route.。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The local one-page abstract is now linked to the recovered eight-page published scan. Equations (2) and (5)--(10) give a distinct B1 recurrence with the one-sided infinite-sum error 0 < U(n)/V(n)-gamma < pi exp(-4n) for every integer n >= 1. The new exact finite-tail mode uses increasing harmonic weighted averages, a positive-series tail, exact atanh logarithm bounds, and a positive exponential partial sum. It produced a positive rational n=2 interval containing gamma in an independent 100-digit check. The numerical mode also passed n=1,2,3 crosschecks and rejects n=0. The author erratum corrects only B3 equation (17), leaving the B1 equations unchanged.。定位。local abstract physical p.1; recovered published scan physical pp. 306--307, equations (2), (5)--(10); author erratum page, correction after equation (17) on published p.310。全卷 1 页。后续条件。The finite B1 interval supports finite numerical and denominator statements. An irrationality argument still needs a separate infinite-index arithmetic condition or integer linear-form route.。
- 已采用构件。物理页 1。用 B1 严格模式的正级数尾界和有理对数包围认证有限区间。原文的一侧误差用于无限商，B3 是独立的区间路线。 [方法说明](brent-mcmillan-b1-1980.md) · [math-euler-constant-irrationality](../SKILL.md)。

- 复核记录。2026-12-02T15:30:32+08:00。adopted-local。component。
- 复核处置。2026-12-02T15:30:32+08:00。adopted-component-rechecked。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。台账身份为一页摘要，实际复查用已恢复的正式八页扫描和作者勘误。核对期刊页 306–307 的 B1 式 (2)、(5)–(10)；分开记录改正式 (17) 的 B3 勘误。n=2、尾项索引 12 的 B1 严格模式实际给出有理包围，包含正级数尾界及原式误差界。 [正式版](https://doi.org/10.1090/S0025-5718-1980-0551307-4)。

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。沿用一页摘要与正式扫描的版本区分，重放 B1 正式版期刊页 306–307 的 n=2、尾项索引 12 有理包围。 [正式版](https://doi.org/10.1090/S0025-5718-1980-0551307-4)。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。Brent–McMillan, Mathematics of Computation 34 (1980) 305–312，DOI 10.1090/S0025-5718-1980-0551307-4；正式扫描第306–307页 B_1 的 (2),(5)–(10)。复跑 n=2,N=12 的严格分数区间和正尾界 4586117/815872833450675000；范围仅 B_1 有限区间。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。Brent–McMillan, Mathematics of Computation 34 (1980) 305–312，DOI 10.1090/S0025-5718-1980-0551307-4；正式扫描第306–307页 B_1 的 (2),(5)–(10)。R71 实际复跑 n=2,N=12 成功，严格分数区间和正尾界 4586117/815872833450675000；范围仅 B_1 有限区间。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。R72 reran brent_mcmillan_b1.py 2 --rigorous --tail-index 12 --exp-terms 80 --log-digits 40 successfully, including positive-series tail upper bound 4586117/815872833450675000. Scope is the finite B1 interval only.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 replay of brent_mcmillan_b1.py at n=2 with rigorous tail settings passed. The positive-series tail upper bound is 4586117/815872833450675000. Scope remains the finite B1 interval only.

### 51 · The Euler constant: γ

- 版本与身份。Local 8-page web essay, not a refereed research-paper version; PDF metadata title gamma.dvi and date 2004-04-14. No formal-paper citation claimed. SHA-256 为 `ea06221f4c4c4076a28d845aedb0713f26ddac681276d5361bd51f87d9896e3e`。
- 本机原文定位。04:P03a; local PDF pp. 1–8 (Gourdon–Sebah, dated 2004-04-14)
- 核对范围。Expository/computational note only: defines γ, records bounds and algorithms. Its formula (7) labels the Brent–McMillan O(e^{-8n}) remainder as empirical, and it explicitly says irrationality/transcendence of γ is unknown; it supplies no irrationality criterion.
- 依赖与状态。Euler–Maclaurin expansion, exponential-integral and Bessel-function algorithms; formula (7) is attributed to Brent–McMillan but explicitly not proved in this note. held — retain solely as historical computation/background, not as a proof or a source of a certified γ irrationality tool.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。Unrefereed 8-page 2004 web essay. It presents computation history and formulas but calls the Brent--McMillan O(exp(-8n)) term empirical rather than proving it; it itself preserves the open irrationality/transcendence status.。定位。local PDF pp.4-6, formulas (5)-(7) and explicit empirical qualification of (7); pp.7-8 computation record/references。全卷 8 页。后续条件。For certified computation use the already checked Brent--Johansson/Demailly primary error analyses, not this exposition.。

## 积分、级数、分数部分与判据

### 02 · A family of criteria for irrationality of Euler's constant

- 版本与身份。Marc Prévost，arXiv:math/0507231v1, 15 pp; no formal publication was located in the checked primary/index sources. SHA-256 为 `2751e941f6c44c0c6a7823e97a10a9614253f5d6ad0d9763ddfe33a1dceb400c`。
- 本机原文定位。\['local arXiv PDF p.5, Theorems 1-2; p.6, Theorem 3; p.12, proof', 'arXiv:math/0507231v1 (12 Jul 2005)'\]
- 核对范围。For 0&lt;=m&lt;=n, gamma=A_{n,m}-L_{n,m}+J_{n,m}; Theorem 2 makes rationality equivalent to the stated fractional-part identity, and Theorem 3 says that {d_n(-1)^m L_{n,m}}&gt;=0.707^n infinitely often for one fixed m implies irrationality. The observed n&lt;=1000 data/density language is explicitly only numerical suggestion.
- 依赖与状态。Padé approximation to log(u)/(1-u) / positivity/total monotonicity of the integral remainder J_{n,m} / Rosser-Schoenfeld LCM bound d_n&lt;=exp(1.039n) preprint-scoped-conditional

- 可调用工具。[Prévost 参数族的有限分母排除](../../math-sondow-log-fractional-certificate/references/prevost-legendre-fractional-gate.md)。对给定 `n,m` 计算严格有理余项界与对数分数部分。

- 复核记录。2026-12-02T15:30:32+08:00。adopted-local。component。
- 复核处置。2026-12-02T15:30:32+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@45d5dc95e60947efc4bdf67c6261adccadad9bc73cc8ac7cdf584d4db19d4910。
- 处置依据。实际依赖的 Prévost 作者稿为 arXiv:math/0507231v1，核对物理页 5–6 的命题与页 12 的论证。n=4、m=1 的有理复算得 dₙ=12、严格余项上界 81/17920，排除既约分母整除 12 的情形。引文保留 v1 与期刊版本的区别。 [作者稿](https://arxiv.org/abs/math/0507231v1)。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@b01fb87e208c3657f37351d7c880ac75dea07ef55325c53719ff60fe940cce26。
- 处置依据。Prévost, arXiv:math/0507231v1，本地 PDF 第5–6页 Theorems 1–3、 第12页证明；复跑 n=4,m=1,terms=24，d_n=12 且严格余项上界 81/17920，认证只排除约分分母整除12的 gamma 候选，不推出无理性。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@44cad3a659dbe0d4c7812e6e282d30ca8f1f48cd64ad9c120fd43fb2e977115a。
- 处置依据。Prévost, arXiv:math/0507231v1，本地 PDF 第5–6页 Theorems 1–3、 第12页证明；R71 实际复跑 n=4,m=1,terms=24 成功，d_n=12 且严格余项上界 81/17920，认证只排除约分分母整除12的 gamma 候选，不推出无理性。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@e9fed760840c541ab0f4d6f865f2ed2bd78c5512a6271ca490f6781a18f84307。
- 处置依据。R72 reran prevost_pade_rational_interval.py 4 1 --log-terms 24 successfully: d_n=12, signed J enclosure [-27/71680,0], and a strict finite interval for gamma. This excludes only the stated finite denominator class; it does not prove irrationality.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@ab50ad77c35b3b98c965f264d58e49146f8bca5ebdb967a11668787975a4a7b9。
- 处置依据。R73 replay of prevost_pade_rational_interval.py at n=4,m=1 with 24 log terms passed. It produced d_n=12 and signed J enclosure [-27/71680,0]. Scope remains the stated finite denominator class only.

### 03 · A Hypergeometric Approach, Via Linear Forms Involving Logarithms, to Irrationality Criteria for Euler's Constant

- 版本与身份。local arXiv:math/0211075v4 (29 Apr 2009), 7 pp; formal version verified as Jonathan Sondow, with appendix by Sergey Zlobin, Math. Slovaca 59(3) (2009), 307-314. SHA-256 为 `a709a732b9101326b55fa927d265ccbb8232960ae74fa22fbd6626bcf51b1517`。
- 本机原文定位。\['local PDF p.2, Theorem 1; pp.3-5, Lemmas 1-3 and proof', 'published Math. Slovaca 59(3) (2009), 307-314, Theorem 1, doi:10.2478/s12175-009-0127-2'\]
- 核对范围。For its defined positive integer S_n and hypergeometric integral I_n, the fractional-part equality {log S_n}=d_{2n}I_n for some n (equivalently eventually all n) is equivalent to rationality of gamma. Irrationality is equivalent to failure at every positive n, or failure for infinitely many n. A rigorously certified failure at a single n excludes certain denominators only.
- 依赖与状态。Thomae transformation and the hypergeometric-to-series identity / partial-fraction linear forms in 1,gamma,logarithms / double-integral equality / Sondow's 2003 Beukers-integral criterion published-scoped-conditional
- 调用入口。[有理核的线性形式](../../math-sondow-log-fractional-certificate/references/rational-kernel-linear-form.md)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@afd8fc34989a4695b0541056eabc834035a6b56dfa0ea1c68f5d9919146a1391。
- 处置依据。Proposition 1, Lemmas 2--3, and Theorem 1 were reread. They supply the installed conversion from rational kernels to linear forms and retain the source fractional-part condition for any irrationality inference.。版本 Sondow with Zlobin, Mathematica Slovaca 59(3) (2009), 307--314. Local text is arXiv:math/0211075v4.。页码或卷页 7。 [主来源](https://doi.org/10.2478/s12175-009-0127-2)

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:28:53+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@82cdab62becea4894e1b9a64b832191a3a9a31d6be5036ef47d689d528823660。
- 处置依据。保留 γ 证书的实际算术和原 q 对数 CLI，规范 q 对数说明移至 q 级数入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:37:44+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:37:44+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@45d5dc95e60947efc4bdf67c6261adccadad9bc73cc8ac7cdf584d4db19d4910。
- 处置依据。补入孤立首列的有限必要整除，沿用原有 Sondow 余项及盒约束。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:54:29+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@b01fb87e208c3657f37351d7c880ac75dea07ef55325c53719ff60fe940cce26。
- 处置依据。核对局部调和极点抵消与原分数部条件各自所需输入。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T17:21:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@44cad3a659dbe0d4c7812e6e282d30ca8f1f48cd64ad9c120fd43fb2e977115a。
- 处置依据。核对半截核的整除、取模及原分数部判据的适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T18:08:08+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@e9fed760840c541ab0f4d6f865f2ed2bd78c5512a6271ca490f6781a18f84307。
- 处置依据。核对完整端点的整除、层差及对数判据的各自条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T19:04:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@ab50ad77c35b3b98c965f264d58e49146f8bca5ebdb967a11668787975a4a7b9。
- 处置依据。登记相邻 Padé 系数系统、局部可解性及公分母边界。此条沿用该来源既有版本、定位及数学用途。

### 04 · Metrical irrationality results related to values of the Riemann zeta-function

- 版本与身份。Jaroslav Hančl and Simon Kristensen, arXiv:1802.03946v1, 12 Feb 2018, 19 pp. The local file is a preprint and no formal publication is asserted here. SHA-256 为 `6f0ff21275b0c347c0b6dc9665860b13906b12ca766a3f12587301aac70b36d9`。
- 本机原文定位。07:EXT-0003; physical PDF pp. 11--15, factorial-truncation proof chain, Corollary 4.2, and its immediately following numerical-warning paragraph; https://arxiv.org/abs/1802.03946
- 核对范围。For the factorial-truncated sequence \(A_N\) in Corollary 4.2, the source proves only the conditional implication that an irrational accumulation point or infinitely many accumulation points imply irrationality of γ. Its own next paragraph says finite numerical experimentation has the same defect as experimenting directly on γ.
- 依赖与状态。The preceding factorial-truncation proof and the fractional-part contradiction in physical PDF pp. 11--14, together with the stated Corollary 4.2 condition. adopted-local — exact finite rational residue generation only. It supplies neither the requisite global accumulation property nor an unconditional γ irrationality proof.
- 已采用构件。有限阶乘截断以分治有理数加法求值。 [阶乘截断条件残数](hancl-kristensen-factorial-fractional-criterion.md)
- 复核记录。2026-11-30T19:28:33+08:00。adopted-local。component。

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。核对 Hančl–Kristensen arXiv:1802.03946v1 推论 4.2。以有理数复算 n=1 和 n=2 的余数 0 与 1/35。累积点条件须另作无限序列证明。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。Hančl–Kristensen, arXiv:1802.03946v1，第11–15页 Corollary 4.2。复跑 exact max-n=2：n=1 残量为0/1，n=2 残量为1/35；仅为这两个有限残量，未外推无限序列。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。Hančl–Kristensen, arXiv:1802.03946v1，第11–15页 Corollary 4.2。R71 实际复跑 exact max-n=2 成功：n=1 残量为0/1，n=2 残量为1/35；仅为这两个有限残量，未外推无限序列。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。R72 reran hancl_kristensen_gamma_residue.py --max-n 2 --exact successfully: N=1 residue 0/1 and N=2 residue 1/35. These are two finite residues only, with no infinite-sequence inference.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 exact replay of hancl_kristensen_gamma_residue.py through N=2 passed. The residues are 0/1 at N=1 and 1/35 at N=2. Scope remains two finite residues only.

### 06 · An Infinite Product for e^gamma via Hypergeometric Formulas for Euler's Constant, gamma

- 版本与身份。local undated 5-pp manuscript matching Jonathan Sondow's arXiv:math/0306008 e-print; no formal journal publication located in the checked author/arXiv records. Local proofs (pp.2-4) were read. SHA-256 为 `fdd39a1c718c1fa5f3a2f7999951afc495c815d4a1cf972df61f6d70ddf0e4a9`。
- 本机原文定位。\['local PDF p.1, product (2); pp.2-4, four proofs', 'arXiv:math/0306008 (31 May 2003)'\]
- 核对范围。Establishes the displayed binomial-coefficient infinite product for e^gamma and hypergeometric/integral representations. It provides representations and numerical evaluation routes, not an irrationality statement for gamma or e^gamma.
- 依赖与状态。Thomae hypergeometric transformation / digamma integral / beta integral / double-integral representation of gamma preprint-scoped-representation-only

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The local proof pages establish an infinite product for exp(gamma) and related hypergeometric representations. They supply no integer-form decay or irrationality conclusion.。版本 Sondow, arXiv:math/0306008, 2003. No journal version was verified.。页码或卷页 5。 [主来源](https://arxiv.org/abs/math/0306008)

### 07 · An irrationality measure for Liouville numbers and conditional measures for Euler's constant

- 版本与身份。local arXiv:math.NT/0307308 (23 Jul 2003), 12 pp; no formal journal publication located in the checked author/arXiv records. Local conditional proof chain checked at pp.7-11. SHA-256 为 `a91aebbac1ee54ae0acb6d24b44d68f5b4d658d86e0ea88eba6a6c0e416c0ab8`。
- 本机原文定位。\['local PDF p.8, Theorem 1; p.9, Theorem 3; pp.10-11, conditional exponent results', 'arXiv:math.NT/0307308 (23 Jul 2003)'\]
- 核对范围。Theorem 1 conditionally concludes that gamma is irrational and has irrationality base beta(gamma)&lt;=2e if lim_n log(log S_n)/n=0; later results impose other explicit hypotheses and, in places, additionally assume gamma irrational. The paper offers numerical evidence for hypotheses, not their proof.
- 依赖与状态。Sondow's Beukers-integral criterion d_{2n}I_n={log S_n} / Stirling and prime-number-theorem asymptotics / conditional approximation lemmas for irrationality bases/exponents preprint-scoped-conditional

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The gamma statements are conditional on unproved asymptotic premises for the specified fractional-part quantities. The source provides no unconditional irrationality result or finite component for the present routes.。版本 Sondow, An irrationality measure for Liouville numbers and conditional measures for Euler's constant, arXiv:math/0307308.。页码或卷页 12。 [主来源](https://arxiv.org/abs/math/0307308)

### 12 · Criteria for Irrationality of Euler's Constant

- 版本与身份。Published primary: Jonathan Sondow, Proc. Amer. Math. Soc. 131 (2003), no. 11, 3335–3344, doi:10.1090/S0002-9939-03-07081-3; local copy is arXiv v2 (2002-10-04). SHA-256 为 `45e9d7788c6f71643ea2f39f7572cff5f5eced8f1947d144b5329b3d4ddfcd0f`。
- 本机原文定位。local arXiv:math.NT/0209070v2 pp. 1–3 (definitions and statement), pp. 4–10 (Theorems 1, 4, 5; Lemma 3), pp. 12–14 (combinatorial appendix)
- 核对范围。For the explicitly defined Beukers-type integral I_n and integer S_n, proves {log S_n}=d_{2n} I_n for one n iff for all sufficiently large n iff γ is rational; Corollary 6 gives the stated infinitely-often fractional-part sufficient condition for irrationality.
- 依赖与状态。Beukers/Apéry integrals are motivation, not a transferred irrationality theorem. / The local proof evaluates I_n (Theorem 1), uses d_{2n}A_n∈Z and 0&lt;d_{2n}I_n&lt;1 (Lemma 3), then proves the equivalence (Theorems 4–5); the appendix proves the needed combinatorial identity. candidate: exact finite-n criterion/linear-form audit component; it is conditional and does not prove γ irrational without verifying its fractional-part premise.
- 复核记录。2026-12-01T08:13:34+08:00。adopted-local。component。
- 已采用构件。Use the finite integer coefficient formula to evaluate normalized valuation moments and the weight of a marked prime power on the actual support. Independently rechecked the coefficient formula. All moments and fits are for explicit finite inputs。 [math-sondow-log-fractional-certificate](../../math-sondow-log-fractional-certificate/references/finite-prime-moments.md)
- 采用范围。arXiv:math/0209070v2 (2002-10-04), corresponding published article Proc. Amer. Math. Soc. 131 (2003), 3335–3344。物理页 2–3, definitions (2)–(3); 6, Theorem 1。 [主来源](https://arxiv.org/abs/math/0209070v2)

- 复核记录。2026-12-02T15:30:32+08:00。adopted-local。component。
- 复核处置。2026-12-02T15:30:32+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@45d5dc95e60947efc4bdf67c6261adccadad9bc73cc8ac7cdf584d4db19d4910。
- 处置依据。核对 Sondow 2003 正式版、arXiv v2 与定义 (2)–(3) 和定理 1。重跑 prime-moments 正例，n=4 的总权重为 58800 且 Eν₂=13/21，n=6 的总权重为 25613280 且 Eν₃=69/88。复查范围为有限系数和素数矩。 [正式版](https://doi.org/10.1090/S0002-9939-03-07081-3)。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@b01fb87e208c3657f37351d7c880ac75dea07ef55325c53719ff60fe940cce26。
- 处置依据。Sondow, Proc. AMS 131 (2003) 3335–3344，DOI 10.1090/S0002-9939-03-07081-3；本地 arXiv:math.NT/0209070v2 第1–3页定义、第6页 Theorem 1。复跑有限 n=4,6 的精确整数权重与 p=2,3,5 赋值矩；输出明确无极限律、无无理性结论。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@44cad3a659dbe0d4c7812e6e282d30ca8f1f48cd64ad9c120fd43fb2e977115a。
- 处置依据。Sondow, Proc. AMS 131 (2003) 3335–3344，DOI 10.1090/S0002-9939-03-07081-3；本地 arXiv:math.NT/0209070v2 第1–3页定义、第6页 Theorem 1。R71 实际复跑有限 n=4,6 的精确整数权重与 p=2,3,5 赋值矩成功；输出明确无极限律、无无理性结论。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@e9fed760840c541ab0f4d6f865f2ed2bd78c5512a6271ca490f6781a18f84307。
- 处置依据。R72 reran the finite Sondow prime-moment fixture for n=4,6 and p=2,3,5 successfully: total weights 58800 and 25613280, with E nu_2=13/21 at n=4 and E nu_3=69/88 at n=6. The output expressly makes no limiting-law or irrationality claim.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-sondow-log-fractional-certificate@ab50ad77c35b3b98c965f264d58e49146f8bca5ebdb967a11668787975a4a7b9。
- 处置依据。R73 replay of the Sondow finite prime-moment fixture at n=4,6 and p=2,3,5 passed. Total weights are 58800 and 25613280, with E nu_2=13/21 at n=4 and E nu_3=69/88 at n=6. Scope remains finite exact weighted moments only.

### 13 · Double Integrals for Euler's Constant and ln(4/Pi) and an Analog of Hadjicostas's Formula

- 版本与身份。Published primary: Jonathan Sondow, Amer. Math. Monthly 112 (2005), no. 1, 61–65, doi:10.2307/30037385 (also doi:10.1080/00029890.2005.11920168); local copy is a 2004 manuscript. SHA-256 为 `377b57366d0d7706de81b7dff50d514ea8aaa7e6ab3903fdf90386489712a04f`。
- 本机原文定位。local manuscript p. 1, equations (2)–(3) (double integrals for γ and log(4/π)); pp. 4–5, Theorem 1 and proof of the analytic-continuation identity
- 核对范围。Proves γ=∫_\[0,1\]^2 (1−x)/((1−xy)(−log(xy))) dxdy, alongside the alternating analogue for log(4/π); its final theorem concerns a ζ* integral identity, not an irrationality result for γ.
- 依赖与状态。Termwise integration/geometric expansion and the standard Γ(s)ζ*(s) integral in local pp. 4–5. / The article explicitly describes Beukers integrals only as analogy; no transfer of Apéry irrationality is established. candidate: validated integral-representation component; not an irrationality certificate.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The double-integral representation of gamma and the zeta-star identity are representations and numerical-analysis context. The source gives no denominator, nonvanishing, or decay argument for irrationality.。版本 Sondow, American Mathematical Monthly 112 (2005), 61–65, DOI 10.1080/00029890.2005.11920168. The archived copy is a 2004 manuscript.。页码或卷页 6。 [主来源](https://doi.org/10.1080/00029890.2005.11920168)

### 14 · Euler's constant, q-logarithms, and formulas of Ramanujan and Gosper

- 版本与身份。Published primary: Jonathan Sondow and Wadim Zudilin, Ramanujan J. 12 (2006), no. 2, 225–244, doi:10.1007/s11139-006-0075-1; local file is arXiv v1 (2003-04-02), described by the authors as an extended preprint. SHA-256 为 `80b8fdd56e422cb559f4e0dda4fb38e81eaa512f976ec7285a0918252fa04342`。
- 本机原文定位。local arXiv:math/0304021v1 pp. 1–2 (q-log definition and prior linear form), pp. 4–8 (Lemmas 1–7), p. 9 (Theorem 2 rationality criterion); published pagination may differ
- 核对范围。For its explicitly defined I_{n,m}, L_{n,m} and range 2^(n−1)≤m≤2^(n+1), proves the stated fractional-part equality d_{2n}L_{n,m} mod 1 = d_{2n}I_{n,m}; develops q=2/3 formulae and asymptotics. It does not assert an unconditional irrationality proof for γ.
- 依赖与状态。The local proof derives the representation through Lemmas 1–7, then invokes the prime-number-theorem growth of d_N to ensure 0&lt;d_{2n}I_{n,m}&lt;1 (p. 9). / It explicitly builds on Sondow's earlier criteria; its q&gt;3 damping obstruction is Lemma 14 (local pp. 22–23). q-对数值和几何指数尾可用有理区间计算。分数部分判据保留指标范围、整数性和渐近前提。
- 调用入口。[q-对数路线](../../math-sondow-log-fractional-certificate/references/q-logarithm-path.md)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@afd8fc34989a4695b0541056eabc834035a6b56dfa0ea1c68f5d9919146a1391。
- 处置依据。The reread q-logarithm identities and finite rational-function series support the installed directed finite interval branch. The fractional-part criterion retains its index, integrality, and asymptotic hypotheses.。版本 Sondow--Zudilin, The Ramanujan Journal 12(2) (2006), 225--244. Local text is arXiv:math/0304021v1.。页码或卷页 23。 [主来源](https://doi.org/10.1007/s11139-006-0075-1)

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:28:53+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@82cdab62becea4894e1b9a64b832191a3a9a31d6be5036ef47d689d528823660。
- 处置依据。保留 γ 证书的实际算术和原 q 对数 CLI，规范 q 对数说明移至 q 级数入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:37:44+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:37:44+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@45d5dc95e60947efc4bdf67c6261adccadad9bc73cc8ac7cdf584d4db19d4910。
- 处置依据。补入孤立首列的有限必要整除，沿用原有 Sondow 余项及盒约束。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:54:29+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@b01fb87e208c3657f37351d7c880ac75dea07ef55325c53719ff60fe940cce26。
- 处置依据。核对局部调和极点抵消与原分数部条件各自所需输入。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T17:21:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@44cad3a659dbe0d4c7812e6e282d30ca8f1f48cd64ad9c120fd43fb2e977115a。
- 处置依据。核对半截核的整除、取模及原分数部判据的适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T18:08:08+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@e9fed760840c541ab0f4d6f865f2ed2bd78c5512a6271ca490f6781a18f84307。
- 处置依据。核对完整端点的整除、层差及对数判据的各自条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T19:04:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@ab50ad77c35b3b98c965f264d58e49146f8bca5ebdb967a11668787975a4a7b9。
- 处置依据。登记相邻 Padé 系数系统、局部可解性及公分母边界。此条沿用该来源既有版本、定位及数学用途。

### 21 · Generalizations of Guillera-Sondow's double integral formulas

- 版本与身份。Local PDF header: arXiv:math/0606287v3 \[math.NT\], 19 Aug 2006; author’s page labels it a preprint (no journal version verified). SHA-256 为 `3a46cdd2f9c24953f866d0127385d40a7ef46b016de791945bac7f60c78d6e30`。
- 本机原文定位。07:EXT-0016; local pp. 1–3, Theorems 1–4; https://arxiv.org/abs/math/0606287
- 核对范围。Actual local statement: Zlobin proves m-fold integral identities (Theorems 3–4) expressing them through the Lerch transcendent; gamma and log(4/pi) occur only as special representations. This is an analytic-representation source, not an irrationality theorem.
- 依赖与状态。Lerch transcendent Phi and its shift/differentiation identities (local (1)–(2)) / Guillera–Sondow double-integral formulas cited as the m=2 antecedent held — retain only for verified integral/Lerch identities; no integer coefficients, denominator clearing, or nonzero shrinking linear form is supplied.
- 调用入口。[高维正积分](../../math-sondow-log-fractional-certificate/references/double-integral-extensions.md)
- 复核记录。2026-11-26T18:11:16+08:00。scoped-reference。statement。
- 本次依据。The full preprint proof of the m-dimensional Lerch identities and the gamma positive-integral specialization is already source-pinned in the installed math-sondow-log-fractional-certificate reference. It is a representation/positive-kernel interface, not an irrationality criterion.。定位。local arXiv:math/0606287v3 pp.1-2, Theorems 3-4; p.3, Example 2; pp.3-5, proof via simplex substitution and analytic continuation。全卷 6 页。后续条件。Existing interface only: any later denominator or irrationality use needs a separately derived finite rational/integer transform, nonvanishing, and shrinking bound.。

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@afd8fc34989a4695b0541056eabc834035a6b56dfa0ea1c68f5d9919146a1391。
- 处置依据。Theorems 1--4 and their Lerch-transcendent hypotheses were reread. They support the installed integral-representation branch only and provide no arithmetic clearing, nonzero form, or irrationality deduction.。版本 Zlobin, arXiv:math/0606287v3, 2006. No journal version was verified.。页码或卷页 6。 [主来源](https://arxiv.org/abs/math/0606287v3)

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:28:53+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@82cdab62becea4894e1b9a64b832191a3a9a31d6be5036ef47d689d528823660。
- 处置依据。保留 γ 证书的实际算术和原 q 对数 CLI，规范 q 对数说明移至 q 级数入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:37:44+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:37:44+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@45d5dc95e60947efc4bdf67c6261adccadad9bc73cc8ac7cdf584d4db19d4910。
- 处置依据。补入孤立首列的有限必要整除，沿用原有 Sondow 余项及盒约束。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:54:29+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@b01fb87e208c3657f37351d7c880ac75dea07ef55325c53719ff60fe940cce26。
- 处置依据。核对局部调和极点抵消与原分数部条件各自所需输入。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T17:21:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@44cad3a659dbe0d4c7812e6e282d30ca8f1f48cd64ad9c120fd43fb2e977115a。
- 处置依据。核对半截核的整除、取模及原分数部判据的适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T18:08:08+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@e9fed760840c541ab0f4d6f865f2ed2bd78c5512a6271ca490f6781a18f84307。
- 处置依据。核对完整端点的整除、层差及对数判据的各自条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T19:04:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@ab50ad77c35b3b98c965f264d58e49146f8bca5ebdb967a11668787975a4a7b9。
- 处置依据。登记相邻 Padé 系数系统、局部可解性及公分母边界。此条沿用该来源既有版本、定位及数学用途。

### 22 · Integrals Over Polytopes, Multiple Zeta Values and Polylogarithms, and Euler's Constant

- 版本与身份。Local PDF header: arXiv:0705.0732v2, 24 Sep 2007. Primary published record verified: DOI 10.1134/S0001434608090290 (Pleiades/Mathematical Notes abstract). SHA-256 为 `2616bacbf889626c530c62fed01ed3551537d1ea13d4a5e8592c182beff11c5f`。
- 本机原文定位。04:P10; local pp. 1, 5–6, 11–12; https://arxiv.org/abs/0705.0732; https://doi.org/10.1134/S0001434608090290
- 核对范围。Actual local Theorem 1 expresses triangle integrals as integer linear combinations of MZVs and polynomials in zeta values; Proposition 2 gives gamma as an integral involving generalized binomial coefficients. The gamma material is representational, while the MZV application includes explicitly conditional algebraic-independence reasoning.
- 依赖与状态。multiple-zeta identities proved from the triangle integral (local Lemma 1/Theorem 1) / Sondow 2003 criterion/integral formulas are cited for the separate gamma approximation discussion / the conditional part depends on algebraic independence of pi,zeta(3),zeta(5),... held — usable as a cited integral/MZV source only; it provides no gamma integer-form irrationality certificate and its conditional claims must retain their hypothesis.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。The verified polytope-integral and generalized-binomial representation of gamma is useful provenance, but it supplies neither common-denominator integer forms nor an irrationality criterion. The MZV algebraic-independence discussion is explicitly conditional.。定位。physical pp. 1, 5--6, 11--12; Theorem 5 and Propositions 1--2; arXiv:0705.0732v2; published Mathematical Notes DOI 10.1134/S0001434608090290。全卷 19 页。后续条件。For any new use, separately prove a same-scaling arithmetic form, a nonzero statement, and decay after that scaling; retain every stated MZV algebraic-independence hypothesis.。

### 25 · New Vacca-Type Rational Series for Euler's Constant and Its "Alternating" Analog ln(4/Pi)

- 版本与身份。Local PDF header: arXiv:math/0508042v1, 1 Aug 2005. Published version verified from the author bibliography: Additive Number Theory, Springer (2010), pp. 331–340. SHA-256 为 `1ba9c7fa19cc537329d52f52a10b80ba703df50079af41f09f0343812a54c3ab`。
- 本机原文定位。07:EXT-0019; local pp. 1–4, Theorems 1–2; https://arxiv.org/abs/math/0508042
- 核对范围。Actual local Theorem 1 proves binary-digit rational series for gamma and log(4/pi); Theorem 2 gives a base-q/additive acceleration. These are convergent representations, not a rationality contradiction.
- 依赖与状态。Vacca’s series and binary digit-count identities / Addison’s series/general base-q Vacca construction. The binary “plus” identity is replayed by exact `Fraction` partial sums; a separate blockwise geometric estimate gives a strict rational tail. adopted-local — finite enclosure and finite rational-candidate exclusion only; convergence gives neither a controlled common-denominator form nor a nonzero integer linear form.
- 调用入口。[math-euler-constant-irrationality](finite-rational-series.md)。
- 复核记录。2026-11-30T20:00:00+08:00。adopted-local。component。
- 本次依据。The local six-page arXiv original was hash-checked and reread at physical pp.1--4: Theorem 1 gives the binary-digit rational series and Lemmas 1--3 prove the regrouping/tail structure; Theorem 2 is retained only as an adjacent base-q acceleration. The official Springer table of contents independently confirms the 2010 chapter title, author, and pp.331--340. An exact recurrence-versus-bit-length comparison through n=255 and the K=3 closed value were executed; the runtime tool sums only the Theorem-1 binary form and proves its own strict block tail.。定位。physical pp.1--4, Theorem 1, Corollary 1, Lemmas 1--3; arXiv:math/0508042v1; Additive Number Theory (Springer, 2010), 331--340。全卷 6 页。后续条件。The adopted component excludes a supplied rational only when the certified finite interval omits it. Any irrationality application still needs a same-scaling integer form, nonvanishing, and denominator-scaled decay.。
- 已采用构件。物理页 1--4。Exact binary Vacca partial sum through \(2^K-1\), with strict rational tail \(0<\gamma-S_K<(K+2)/2^{K+1}\), plus finite rational-candidate exclusion. [方法说明](finite-rational-series.md) and [exact replay](../scripts/vacca_binary_interval.py)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。原件是 Jonathan Sondow 的六页 arXiv:math/0508042v1，已重算完整 SHA-256。正式章节收录于 Additive Number Theory（Springer，2010），331–340 页。此条核对题名、作者、固定版本及引文。[正式章节](https://doi.org/10.1007/978-0-387-68361-4_23)

### 30 · On irrationality of Euler’s constant and related asymptotic formulas

- 版本与身份。Local PDF header: arXiv:2312.00295v1 \[math.GM\], 3 Aug 2023; no published version verified. SHA-256 为 `2c44fd61e6c7e03bfceee962d7f465143d6d23ffb356b6c5d755672bae80a075`。
- 本机原文定位。04:附录; local pp. 1, 5–9; https://arxiv.org/abs/2312.00295
- 核对范围。The local preprint claims gamma irrationality from Sondow’s criterion, but its proof is not valid. Lemma 3 is concluded from computer checks only through n=200; Lemma 4 is explicitly conditional on a conjectured formula in another answer and uses “numerics suggest”; the final step substitutes d_{2n}~e^{2n} inside a fractional-part expression and then asserts a limit 0. None establishes Sondow’s required fractional-part condition or an integer-form contradiction.
- 依赖与状态。Sondow 2003, Criteria for irrationality of Euler’s constant (the criterion invoked) / Sondow 2005 double-integral identity / unproved all-n identities/asymptotics and a non-rigorous fractional-part limit held — do not route as an irrationality proof. The claimed conclusion must remain disputed/withheld unless replaced by a valid all-n integer-form, nonvanishing, and decay argument.
- 复核记录。2026-11-26T18:11:16+08:00。held。dependency。
- 本次依据。The asserted gamma-irrationality argument is not valid: its all-n Lemma 3 is only computer checked through n=200, Lemma 4 is conditional on an external conjectured formula, and the final fractional-part limit replaces a quantity inside braces by an uncontrolled asymptotic.。定位。physical pp. 1, 5--9; equations (37), (42), (47), (55)--(58); arXiv:2312.00295v1。全卷 10 页。后续条件。A replacement route needs a proved all-n identity/asymptotic, an exact denominator-scaled integer form, nonvanishing, and a justified fractional-part or smallness conclusion.。
- 复核记录。2026-11-26T19:04:42+08:00。scoped-reference。statement。
- 本次依据。The paper uses Sondow's identity and fractional-part criterion, already exposed by math-sondow-log-fractional-certificate with exact finite weights and directed logarithm bounds. Its claimed all-n Lemma 3 is only computer checked through n=200 in the source, Lemma 4 invokes another conjectured formula, and the final fractional-part conclusion replaces d_{2n} by an asymptotic inside braces. Exact rational recomputation confirms equation (37) through n=1000, which remains finite evidence rather than the omitted proof.。定位。physical pp. 1--9, Sondow criterion (8), Lemma 3 and equations (37)--(38), Lemma 4 and equations (42), (46)--(47), final equations (55)--(60)。全卷 10 页。后续条件。Any irrationality route still needs an all-n proof of the required identities, an exact scaled integer form, nonvanishing, and a justified Sondow fractional-part bound along an infinite subsequence.。

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@afd8fc34989a4695b0541056eabc834035a6b56dfa0ea1c68f5d9919146a1391。
- 处置依据。The source asserts an irrationality conclusion from Sondow's criterion, but its stated all-n inputs are replaced by finite computations and conjectural or numerical steps. The installed route may use it only as an explicit rejection guard.。版本 Suman, arXiv:2312.00295v1, 2023. No formal version was verified.。页码或卷页 10。 [主来源](https://arxiv.org/abs/2312.00295)

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:28:53+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@82cdab62becea4894e1b9a64b832191a3a9a31d6be5036ef47d689d528823660。
- 处置依据。保留 γ 证书的实际算术和原 q 对数 CLI，规范 q 对数说明移至 q 级数入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:37:44+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:37:44+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@45d5dc95e60947efc4bdf67c6261adccadad9bc73cc8ac7cdf584d4db19d4910。
- 处置依据。补入孤立首列的有限必要整除，沿用原有 Sondow 余项及盒约束。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:54:29+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@b01fb87e208c3657f37351d7c880ac75dea07ef55325c53719ff60fe940cce26。
- 处置依据。核对局部调和极点抵消与原分数部条件各自所需输入。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T17:21:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@44cad3a659dbe0d4c7812e6e282d30ca8f1f48cd64ad9c120fd43fb2e977115a。
- 处置依据。核对半截核的整除、取模及原分数部判据的适用条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T18:08:08+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@e9fed760840c541ab0f4d6f865f2ed2bd78c5512a6271ca490f6781a18f84307。
- 处置依据。核对完整端点的整除、层差及对数判据的各自条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T19:04:19+08:00。dependency-rechecked。math-sondow-log-fractional-certificate@ab50ad77c35b3b98c965f264d58e49146f8bca5ebdb967a11668787975a4a7b9。
- 处置依据。登记相邻 Padé 系数系统、局部可解性及公分母边界。此条沿用该来源既有版本、定位及数学用途。

### 44 · Rebuttal of Kowalenko's paper as concerns the irrationality of Euler's constant

- 版本与身份。Primary record checked: local file is arXiv:1202.3093v4. SHA-256 为 `6b0edd98b5d2337dfe5683e50626c61c189c75d51fb440b1cf68b9431bd2244e`。
- 本机原文定位。Local arXiv PDF pp.1-3: abstract; sections 2-3. arXiv:1202.3093v4 (2012-04-05).
- 核对范围。A claim audit/counterargument: it identifies the invalid inference in Kowalenko's asserted proof and concludes that irrationality of gamma remains open. It also records that the alleged rational series representation was known; it supplies no positive irrationality certificate.
- 依赖与状态。The rebuttal depends only on explicit counterexamples to the claimed digit/randomness and positive-series arguments. It must be used as a negative guardrail, not as a source of a proof or an approximation method. guardrail-rebuttal

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The three-page rebuttal identifies a defective irrationality argument and confirms that Euler-constant irrationality remains open. It supplies a negative guardrail, not an operational proof component.。版本 Coffey--Sondow, arXiv:1202.3093v4, 2012. No formal version was asserted by the checked source record.。页码或卷页 3。 [主来源](https://arxiv.org/abs/1202.3093v4)

### 56 · Vacca-type series for values of the generalized-Euler-constant function and its derivative

- 版本与身份。Local source is arXiv:0808.0410v1 (2008-08-04); primary version verified: Kh. Hessami Pilehrood and T. Hessami Pilehrood, Journal of Integer Sequences 13 (2010), Article 10.7.3 (received 2009-10-19; revised 2010-06-27). SHA-256 为 `998c9e2d85231a69dc229337a837cd4ab0bf2d69237f9548792d00c2508c344f`。
- 调用入口。[math-euler-constant-irrationality](../SKILL.md)。
- 本机原文定位。07:EXT-0018 / 08:G25; local PDF pp. 4–10, Theorems 1–5; pp. 12–15, Corollaries 9–15
- 核对范围。Gives base-B Vacca/Ramanujan/Addison series and analytic continuation for γ_{a,b}(z) and derivatives; specializes to exact series for log(4/π), log Somos constants, log Glaisher–Kinkelin A, G/π and ζ'(2)/π². These are representation/acceleration identities, not integer-form irrationality criteria for γ.
- 依赖与状态。Proofs expand Catalan-type integrals through a base-B generating-function identity, use uniform convergence for termwise integration, and invoke Lerch-transcendent analytic continuation and prior Sondow–Hadjicostas γ_{a,b} identities. Published JIS equation (10), specialised to γ, was independently rewritten as a positive base-B rational finite sum with a blockwise rational tail certificate in `base-b-addison-gamma-enclosure.md`; the (B=2) specialisation was checked to be Addison rather than the already-installed Vacca summand. adopted-local — finite enclosure only; no conversion of convergence into an irrationality conclusion.
- 复核记录。2026-11-30T18:50:21+08:00。adopted-local。component。
- 已采用构件。正式出版版式 (10) 的 base-B Addison 级数及严格有理尾界，见 [有限区间](base-b-addison-gamma-enclosure.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。citation。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。正式发表版本按题录复核：Kh. Hessami Pilehrood、T. Hessami Pilehrood, Journal of Integer Sequences 13 (2010), Article 10.7.3；本机为 arXiv:0808.0410v1（2008-08-04），215,449 bytes，重算 SHA-256 一致。仅保留版本/引用；Vacca/Ramanujan/Addison 表示的收敛不构成 γ 无理性判据。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 rehashed the recovered 16-page PDF and matched arXiv:0808.0410v1 on its front page. The current source-scope record retains the Journal of Integer Sequences 13 (2010), Article 10.7.3 bibliographic version; Vacca/Ramanujan/Addison representations remain citation-only and yield no irrationality criterion.

## Padé、多重正交与算术高度

### 05 · An Infinite Family of Apéry-like Recurrences for Euler's Constant

- 版本与身份。local arXiv:2610.13919v1, 32 pp; no formal publication located. The local component proof chain was checked at the cited pages. SHA-256 为 `e3ef0106c717f6a66e441fa468240b684a21c648cfcf2f9a8ca9f368c801d17b`。
- 本机原文定位。\['local PDF p.9, Theorems 1-3; pp.10-13, Proposition 1 and proof of Theorem 2; pp.15-19, Lemma 9 and proof of Theorem 3', 'arXiv:2610.13919v1 (9 Oct 2026)'\]
- 核对范围。Claims that, for r=3, specified trajectories t in T_3^* and a generic dual vector, a normalized dual-CMF limit equals gamma; the algebraic identity gives p_r^T S_r(0)/q_r^T S_r(0)=gamma. It is an approximation/limit construction only, and the paper itself says its empirical convergence is insufficient for an irrationality proof.
- 依赖与状态。Meijer-G residue identity (Proposition 1) used for Theorem 2 / CMF state-vector construction / Lemma 2 dual-convergence criterion / Lemma 9 strong recessivity based on its stated asymptotic basis preprint-scoped-approximation-only
- 复核记录。2026-11-30T23:29:22+08:00。scoped-reference。statement。
- 本轮构件复核。Local hash, header and Theorem 1 were rechecked. Its proof route depends on the Meijer-G residue identity, CMF state vectors, dual-convergence criterion and asymptotic strong recessivity. The paper labels the broader trajectory family conjectural and gives no cleared-integer-form irrationality step, so no duplicate component was added here.。 [math-gamma-meijer-cmf](../../math-gamma-meijer-cmf/SKILL.md)
- 采用范围。arXiv:2610.13919v1, 2026-10-09。物理页 32; local pp. 8-20。 [主来源](https://arxiv.org/abs/2610.13919v1)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-gamma-meijer-cmf@42a6310dbf3cd902a35e2fac39af6715084734788aa6b24bfa634582f2863223。
- 处置依据。The local Theorems 1–3 construct a Meijer-G and CMF approximation framework. Its claimed trajectory family remains conjectural and it gives no denominator-cleared small nonzero form, so the existing finite recurrence route is not enlarged.。版本 Kalisch, Monderer, Leibtag, Weinbaum and Kaminer, An Infinite Family of Apéry-like Recurrences for Euler's Constant, arXiv:2610.13919v1.。页码或卷页 32。 [主来源](https://arxiv.org/abs/2610.13919v1)

### 08 · Application of Padé Approximation to Euler’s constant and Stirling’s formula

- 版本与身份。local HAL hal-02017852v3 (submitted 9 Aug 2019), 18 pp; published Marc Prévost and Tanguy Rivoal, The Ramanujan Journal 54(1) (2021), 177-195, doi:10.1007/s11139-019-00201-9. SHA-256 为 `947724ac14cd2e703f46d5d920a26458c799a4685d191c91a1a58850d847ff93`。
- 本机原文定位。\['local HAL PDF p.3, Theorem 1 (4)-(5); p.4, discussion excluding an irrationality deduction', 'published Ramanujan Journal 54(1) (2021), 177-195, Theorem 1'\]
- 核对范围。Gives an effective Padé error bound for the digamma expansion and resulting fast convergent approximations to gamma; local p.4 explicitly says these approximations cannot prove irrationality because of log(n) and denominator growth.
- 依赖与状态。Stieltjes-integral representations for digamma/log-Gamma / near-diagonal Padé approximants / orthogonal-polynomial error identity and comparison published-scoped-numeric-only
- 调用入口。[正矩 Padé](../../math-gamma-multiple-laguerre-approximants/references/legendre-pade-moments.md)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@65596530c0ef9f7484363c9594a39d0ac59f413b07d74f135ff1f674d66620f1。
- 处置依据。The pp.6--12 positive moment, Pade remainder, and stated bounds were reread for the installed finite moment branch. The source itself records that its approximations do not prove irrationality because of logarithms and denominator growth.。版本 Prevost--Rivoal, The Ramanujan Journal 54(1) (2021), 177--195. Local text is HAL hal-02017852v3.。页码或卷页 18。 [主来源](https://doi.org/10.1007/s11139-019-00201-9)

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T19:25:04+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@adc4e3a13a713d061f418cbd08089e71c3357f0def4e77dae74b9f15eda25593。
- 处置依据。对已发表的有限和补入明确的素数单位、进位与实际约分检验，保留已有归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T19:45:39+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@fe685736aac5c5078efb9aef119ae2ebb8356babea2f1d2ac4b410c142e59104。
- 处置依据。补入未乘阶乘的余项插值及固定素数幂平移的实际赋值，保留发表版有限和归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T20:02:50+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@42306431a44bfef716f12ff68607d66d5bf5b3ccf44b7c33351d36ab19518a21。
- 处置依据。补入可验尾的阶乘系数和四项倒数修正，保持有限 type-I 对的已发表归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T13:53:41+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@8f427d874ef47944c2db84739b75ddcabf2b975236009f6839ae5f8854917c5e。
- 处置依据。验证共同素数筛的实际模证书及高高度尾项，已发表有限和归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:07:19+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@c6269e01792e94f88956f2493b42a8b104c41116247a4bb76e5cdaf2856897f7。
- 处置依据。实际复算两高度行列式和相位块，保留在用的已发表 Laguerre 归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:25:20+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@1424cb96f88ddac376ece9b922de0f5d65353ab423eee81a4032fde798e95ec3。
- 处置依据。复算导数格的本原化、完整素数幂预算与有限整数形式，原逼近归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:44:09+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:44:09+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@03bc7ff9582829960602df4147260f2f87a98d1e51d74ca8fd79c20e1b975f22。
- 处置依据。核对斜率最小提升和两指标的整数格求和，保留既有有理逼近与余项归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:30:27+08:00。dependency-rechecked。math-gamma-multiple-laguerre-approximants@c525871cf8b3563b5ed0065a2d7a93644925179c6a47090abe7ed5be5db1b9af。
- 处置依据。从已提供的相邻和格计算双向嵌入与最近整数，核对已有有限和接口及假设。此条沿用该来源既有版本、定位及数学用途。

### 24 · Legendre modified moments for Euler's constant

- 版本与身份。Local author manuscript dated 25 Jun 2007. Primary publication verified: Marc Prévost, Journal of Computational and Applied Mathematics 219(2) (1 Oct 2008), 484–492, DOI 10.1016/j.cam.2007.09.015. SHA-256 为 `daf112a9a9a8f9e6f25e9e9cb04fce8f2356c10644654b90ce411ca8c864af56`。
- 本机原文定位。04:P11c; 07:EXT-0533; local pp. 1–2, 8–10; https://doi.org/10.1016/j.cam.2007.09.015
- 核对范围。Actual local Theorem 1 gives gamma=A_{n,m}-L_{n,m}+J_{n,m}, with explicit logarithmic and rational terms; Theorem 4 proves signed J_{n,m} is totally monotone and O(4^{-n}). The arithmetic section states only sufficient irrationality criteria, not irrationality of gamma.
- 依赖与状态。shifted Legendre polynomial orthogonality/Rodrigues formula / Markov–Stieltjes integral representation of the weight / Fubini and integrations by parts; arithmetic corollaries require fractional-part conditions not established in the paper candidate — retain the exact identity and certified O(4^{-n}) remainder, but hold every irrationality inference until a valid integrality/LCM and nonvanishing argument is supplied.
- 调用入口。[Legendre 修正矩](../../math-gamma-multiple-laguerre-approximants/references/legendre-pade-moments.md)
- 可调用工具。[二进 Padé 有理逼近](../../math-sondow-log-fractional-certificate/references/prevost-pade-rational-interval.md)。

### 26 · On a continued fraction expansion for Euler's constant

- 版本与身份。Local PDF header: arXiv:1010.1420v3 \[math.NT\], 29 Dec 2013. Published journal record verified: Journal of Number Theory 133(2) (2013), DOI 10.1016/j.jnt.2012.08.016. SHA-256 为 `0fc9404ea3f673bc2215cbce0858ba8a18a9f8f0c00c73d0465c642953aea0dc`。
- 本机原文定位。04:P20; 07:EXT-0011; 08:G06; local p. 1 and recurrence/continued-fraction sections; https://arxiv.org/abs/1010.1420; https://doi.org/10.1016/j.jnt.2012.08.016
- 核对范围。Actual local abstract constructs rational approximations/linear forms in 1 and gamma and a non-simple continued fraction converging sub-exponentially. Its Apéry discussion explicitly lists the integer-form conditions that prove irrationality for zeta(3), but it does not establish analogous sufficient integrality and decay for gamma.
- 依赖与状态。Aptekarev et al. rational approximants / Meijer G-functions, hypergeometric series and creative telescoping / continued-fraction conversion of the inhomogeneous recurrence 精确递推和非简单连分数可回放。需要无理性结论时，另证清分母后非零余项趋零。
- 调用入口。[欧拉常数连分数递推](../../math-gamma-continued-fraction-recurrence/SKILL.md)
- 复核记录。2026-11-30T23:29:22+08:00。scoped-reference。statement。
- 本轮构件复核。Local hash and header rechecked. The source uses Aptekarev approximants, Meijer-G/hypergeometric constructions and creative telescoping. It does not establish a denominator-cleared small nonzero form for gamma, so no additional irrationality component was adopted.。 [math-gamma-continued-fraction-recurrence](../../math-gamma-continued-fraction-recurrence/references/source-and-scope.md)
- 采用范围。arXiv:1010.1420v3, 2013-12-29; J. Number Theory 133(2) (2013)。物理页 16; local pp. 8-15。 [主来源](https://arxiv.org/abs/1010.1420v3)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-gamma-continued-fraction-recurrence@5de359aaa5790fcbe45241140ad738c992ea16bc485697be9928609fe531261d。
- 处置依据。The actual pp.8--12 give equation (21), the two second-order recurrences, and the continued-fraction conversion used by the installed recurrence interface. They do not prove its denominators sufficient for gamma irrationality.。版本 Hessami Pilehrood--Hessami Pilehrood, Journal of Number Theory 133(2) (2013). Local text is arXiv:1010.1420v3.。页码或卷页 16。 [主来源](https://doi.org/10.1016/j.jnt.2012.08.016)

### 31 · On linear forms containing the Euler constant

- 版本与身份。arXiv:0902.1768v2 \[math.NT\], 2009-02-28; local file hash-verified (94,905 bytes); no journal version was identified in this audit. SHA-256 为 `84f09b5f2122f9fe01ce1fd9e75fe6c7bdbcbb322c8b24912b485fc45ddffa16`。
- 本机原文定位。local PDF pp. 2–4, equations (2), (3), (8)–(11)
- 核对范围。Validated finite factorial-normalized determinant identity and recurrence. Printed (9) and (10)–(11) imply a leading constant one quarter of (3). Under the same recurrence, Tulyakov’s published small branch is of order 16^(-n)/n, so the printed nonzero limit of 16^n g_n is also incompatible with its cited source. Adopt finite algebra only.
- 依赖与状态。Tulyakov DOI 10.4213/mzm5260 for sequence integrality / Aptekarev–Tulyakov DOI 10.1090/S0077-1554-09-00175-7 for factorial lattice determinants / Tulyakov DOI 10.4213/spm16, eqs. (3)–(4), contradicts printed small-branch scale; actual g branch normalization remains to be established finite determinant replay only; printed asymptotic estimates excluded
- 调用入口。[精确混合行列式与渐近审计](mixed-log-height-audit.md)
- 复核记录。2026-12-01T08:40:19+08:00。adopted-local。component。
- 已采用构件。Generate only finite exact recurrence rows and certify a displayed three-shift determinant/rank over Q or an eligible finite field. Excludes equations (9)--(11), all delta/asymptotic claims, gcd survival, and any irrationality conclusion。 [math-euler-constant-irrationality](../../math-euler-constant-irrationality/references/aptekarev-three-shift-rank.md)
- 采用范围。arXiv:0902.1768v2 (2009-02-28); no journal version verified in the canonical audit。物理页 arXiv physical p. 3, recurrence (8), with the printed p/q/r initial data。 [主来源](https://arxiv.org/abs/0902.1768)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。arXiv:0902.1768v2（2009-02-28，6 页；arXiv 未列期刊版本）原件哈希复算一致。逐页核对 p.3 式 (8) 的 p/q/r 初值与递推；实际运行 certify_aptekarev_shift_rank.py，自检通过，n=(2,3,4) 的三指标行列式为 7056、Q 秩及 mod 13 秩均为 3。仅限有限未约分递推矩阵，不含文中 (9)--(11)、渐近、gcd、非零或 γ 无理性结论。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 replay of certify_aptekarev_shift_rank.py passed for indices 2,3,4. The determinant is 7056 and both rational and mod-13 ranks are 3. Scope remains the finite unreduced recurrence matrix only.

### 32 · On Rational Approximations to Euler's Constant and to γ + log(q)

- 版本与身份。Carsten Elsner, International Journal of Mathematics and Mathematical Sciences (2009), Article ID 626489, 22 pp., DOI:10.1155/2009/626489; local file hash-verified (597,502 bytes). SHA-256 为 `c76817e3c589125a192bf291806fc55631a826eb2a972161defb3db59b12e679`。
- 本机原文定位。local journal PDF p. 1 abstract; p. 6, Theorem 2.4, especially (2.7)–(2.8); its printed title writes q=a/b
- 核对范围。For positive integers a,b,d,m with d≥42, Theorem 2.4 constructs transformed rationals approximating γ+log(a/b), with an exponential-in-m error estimate. This is an approximation/denominator construction, not an irrationality proof for γ or γ+log(a/b); the a/b normalization and d≥42 restriction are essential.
- 依赖与状态。Euler summation formula with Bernoulli-polynomial remainder (PDF p. 7, (3.4)–(3.9)) / denominator bookkeeping using lcm values and von Staudt's theorem (PDF p. 12, (4.9)–(4.13)) / formal statement/version check only; no downstream proof dependency accepted without a separate audit formal-version-citation-checked; approximation method only
- 调用入口。[混合对数高度](mixed-log-height-audit.md)
- 复核记录。2026-11-30T22:10:29+08:00。adopted-local。component。
- 已采用构件。Exact Fraction implementation of the Bernoulli-corrected rational transform for gamma+log(a/b), with a deliberately coarse but explicit rational finite error certificate obtained from the published bounds using pi>3. It preserves gamma/log separation and makes no denominator, nonvanishing, or irrationality claim.。 [math-euler-constant-irrationality](../../math-euler-constant-irrationality/references/elsner-gamma-log-approximants.md)
- 采用范围。Carsten Elsner, International Journal of Mathematics and Mathematical Sciences (2009), Article ID 626489, 22 pp., DOI 10.1155/2009/626489; local formal journal PDF。物理页 physical PDF pp. 2--3 and 6--10: Corollary 1.7, Theorem 2.4, equations (3.10)--(3.15)。 [主来源](https://doi.org/10.1155/2009/626489)

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。正式版 DOI 10.1155/2009/626489，推论 1.7、定理 2.4 与式 (3.10)–(3.15)。对 a=2、b=1、d=42、m=2 重放 γ+log 2 的有限逼近及严格上误差 1/144。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。Elsner, IJMMS 2009, Article 626489，DOI 10.1155/2009/626489；本地第2–3页、第6–10页。复跑 a=2,b=1,d=42,m=2，gamma+log 2 近似值 1.270362845461478… 严格误差上界 1/144；仅有限有理近似。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。Elsner, IJMMS 2009, Article 626489，DOI 10.1155/2009/626489；本地第2–3页、第6–10页。R71 实际复跑 a=2,b=1,d=42,m=2 成功，gamma+log 2 近似值 1.270362845461478… 严格误差上界 1/144；仅有限有理近似。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。R72 reran elsner_gamma_log_approximant.py --a 2 --b 1 --d 42 --m 2 --emit-fraction successfully: approximation 1.270362845461478... for gamma+log 2 and strict error upper bound 1/144. This is a finite rational approximation only.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 replay of elsner_gamma_log_approximant.py with a=2,b=1,d=42,m=2 passed. It produced the gamma+log(2) approximant 1.270362845461478... and strict error upper bound 1/144. Scope remains a finite rational approximation only.

### 38 · Rational approximation of Euler's constant using multiple orthogonal polynomials

- 版本与身份。Walter Van Assche and Thomas Wolfs, Combinatorics and Number Theory 14(2) (2025), 141–162, DOI:10.2140/cnt.2025.14.141; local source is arXiv:2404.09799v3, 2025-04-15, hash-verified (264,508 bytes). SHA-256 为 `d56423c36c73e318ae6850d1c8a36a309766db668041d9c3161500c54adf9459`。
- 本机原文定位。local arXiv PDF p. 3, Theorem 1.2 and its height/error discussion; p. 4, Theorem 1.3; p. 6, Propositions 2.2–2.3
- 核对范围。Theorem 1.2 constructs rational functions approximating γ+log x (x&gt;0); at x=1 it gives integral P_n,Q_n but records r(n)=4 n^(1/4)/log n·(1+o(1))→0, hence is explicitly far from proving γ irrational. The dual theorem concerns e^xE_1(x), and at x=1 δ=eE_1(1). Integer normalizations n!lcm(1,…,n)F_{n;1}^{(I)} and n!F_{n;2}^{(I)} must be kept with the claimed error.
- 依赖与状态。mixed type multiple orthogonal polynomials associated with the exponential integral / Proposition 2.2's explicit γ+log x linear form and Proposition 2.3's integrality (PDF p. 6) / formal statement/version check only; no irrationality conclusion admitted formal-version-citation-checked; conditional approximation/height construction only
- 复核记录。2026-11-30T22:10:29+08:00。adopted-local。component。
- 已采用构件。For supplied n>=1 and x=a/b>0, verifies the exact n-th derivative transition from the type-I Laguerre pair to the mixed pair coefficient by coefficient, then supplies the Proposition 2.6 integer normalization for the finite form in gamma+log(a/b). No error, nonvanishing, irrationality, or general asymptotic claim.。 [math-gamma-multiple-laguerre-approximants](../../math-gamma-multiple-laguerre-approximants/references/mixed-laguerre-operator-normalization.md)
- 采用范围。Walter Van Assche and Thomas Wolfs, arXiv:2404.09799v3, 2025-04-15. Published as Combinatorial and Number Theory 14 (2025), 141–162, DOI 10.2140/cnt.2025.14.141。物理页 physical pp. 6 and 9--10, Propositions 2.2, 2.5, and 2.6。 [主来源](https://arxiv.org/abs/2404.09799v3)

- 对应研究构件。R97 对已发表的有限和独立推导有限的素数位数公式，比较单位、进位和退化时的实际约分。 [本机检查方法](../../math-gamma-multiple-laguerre-approximants/references/wolfs-prime-digit-denominators.md)

- 新增有限复用。R103 在已发表的 \(x=1\) 有限和上认证未乘阶乘余项的线性插值零点。R104 比较固定平移上的有限赋值和渐近门槛。 [余项检查](../../math-gamma-multiple-laguerre-approximants/references/wolfs-crossing-locations-r103.md) · [平移检查](../../math-gamma-multiple-laguerre-approximants/references/wolfs-local-translate-r104.md)

- 补充复用。R105 和 R108 使用已发表有限和，分别独立校验阶乘系数的模尾与原有有理逼近的四项组合。总既约分母和实余项仍须另证。 [有限阶乘系数](../../math-gamma-multiple-laguerre-approximants/references/wolfs-factorial-coefficient-r105.md) · [四项修正](../../math-gamma-multiple-laguerre-approximants/references/wolfs-reciprocal-correction-r108.md)

- 复核记录。2026-12-02T15:30:32+08:00。adopted-local。component。
- 复核处置。2026-12-02T15:30:32+08:00。adopted-component-rechecked。math-gamma-multiple-laguerre-approximants@03bc7ff9582829960602df4147260f2f87a98d1e51d74ca8fd79c20e1b975f22。
- 处置依据。核对 arXiv:2404.09799v3 与正式发表，采用 Propositions 2.2、2.5、2.6 的有限归一化。在 x=1 用 SymPy 符号微分独立核验 n=1,2,3,4,5,6,8,10,12 的两项有限和及整数清分母。在 x=3/2、n=2 运行有理点检查得到原始整数对 (399,412)，公因子为 1。本次范围为有限算术和引文。 [原文范围](https://arxiv.org/html/2404.09799v3#S2.SS2) · [正式版](https://doi.org/10.2140/cnt.2025.14.141)。

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-gamma-multiple-laguerre-approximants@c525871cf8b3563b5ed0065a2d7a93644925179c6a47090abe7ed5be5db1b9af。
- 处置依据。沿用 arXiv:2404.09799v3 的命题 2.2、2.5、2.6，重放 n=2、x=3/2 的有限整化，得原始整数对 (399,412)。 [正式版](https://doi.org/10.2140/cnt.2025.14.141)。

### 39 · Rational approximation to Euler's constant at a geometric rate of convergence

- 版本与身份。José A. Adell and Alberto Lekuona, Mathematics of Computation 89(325) (2020), 2553–2561, DOI:10.1090/MCOM/3528; local source has pre-publication placeholder front matter, hash-verified (287,905 bytes). SHA-256 为 `02e459a234ae8fbd961e4240142cc70886803e7d40f064e9fade148f81656d25`。
- 本机原文定位。local PDF p. 2, equations (1.4)–(1.6) and explicit no-irrationality notice; p. 7, Corollary 3.4 and (3.11)–(3.13)
- 核对范围。For λ=2^N it gives an explicit rational expression for γ with error at most 3e^(−λ)/λ after truncating a Poisson/harmonic expectation and a log series. The authors expressly state that the convergence is not sufficient to prove irrationality; there is no controlled common denominator/height comparison supporting such an inference.
- 依赖与状态。Poisson expectation f(λ)=E H(N_λ)−log λ and its exponential error (PDF p. 2) / finite log expansion log(1+a) used with a=1 (PDF p. 7, (3.10)–(3.13)) / formal statement/version check only formal-version-citation-checked; numerical rational approximation only
- 调用入口。[Poisson 调和区间](poisson-harmonic-enclosures.md)及[几何逼近与有效高度](mixed-log-height-audit.md)

- 复核记录。2026-12-01T10:16:52+08:00。version-only。citation。
- 复核处置。2026-12-01T10:16:52+08:00。version-relation-reviewed。-。
- 处置依据。Published identity and cited scope checked. The archived copy's pp. 2, 4, and 7 were reread because the installed Poisson-harmonic enclosure cites the same finite formula: it supplies a finite rational approximation construction, while p. 2 expressly says its geometric speed is insufficient for an irrationality proof. No denominator/height, nonvanishing, or gamma-only irrationality gate is adopted by this version-only receipt.。版本 José A. Adell and Alberto Lekuona, Mathematics of Computation 89(325) (2020), 2553–2561, DOI 10.1090/MCOM/3528. the archived 8-page PDF is a pre-publication typeset copy with Volume 00/XXXX front matter, not the final published PDF.。页码或卷页 8。 [主来源](https://doi.org/10.1090/MCOM/3528)

### 40 · Rational approximations for the quotient of gamma values

- 版本与身份。Kh. Hessami Pilehrood and T. Hessami Pilehrood, Indagationes Mathematicae (N.S.) 20(4) (2009), 583–601, DOI:10.1016/S0019-3577(09)80027-X; local source is arXiv:1010.0429v2, 2010-12-09, hash-verified (189,901 bytes). SHA-256 为 `66e1b1a2fee570a7e4f7d40543f1f630fc2dba2e40e451a18de3a272202eb437`。
- 本机原文定位。local arXiv PDF p. 5, Theorem 1 and (14)–(15); p. 8, Lemma 1/(16)–(17); p. 14, Theorem 2 and Corollary 4
- 核对范围。For rational a_1,a_2,b with a_1−a_2∉Z, a_i&gt;−1,b&gt;0, Theorem 1 approximates Γ(a_2+1)/(Γ(a_1+1)b^(a_2−a_1)). The exact integer scaling includes μ_{n}^{a_2−a_1}μ_{2n}^{a_2} and n!, and the paper explicitly says its linear forms do not prove irrationality of the quotient. Euler γ occurs only as a limit/differentiation case giving explicit Aptekarev numerators, not as a proof of γ irrationality.
- 依赖与状态。multiple Jacobi–Laguerre polynomial integral R_n (PDF p. 8, (16)–(17)) / asymptotics and arithmetic scaling in Theorem 1 (PDF p. 5) / coalescing-parameter derivative leading to the digamma/γ formula in Theorem 2 and Corollary 4 (PDF p. 14) / formal statement/version check only formal-version-citation-checked; retain the parameterized Gamma-quotient normalization, no γ-only irrationality component
- 复核记录。2026-12-01T08:40:19+08:00。adopted-local。component。
- 已采用构件。Use the Euler-constant recurrence and its explicit finite numerator and denominator formulas to audit prime valuations before and after a displayed gcd reduction. It records finite divisibility only, never an irrationality or asymptotic claim。 [math-euler-constant-irrationality](../../math-euler-constant-irrationality/references/aptekarev-reduced-prime-valuations.md)
- 采用范围。arXiv:1010.0429v2 (2010-12-09); Indagationes Mathematicae 20(4) (2009), 583-601。物理页 arXiv physical pp. 5, 14, Theorem 1, Theorem 2 and Corollary 4。 [主来源](https://arxiv.org/abs/1010.0429)

- 有限归一化与约分定位。物理页 8 的 Corollary 4 写出显式和，物理页 14 给出其特化推导。复用该归档构件以精确核对有限阶乘归一化及素数进消去。 [阶乘归一化](aptekarev-factorial-normalized-pair.md) · [有限位诊断](aptekarev-padic-cancellation.md)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。citation。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。正式发表版本按题录复核：Kh. Hessami Pilehrood、T. Hessami Pilehrood, Indagationes Mathematicae (N.S.) 20(4) (2009), 583--601, DOI 10.1016/S0019-3577(09)80027-X；本机为 arXiv:1010.0429v2（2010-12-09），189,901 bytes，重算 SHA-256 一致。仅保留版本/引用，不把 Gamma 商近似或其 γ 极限写成无理性结论。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 rehashed the recovered 15-page PDF and matched arXiv:1010.0429v2 on its front page. The current source-scope record retains the published Indagationes Mathematicae (N.S.) 20(4) (2009), 583--601 version and keeps the Gamma-quotient approximation material as citation-only, without an irrationality conclusion.

### 41 · Rational approximations for values of derivatives of the Gamma function

- 版本与身份。Formal primary version checked against AMS metadata; the local 37-page PDF is the published paper text dated 2009-01-13. SHA-256 为 `4244ef49d4eccbb0ec9d91338b6e904ae7bd602e60909617102f9b846301acf3`。
- 本机原文定位。Local PDF pp.1-5: abstract; Theorems 1 and 2; p.8, Proposition 1. Formal article: Trans. Amer. Math. Soc. 361 (2009), no.11, 6115-6149, DOI 10.1090/S0002-9947-09-04905-8.
- 核对范围。For x&gt;0, Theorem 1 constructs factorial-height rational-function approximants to log(x)+gamma with a subexponential error and nonvanishing infinitely often; x=1 gives gamma. Theorem 2 supplies simultaneous rational approximations to gamma and zeta(2)-gamma^2. These approximation statements do not make an integral linear form tend to zero, and Conjecture 1 (the stronger n! denominator) remains a conjecture.
- 依赖与状态。Selected construction uses simultaneous Pade approximants to Euler functions, recurrence/asymptotic analysis, and the stated denominator bounds. For gamma, retain the paper's explicit obstruction: its Aptekarev-type linear forms are not small enough after clearing denominators; do not promote convergence or nonvanishing to irrationality. candidate-with-obstruction
- 调用入口。[Gamma 多 Laguerre 矩](../../math-gamma-multiple-laguerre-approximants/references/legendre-pade-moments.md)
- 复核记录。2026-11-26T18:11:16+08:00。scoped-reference。statement。
- 本次依据。The Rivoal Gamma-derivative moment/recurrence data are already routed by math-gamma-multiple-laguerre-approximants/references/legendre-pade-moments.md and comparison.md, including the paper-specific published citation and scope boundary.。定位。physical pp. 1--5, 8; Theorems 1--2, Corollary 1, Proposition 1; Trans. Amer. Math. Soc. 361 (2009), 6115--6149, DOI 10.1090/S0002-9947-09-04905-8。全卷 37 页。后续条件。Use the existing Gamma-moment route with its stated normalization; any irrationality claim must overcome the source's explicit factorial-height versus subexponential-error obstruction.。

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@65596530c0ef9f7484363c9594a39d0ac59f413b07d74f135ff1f674d66620f1。
- 处置依据。Theorem 1 gives subexponential rational approximations to log(x)+gamma and Theorem 2 gives simultaneous approximations. The paper itself records that factorial-height denominators prevent an irrationality consequence, so the existing recurrence route remains scope-bound.。版本 Rivoal, Transactions of the American Mathematical Society 361 (2009), 6115–6149, DOI 10.1090/S0002-9947-09-04905-8.。页码或卷页 37。 [主来源](https://doi.org/10.1090/S0002-9947-09-04905-8)

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:25:04+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@adc4e3a13a713d061f418cbd08089e71c3357f0def4e77dae74b9f15eda25593。
- 处置依据。对已发表的有限和补入明确的素数单位、进位与实际约分检验，保留已有归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:45:39+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@fe685736aac5c5078efb9aef119ae2ebb8356babea2f1d2ac4b410c142e59104。
- 处置依据。补入未乘阶乘的余项插值及固定素数幂平移的实际赋值，保留发表版有限和归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。context。
- 复核处置。2026-12-01T20:02:50+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@42306431a44bfef716f12ff68607d66d5bf5b3ccf44b7c33351d36ab19518a21。
- 处置依据。补入可验尾的阶乘系数和四项倒数修正，保持有限 type-I 对的已发表归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。context。
- 复核处置。2026-12-02T13:53:41+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@8f427d874ef47944c2db84739b75ddcabf2b975236009f6839ae5f8854917c5e。
- 处置依据。验证共同素数筛的实际模证书及高高度尾项，已发表有限和归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:07:19+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@c6269e01792e94f88956f2493b42a8b104c41116247a4bb76e5cdaf2856897f7。
- 处置依据。实际复算两高度行列式和相位块，保留在用的已发表 Laguerre 归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:25:20+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@1424cb96f88ddac376ece9b922de0f5d65353ab423eee81a4032fde798e95ec3。
- 处置依据。复算导数格的本原化、完整素数幂预算与有限整数形式，原逼近归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:44:09+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:44:09+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@03bc7ff9582829960602df4147260f2f87a98d1e51d74ca8fd79c20e1b975f22。
- 处置依据。核对斜率最小提升和两指标的整数格求和，保留既有有理逼近与余项归一化。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:30:27+08:00。scoped-context-reviewed。math-gamma-multiple-laguerre-approximants@c525871cf8b3563b5ed0065a2d7a93644925179c6a47090abe7ed5be5db1b9af。
- 处置依据。从已提供的相邻和格计算双向嵌入与最近整数，核对已有有限和接口及假设。此条沿用该来源既有版本、定位及数学用途。

### 42 · Rational approximations for values of the digamma function and a denominators conjecture

- 版本与身份。Primary record checked: local file is arXiv:1004.0578v1. No formal-journal version was established in this audit. SHA-256 为 `225d48f305e7709c3b0a80c216f50ac8bdf18500c160aecfea213e57a112714b`。
- 本机原文定位。Local arXiv PDF pp.1,3-7,19: abstract; Theorem 1; Corollaries 1-6; bibliography. arXiv:1004.0578v1 (2010-04-05).
- 核对范围。For a,b in Q with a&gt;-1 and b&gt;0, Theorem 1 gives Jacobi-Laguerre rational approximants to log(b)-psi(a+1), including gamma at (a,b)=(0,1), and exact numerator/denominator formulas. Corollary 2 specializes to rational digamma arguments; Corollaries 5-6 establish the stated denominator divisibilities for the Rivoal-related sequences. The gamma specialization is an approximation result, not an irrationality proof.
- 依赖与状态。The selected proof chain is the generalized Jacobi-Laguerre polynomial identity, hypergeometric numerator/denominator formulas, and Lemmas 3-5 asymptotics; the Rivoal denominator comparison is Theorem 2/Corollaries 5-6. Neither the displayed exponential ratio error nor the denominator statements alone supply a vanishing integer linear form in gamma. candidate-with-obstruction
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。The a=0,b=1 specialization (5) supplies exact finite Aptekarev gamma coefficient pairs and is a genuine extension of the existing multiple-Laguerre workspace. The Theorem 1/Lemma 3 proof chain was read on pp. 3--4 and 8--10; its finite formula is replayed with SymPy.。定位。physical pp. 3--4, 8--10; Theorem 1, specialization (5), Lemmas 1--3; arXiv:1004.0578v1。全卷 19 页。后续条件。For general rational a,b, separately define and audit the arithmetic normalization. Any irrationality application must additionally prove denominator-cleared nonzero linear forms and smallness after the same scaling; the source's asymptotic approximation alone is insufficient.。
- 已采用构件。物理页 3, 4, 8, 9, 10。Exact finite coefficient generation for the gamma specialization only. It does not evaluate gamma, certify an error or asymptotic, establish nonvanishing, or prove irrationality. [方法说明](../../math-gamma-multiple-laguerre-approximants/references/jacobi-laguerre-aptekarev-gamma-pairs.md)。

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-gamma-multiple-laguerre-approximants@c525871cf8b3563b5ed0065a2d7a93644925179c6a47090abe7ed5be5db1b9af。
- 处置依据。核对 Hessami Pilehrood 两位作者的 arXiv:1004.0578v1 式 (5)。有限 Jacobi–Laguerre 递推在 n=0、1、2、4 的分子分母为 (0,1)、(2,3)、(31,50)、(87510,148824)，末项约分为 14585/24804。

## 相邻常数、digamma、有限类似物与 Gamma 商

### 16 · Euler–Lehmer constants and a conjecture of Erdös

- 版本与身份。Published primary: M. Ram Murty and N. Saradha, J. Number Theory 130 (2010), no. 12, 2671–2682, doi:10.1016/j.jnt.2010.07.004. SHA-256 为 `a9f7ba855ad19139141722f01042002374f6c82335439358e13dd69e1c80d9e0`。
- 本机原文定位。published local PDF pp. 2671–2673 (definition and Theorems 1–4), pp. 2675–2677 (Lemmas 8–12), pp. 2678–2679 (§3 proof of Theorem 1)
- 核对范围。For Euler–Lehmer constants γ(a,q), proves that at most one number in the infinite list γ(a,q), 1≤a&lt;q, q≥2, is algebraic; conditionally describes the γ(2,4)=γ/4 exception if γ is algebraic. This is a result on generalized constants, not irrationality of γ.
- 依赖与状态。Gauss/digamma formulas in Lemma 8 and Baker's linear-forms theorem, stated as Lemma 9 and used through Lemma 10. / Theorem 1's proof is local §3 but its transcendence step depends essentially on Baker's theorem; the paper also imports earlier results as Lemmas 11–12. held: rigorous contextual result for Euler–Lehmer constants; no direct γ-irrationality tool component.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。The published Euler--Lehmer result gives an at-most-one-algebraic statement for a family of generalized constants, not a decision for Euler's constant. Its archimedean Baker-logarithm mechanism is already retained as contextual scope in the gamma source map.。定位。physical pp. 1--3, 5--9; Theorems 1--4 and Lemmas 8--12; J. Number Theory 130 (2010), 2671--2682, DOI 10.1016/j.jnt.2010.07.004。全卷 12 页。后续条件。A concrete use must define the Euler--Lehmer parameters and separately check the Gauss/digamma reduction and every Baker/logarithm-independence premise; do not infer gamma irrationality from the at-most-one qualifier.。

### 18 · Expansions of generalized Euler's constants into the series of polynomials in π^{-2} and into the formal enveloping series with rational coefficients only

- 版本与身份。Published primary: Iaroslav V. Blagouchine, J. Number Theory 158 (2016), 365–396, doi:10.1016/j.jnt.2015.06.012; local arXiv v4 (2016-12-16) says it copies the journal content with minor corrections. The 2017 [corrigendum](https://doi.org/10.1016/j.jnt.2016.11.002) points §3.4 to (46) and corrects the order of the endpoints in (49). SHA-256 为 `2eba6bd7e4fb5ce422d6dee568e7add1a2197c172340c5ab57f080e8614380f1`。
- 本机原文定位。local arXiv:1501.00740v4 pp. 7–8, equations (19)–(20) (convergent Stieltjes-constant series); pp. 16–17, equations (45)–(47) (formal/semi-convergent enveloping expansion and finite-N remainder parameter)
- 核对范围。Provides a convergent π^{-2}/Stirling-number series for γ_m, including γ=γ_0, and separately a finite-order alternating enveloping expansion. The latter is explicitly not an equality to an infinite convergent rational series.
- 依赖与状态。The derivation of (19) uses Jensen–Franel's integral/formal series manipulations; the convergence bound is developed in local pp. 9–12. / The rational-coefficient expansion follows by a formal interchange of non-absolutely-convergent sums (p. 16), then is retained only as finite-N formula (46)–(47) with 0&lt;θ&lt;1 (p. 17). adopted-local — the m=0 finite Bernoulli endpoint pair only; its divergent formal series is never used as an infinite identity or an irrationality argument.
- 复核记录。2026-11-30T19:47:57+08:00。adopted-local。component。
- 已采用构件。物理页 16--17 的 \(m=0\) 有限包络：以 \(\theta_N=0,1\) 产生严格有理端点，精确回放见 [Bernoulli 包络区间](blagouchine-bernoulli-enveloping-interval.md)。
- 调用入口。[math-euler-constant-irrationality](../SKILL.md)。

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。正式版 DOI 10.1016/j.jnt.2015.06.012 与勘误 10.1016/j.jnt.2016.11.002。核对存档 v4 物理页 16–17、式 (46)–(47) 有限包络，取两项重放严格区间 (23/40,1459/2520)。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。Blagouchine, JNT 158 (2016) 365–396，DOI 10.1016/j.jnt.2015.06.012（更正 DOI 10.1016/j.jnt.2016.11.002）；本地 arXiv:1501.00740v4 第16–17页 (46)–(47)。复跑 terms=2 得严格区间 (23/40,1459/2520)，仅有限 Bernoulli 包络。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。Blagouchine, JNT 158 (2016) 365–396，DOI 10.1016/j.jnt.2015.06.012（更正 DOI 10.1016/j.jnt.2016.11.002）；本地 arXiv:1501.00740v4 第16–17页 (46)–(47)。R71 实际复跑 terms=2 成功，严格区间 (23/40,1459/2520)，仅有限 Bernoulli 包络。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。R72 reran bernoulli_enveloping_gamma_interval.py --terms 2 --self-test successfully: strict interval (23/40,1459/2520) with next term 1/2520. This is a finite Bernoulli envelope only.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 replay of bernoulli_enveloping_gamma_interval.py with two terms and self-test passed. It produced the strict interval (23/40,1459/2520) with next term 1/2520. Scope remains a finite Bernoulli envelope only.

### 28 · On finite analogues of Dobiński's formula and of Euler's constant via Gregory polynomials

- 版本与身份。Local PDF header: arXiv:2604.01578v1 \[math.NT\], 2 Apr 2026. Author publication list reports it accepted in International Journal of Number Theory; no final paginated version verified. SHA-256 为 `b8766f9be74d0a25c80b04e382449902c83a2c7f60641d746cb4974fd97fc6a4`。
- 本机原文定位。04:P27; 08:G54; local pp. 2–3, Theorem 1.2; https://arxiv.org/abs/2604.01578
- 核对范围。Actual local Theorem 1.2 gives the finite Dobiński/Bessel coefficient recurrence for D_r; the following Theorem 1.3 gives its finite-ring A analogue. The paper explicitly notes that the relevant nonzero/irrationality-type questions remain unknown, and it does not concern the real Euler constant’s irrationality.
- 依赖与状态。finite multiple zeta values in A / Kaneko–Matsusaka–Seki finite gamma analogues / Gregory-polynomial identities and Fermat-quotient finite logarithms candidate — retain only finite-ring identities with their ambient ring; no transfer to real gamma or irrationality is licensed.
- 调用入口。[Gregory 有限类似物](finite-rational-series.md)
- 复核记录。2026-11-30T23:29:22+08:00。adopted-local。component。
- 已采用构件。Local hash, header, Theorem 1.2 and its coefficient-recurrence scope were rechecked. The source depends mathematically on finite multiple-zeta/finite-gamma frameworks, Gregory-polynomial identities and Fermat-quotient finite logarithms. The standard-library script adopts only the integer coefficient recurrence, never a real-gamma approximation or irrationality inference.。 [math-gamma-gregory-series-interval](../../math-gamma-gregory-series-interval/references/dobinski-gregory-finite-analogue.md)
- 采用范围。arXiv:2604.01578v1, 2026-04-02。物理页 2–3。 [主来源](https://arxiv.org/abs/2604.01578v1)

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-gamma-gregory-series-interval@a507367540e06c3f33fcecb2180320e3f5514a82c3a0ea668a5d0289de8ab59d。
- 处置依据。已重算 SHA-256 一致。arXiv:2604.01578v1（2026-04-02，14 页；仅见 accepted notice，未采用终版）物理 pp.2–3 的 Theorem 1.2 给出 b_{r,j} 递推，Theorem 1.3 才进入有限环 A。重放 r=2,n≤9 得 (1,0),(0,1),(1,0),(1,1),(2,2),(5,4),(13,10),(36,29),(109,90),(359,295)。仅采用整数递推；不转移为实 γ 逼近或无理性。现 gamma 索引将该回放写为 Theorem 1.1，和实际 Theorem 1.2 不符。

### 29 · On finite analogues of Euler's constant

- 版本与身份。Local PDF header: arXiv:2401.09935v2 \[math.NT\], 23 Jan 2025. Primary published citation verified: International Mathematics Research Notices IMRN 2025(2), Paper rnae281, DOI 10.1093/imrn/rnae281. SHA-256 为 `7e0ee4d2ba3ade1cda070a8e85c403da74928a3fbbad964a3c24f8394ba43679`。
- 本机原文定位。08:G53; local pp. 1–2; https://arxiv.org/abs/2401.09935; https://doi.org/10.1093/imrn/rnae281
- 核对范围。Actual local abstract defines several finite analogues in A and proves relations among them modulo the Q-span of 1 and finite logarithms. The introduction expressly says it is unknown whether real gamma is irrational and states that the article instead studies finite analogues.
- 依赖与状态。finite multiple zeta values and the Kaneko–Zagier correspondence conjecture / Fermat quotients/finite logarithm / Gregory coefficients and finite regularization of zeta(1) candidate — finite-analogue results are admissible with their conjectural dependencies explicit; no real-gamma irrationality consequence.
- 复核记录。2026-11-30T23:29:22+08:00。scoped-reference。statement。
- 本轮构件复核。Local hash, header and introduction were rechecked. The source works in the finite-multiple-zeta setting with the Kaneko-Zagier correspondence conjecture, Fermat quotients, finite logarithms, Gregory coefficients and finite zeta(1) regularization. It explicitly studies finite analogues rather than real gamma, so no transferable real-gamma tool is adopted.。 [math-euler-constant-irrationality](../../math-euler-constant-irrationality/references/source-scope-gamma.md)
- 采用范围。arXiv:2401.09935v2, 2025-01-23; IMRN 2025(2), rnae281。物理页 14; local pp. 1-2。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:34:22+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The article explicitly studies finite analogues of Euler's constant in the finite-multiple-zeta setting and says real gamma irrationality remains unknown. Its finite logarithms, Fermat quotients and correspondence conjecture do not yield a real-gamma route.。版本 Kaneko, Matsusaka and Seki, arXiv:2401.09935v2 (2025), published in IMRN 2025(2), rnae281, DOI 10.1093/imrn/rnae281. Both archived copies identify the same 14-page preprint.。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The source studies finite analogues of Euler's constant in the finite-multiple-zeta setting and says real gamma irrationality remains unknown. The new Gregory links concern classical finite rational enclosures, not a transfer from this finite-ring framework. this remains scoped context.。版本 Kaneko, Matsusaka and Seki, arXiv:2401.09935v2 (2025), published in IMRN 2025(2), rnae281, DOI 10.1093/imrn/rnae281. Both archived copies identify the same 14-page preprint.。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:16:52+08:00。scoped-context-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The source studies finite analogues of Euler's constant in the finite-multiple-zeta setting and says real gamma irrationality remains unknown. The new Gregory links concern classical finite rational enclosures, not a transfer from this finite-ring framework. this remains scoped context. Wave 36 SHA-256 recheck matched every archived copy. the standalone Farey least-denominator interval does not supply a new use of this source.。版本 Kaneko, Matsusaka and Seki, arXiv:2401.09935v2 (2025), published in IMRN 2025(2), rnae281, DOI 10.1093/imrn/rnae281. Both archived copies identify the same 14-page preprint.。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:40:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Reread the finite-multiple-zeta/finite-adelic analogue paper. It explicitly distinguishes its finite analogues from the unresolved real gamma irrationality problem. its Gregory coefficients do not transfer to the current classical rational-tail enclosure.。版本 Kaneko, Matsusaka and Seki, arXiv:2401.09935v2 (2025), published in IMRN 2025(2), rnae281, DOI 10.1093/imrn/rnae281. both archived copies match.。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Rehashed both archive copies and reread the abstract and introduction. The paper explicitly studies finite analogues and keeps real-gamma irrationality unresolved. Its finite-ring framework and correspondence conjecture do not transfer to the current classical finite enclosures.。版本 Kaneko, Matsusaka and Seki, arXiv:2401.09935v2 (2025), published in IMRN 2025(2), rnae281, DOI 10.1093/imrn/rnae281.。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and both 14-page duplicate extents were recomputed. The published finite-multiple-zeta/finite-adelic analogue explicitly keeps real gamma irrationality unresolved. its finite-ring framework does not transfer to the current classical finite enclosures.。版本 Kaneko, Matsusaka and Seki, arXiv:2401.09935v2 (2025). Published in IMRN 2025(2), rnae281, DOI 10.1093/imrn/rnae281.。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:01:01+08:00。scoped-context-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Published finite-gamma analogues stay in their finite-ring/conjectural framework. no transfer to real gamma or irrationality. The new exact harmonic prime-power detector is separate and narrow.。版本 arXiv:2401.09935v2 (2025). IMRN 2025(2), rnae281。页码或卷页 14。 [主来源](https://doi.org/10.1093/imrn/rnae281)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:19:17+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:12:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:28:51+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。context。
- 复核处置。2026-12-01T13:49:26+08:00。scoped-context-reviewed。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:09:15+08:00。scoped-context-reviewed。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:23:47+08:00。scoped-context-reviewed。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。context。
- 复核处置。2026-12-01T14:55:42+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。context。
- 复核处置。2026-12-01T15:28:53+08:00。scoped-context-reviewed。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:05:31+08:00。scoped-context-reviewed。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:29:23+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T16:47:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:09:43+08:00。scoped-context-reviewed。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:34:30+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。context。
- 复核处置。2026-12-01T17:55:33+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:29:48+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。context。
- 复核处置。2026-12-01T18:53:03+08:00。scoped-context-reviewed。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:25:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。context。
- 复核处置。2026-12-01T19:45:39+08:00。scoped-context-reviewed。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。context。
- 复核处置。2026-12-01T20:02:50+08:00。scoped-context-reviewed。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。context。
- 复核处置。2026-12-02T13:53:41+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:07:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。context。
- 复核处置。2026-12-02T14:25:20+08:00。scoped-context-reviewed。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。scoped-reference。context。
- 复核处置。2026-12-02T15:30:32+08:00。scoped-context-reviewed。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:30:27+08:00。scoped-context-reviewed。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。context。
- 复核处置。2026-12-02T16:54:29+08:00。scoped-context-reviewed。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T17:21:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。context。
- 复核处置。2026-12-02T18:08:08+08:00。scoped-context-reviewed。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。context。
- 复核处置。2026-12-02T19:04:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

### 33 · On the Arithmetic Nature of the Values of the Gamma Function, Euler's Constant, and Gompertz's Constant

- 版本与身份。Tanguy Rivoal, Michigan Mathematical Journal 61(2) (2012), 239–254, DOI:10.1307/mmj/1339011525; local prepublication dated 2011-03-05, hash-verified (234,498 bytes). SHA-256 为 `0bac95bf781ec79692bbcb52e2045b5bc3007b978344ea38d9b5503326812418`。
- 本机原文定位。local PDF p. 1 abstract; p. 2, Theorems 1–2 and inequalities (1.1)–(1.2)
- 核对范围。For rational z&gt;0, Theorem 1 gives a simultaneous lower bound for approximation to (γ+log z,G_0(z)); in particular at least one member is irrational. Theorem 2 gives the corresponding disjunctive transcendence statement for algebraic z. At z=1 this concerns the pair (γ,δ=G_0(1)); it does not prove γ irrational/transcendental by itself. The height is H=max(\|p\|,\|q\|,\|r\|) and the exponent is H^(−3−ε), so this joint normalization must be retained.
- 依赖与状态。Hermite–Padé approximants to 1, exp, and G_α, as identified immediately after Theorem 1 / Nesterenko linear-independence criterion for the quantitative statement / Shidlovskii E-function results for the qualitative joint statement / formal statement/version check only; no γ-only inference adopted formal-version-citation-checked; preserve only its disjunctive γ–G_0(z) scope

- 复核记录。2026-12-01T10:16:52+08:00。version-only。citation。
- 复核处置。2026-12-01T10:16:52+08:00。version-relation-reviewed。-。
- 处置依据。Published identity and cited scope checked. Archived pp. 1–2 state only the joint alternatives for (gamma+log z, G_0(z)). at z=1 this is the pair (gamma, Gompertz constant), not a gamma-only statement. The cited Hermite–Pade/E-function framework is not a currently adopted finite skill component, so no preprint proof dependency or new gate is promoted here.。版本 Tanguy Rivoal, Michigan Mathematical Journal 61(2) (2012), 239–254, DOI 10.1307/mmj/1339011525. archived PDF is the 16-page prepublication dated 2011-03-05, not the 2012 published version.。页码或卷页 16。 [主来源](https://doi.org/10.1307/mmj/1339011525)

### 34 · On the Uniqueness of Ein(1) among Linear Combinations of the Euler-Mascheroni and Euler-Gompertz Constants

- 版本与身份。arXiv:2510.00315v1 \[math.NT\], 2025-09-30; local file hash-verified (269,533 bytes); no journal version identified. SHA-256 为 `809143ef6fea26a2c917ea6a7a5a1679f97c62737d9fa5f263f3f20e7db4116c`。
- 本机原文定位。local PDF p. 1, abstract and equations (1)–(3); p. 2, equations (4)–(9) and the stated imported arithmetic claims; p. 5 proof of the divergent-series uniqueness calculation
- 核对范围。The paper studies the analytic/Borel-summation uniqueness of α=1/e in γ+αδ and records γ+δ/e=Ein(1). It explicitly says neither γ nor δ is known irrational. Its statements about transcendence/disjunctive transcendence are imported from other work; they cannot be promoted to a γ-only result. The exact coefficient is 1/e and δ=−e Ei(−1), not an arbitrary rational coefficient.
- 依赖与状态。Hardy's exponential-integral identity (PDF p. 1, (1)–(3)) / claimed prior Powers (2025) E-function/Siegel–Shidlovskii work for the arithmetic assertions (PDF p. 2, (iii)–(v)) / absolute convergence of the rearranged double series in the uniqueness calculation (PDF p. 5) preprint-audited-with-external-dependency; keep only the α=1/e analytic identity/uniqueness component, with arithmetic claims held pending audit of the cited predecessor
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。SHA and six physical pages verified: arXiv:2510.00315v1. Pages 1 and 5 give the exact analytic interface gamma+delta/e=Ein(1) and prove that the Borel-summable divergent-series cancellation occurs only at alpha=1/e; no gamma-only irrationality claim is used.。定位。physical pp.1--2, Hardy identity (1)--(3); p.5, Proposition 1 uniqueness calculation。全卷 6 页。后续条件。Any arithmetic use of the asserted transcendence/disjunctive-transcendence statements requires audit of the cited external Powers/Rivoal results; the local adoption is only the analytic cancellation identity.。
- 已采用构件。物理页 1, 2, 5。The analytic Borel-cancellation identity concerns the pair (gamma, delta): gamma+delta/e=Ein(1), with alpha=1/e unique in the source's stated divergent-series combination. It is not a gamma-only irrationality route. [方法说明](ein-gamma-delta-uniqueness-ext0360.md)。
- 调用入口。[math-euler-constant-irrationality](ein-gamma-delta-uniqueness-ext0360.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。statement。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-statement-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。重新计算 SHA-256 后一致。实际读取 arXiv:2510.00315v1 第 1--2、5 页：原文明确 gamma+delta/e=Ein(1)，并把发散级数的唯一消去系数限制为 alpha=1/e；它同时明确 gamma 与 delta 的无理性未知。只确认该解析配对恒等式/唯一性陈述，不采纳其引用外部 Powers/Rivoal 的算术断言，也不推出 gamma 单独无理性。安装参考卡位于 math-euler-constant-irrationality 路线。

### 37 · Rational approximants for the Euler-Gompertz constant

- 版本与身份。arXiv:1104.4721v2 \[math.NT\], header dated 2011-11-10, while the manuscript title page says 2018-11-07; local file hash-verified (138,820 bytes); no journal version identified. SHA-256 为 `9083e2e8585a244814b0ca9787dd6ddc302ff69888e28a417025f26d9984401e`。
- 本机原文定位。local PDF p. 1, Main Theorem and Corollaries 1.2–1.3; pp. 13–14, proofs of those corollaries
- 核对范围。It constructs explicit integral/binomial sequences a_m/b_m→−δ for the Euler–Gompertz constant δ, not γ. Corollary 1.2 follows by differentiating the stated uniform limit and using the identity for ∫x^k e^(−x)/(x+1)dx. No denominator-versus-error estimate sufficient for irrationality is asserted or obtained, and its conjectural digamma formula is not a theorem.
- 依赖与状态。uniformity in the proof of Theorem 1.1 before differentiation (PDF pp. 3, 13) / the integral identity in Lemma 3.1 used in Corollary 1.2 (PDF p. 13) / growth/nonvanishing required for irrationality is absent; Conjecture 1.4 remains unselected preprint-audited; δ-approximation component only, metadata-date conflict retained and no irrationality dependency accepted

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The main theorem constructs approximants to the Euler–Gompertz constant delta. The source has no theorem that transfers the construction to Euler's constant gamma or yields an irrationality conclusion.。版本 Bolbachan, Rational approximants for the Euler–Gompertz constant, arXiv:1104.4721v2.。页码或卷页 16。 [主来源](https://arxiv.org/abs/1104.4721)

### 43 · Rational function approximations of the special function e^x E_1(x) and applications to irrationality of Euler-Gompertz constant delta

- 版本与身份。Primary record checked: local file is arXiv:2210.06768v2. No formal publication version was established in this audit. SHA-256 为 `e94116441dbfd20784c10d5ebb74087d1e6fbac16050e0736072b0cab012c7d6`。
- 本机原文定位。Local arXiv PDF pp.1-2,6-7,15-16: abstract; Theorem 4.1; Theorems 7.1-7.2. arXiv:2210.06768v2 (2024-09-22).
- 核对范围。The paper proves convergence and bracketing of a continued fraction for F(x)=e^x E_1(x), and develops rational approximations to the Euler-Gompertz constant delta=F(1). Its proposed irrationality route is conditional on proving delta B_i-A_i is nonzero for every i. It concerns delta, not Euler's constant gamma.
- 依赖与状态。For the only irrationality implication, Theorem 7.2 additionally requires the unproved nonvanishing of every constructed delta B_i-A_i; Theorems 4.1 and 7.1 merely give denominator growth/convergence. Do not transfer delta statements to gamma or suppress this nonvanishing condition. held-adjacent-conditional
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。SHA and 18 pages verified: arXiv:2210.06768v2. The local proof gives explicit P_n,Q_n recurrences, positive denominator lower bounds, and a convergent bracket for F(x)=e^x E_1(x); it is a reusable continued-fraction enclosure for delta=F(1), not Euler's gamma.。定位。physical pp.6--7, (3.2), (4.1)--(4.4), Theorem 4.1; pp.15--16, Theorems 7.1--7.2。全卷 18 页。后续条件。For an irrationality conclusion one must prove the source's separate nonvanishing delta B_i-A_i for every constructed difference; the paper does not establish it.。
- 已采用构件。物理页 1, 6, 7, 15, 16。For x>0, construct the source's P_n(x),Q_n(x) continued-fraction convergents for F(x)=e^xE_1(x); delta=F(1) only. The irrationality implication requires independently proving every delta B_i-A_i is nonzero. [方法说明](../../math-gamma-continued-fraction-recurrence/references/euler-gompertz-cf-bracketing-ext0035.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。statement。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-statement-rechecked。math-gamma-continued-fraction-recurrence@5de359aaa5790fcbe45241140ad738c992ea16bc485697be9928609fe531261d。
- 处置依据。已重算 SHA-256（1,995,294 bytes）一致；arXiv:2210.06768v2（2024-09-22，未建立正式发表版本）。物理页 6--7 实读 (3.2)、(4.2)--(4.4) 与 Theorem 4.1 的 x>0 分母下界；页 15--16 明示 δ=F(1) 的无理性仅在每个 δB_i−A_i 非零时成立。仅保留 F(x)=e^xE_1(x) 的条件性 continued-fraction bracket，不转移到 Euler γ。

### 46 · Series and Product Representations of Gamma, Pseudogamma and Inverse Gamma Functions

- 版本与身份。Formal primary version checked at Maple Transactions: published 2025-02-23 (the local PDF also carries arXiv:2301.09699v4, 2025-03-13). SHA-256 为 `d8ba69ea1fed0411461239e7902cf52941e3427245a3890d8ea4b9c63d5a51b3`。
- 本机原文定位。Local PDF pp.1-2,3-5,9: abstract; Theorems 2.1-2.2 and 2.6; Corollary 2.7; Conjecture 3.1. Formal article: Maple Transactions 5(1) (2025), Article 16090, DOI 10.5206/mt.v5i1.16090.
- 核对范围。The formally proved Newton-series identities include 1/Gamma(x+1) for x&gt;0 (Theorem 2.1) and the Gamma Newton series for real x&gt;=1 (Theorem 2.6); Corollary 2.7 gives a rational-term series for Euler's constant. The inverse-Gamma Newton series is explicitly Conjecture 3.1. None of the identities is an irrationality proof for gamma.
- 依赖与状态。Use only the stated convergence domains and the Laguerre/Newton interpolation bounds. Do not invoke the inverse-Gamma proposal as a theorem, and do not infer arithmetic information about the sum of the rational gamma series without a separately proved denominator/error certificate. candidate-computational-identity
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。SHA and ten pages verified against the formal Maple Transactions article (5(1), Article 16090, DOI 10.5206/mt.v5i1.16090). Theorem 2.6 and Corollary 2.7 provide a rational-term Newton-series representation of gamma with a stated convergence derivation; inverse-Gamma is explicitly only Conjecture 3.1.。定位。physical pp.3,5, Theorems 2.1, 2.6 and Corollary 2.7; p.9, Conjecture 3.1。全卷 10 页。后续条件。To use the rational series in irrationality work, separately provide denominator/height and nonzero error bounds along an infinite index set; the identity alone supplies neither.。
- 已采用构件。物理页 1, 3, 5, 9。Evaluate the published rational-term Newton series for gamma under its stated real convergence domain. It is an exact identity, not an irrationality certificate; inverse-Gamma Newton series remains conjectural. [方法说明](rational-newton-gamma-series-ext0023.md)。
- 精确复算。由正项积分另证尾差小于 4/N，N 为有限截断指标。
- 调用入口。[math-euler-constant-irrationality](rational-newton-gamma-series-ext0023.md)。

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。citation。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-citation-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。SHA-256 与 arXiv:2301.09699v4 原件一致；正式版为 Maple Transactions 5(1) (2025), Article 16090, DOI 10.5206/mt.v5i1.16090。依正式发表文献规则仅核对版本与引文；不把其中 inverse-Gamma 猜想当作定理。

### 50 · The Digamma function, Euler-Lehmer constants and their p-adic counterparts

- 版本与身份。Primary record checked: local file is arXiv:1308.6451v1. No formal-journal version was established in this audit. SHA-256 为 `0ed3930e598ff000ddd1411453973c6f9dfef851b90db4a94f3bba63ecf4c177`。
- 本机原文定位。Local arXiv PDF pp.1-4: abstract; Theorems 1.1-1.8 and definitions. arXiv:1308.6451v1 (2013-08-29).
- 核对范围。Theorem 1.2 says at most one member of the indicated infinite archimedean set {gamma} union {psi(r/n)} is algebraic; this does not decide whether gamma itself is algebraic. Theorems 1.3-1.8 concern p-adic Euler-Lehmer constants and p-adic digamma values in C_p, including distinctness and 'at most one algebraic' assertions, so they are not archimedean gamma irrationality results.
- 依赖与状态。Keep the domains separate: the classical digamma identity is archimedean, whereas the p-adic function uses log_p, a fixed embedding into C_p, and its own Euler-Lehmer constants. Selected results rely on the cited Murty-Saradha inputs; no cross-domain transfer is justified. guardrail-archimedean-padic

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The archimedean at-most-one-algebraic statement concerns a family containing gamma, while the remaining theorems concern p-adic constants. Neither isolates a classical gamma irrationality conclusion.。版本 Chatterjee and Gun, Acta Arithmetica 162 (2014), 199–213, DOI 10.4064/AA162-2-4. The archived copy is arXiv:1308.6451v1.。页码或卷页 13。 [主来源](https://doi.org/10.4064/AA162-2-4)

### 52 · The generalized-Euler-constant function γ(z) and a generalization of Somos's quadratic recurrence constant

- 版本与身份。Local PDF identifies arXiv:math/0610499v1 (2006-10-16); primary published version: J. Sondow and P. Hadjicostas, Journal of Mathematical Analysis and Applications 332(1) (2007), 292–314, DOI 10.1016/j.jmaa.2006.10.064. SHA-256 为 `bfb366f2eb7595081072b9a8c43804794e162bc92faa75d9ad2af1e67a8b340d`。
- 本机原文定位。07:EXT-0286 / 08:G19; local PDF pp. 1–5, Theorem 1; pp. 18–25, Theorems 13 and 16
- 核对范围。Defines γ(z)=Σ_{n≥1}z^{n−1}(1/n−log((n+1)/n)) for \|z\|≤1, with γ(1)=γ and γ(−1)=log(4/π). Theorem 1 gives polylogarithm series; Theorem 13/root-of-unity formulas and Theorem 16 derivative formulas are exact identities. They do not establish irrationality of γ or of the displayed special values.
- 依赖与状态。Proofs use absolutely convergent rearrangements and analytic continuation via the Lerch transcendent; root-of-unity evaluations use the Weierstrass product for Γ, and derivative evaluations use the Kinkelin–Bendersky hyperfactorial/Barnes G machinery. candidate — exact generalized-Euler-constant/roots-of-unity identity toolkit only; preserve the γ(z), base, and Γ/Barnes scope and do not promote it to an irrationality result.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The checked theorem pages define the generalized Euler-constant function and root-of-unity identities. They do not yield an irrationality statement for Euler's constant or its displayed special values.。版本 Sondow--Hadjicostas, Journal of Mathematical Analysis and Applications 332(1) (2007), 292--314. Local text is arXiv:math/0610499v1.。页码或卷页 26。 [主来源](https://doi.org/10.1016/j.jmaa.2006.10.064)

### 53 · Transcendence of generalized Euler-Kronecker constants

- 版本与身份。Local source is arXiv:2402.13138 (8 pp); primary version verified as N. Kandhil and R. Lunia, Bulletin of the Australian Mathematical Society 109(3) (2024), 464–470, DOI 10.1017/S0004972723000631 (online 2023-07-10). SHA-256 为 `ab88b3f19e96e87f0ae83c2266fbf137dd2b838076cf43ec3c122fcbaba41e86`。
- 本机原文定位。08:G55; local PDF pp. 1–7, especially Theorem 1.2 and Lemmas 2.3, 3.2–3.3
- 核对范围。For a fixed number field K and prime-ideal subsets Ω_i satisfying the stated summability and finite asymmetric-difference hypotheses, Theorem 1.2 proves that at most one γ_K(Ω_i)/δ_K(Ω_i) is algebraic. The K=Q specialization is a family statement; it neither proves γ irrational nor applies to arbitrary generalized-Euler data without its hypotheses.
- 依赖与状态。The local proof chain is explicit: ideal-counting/partial summation gives Lemma 2.2; finite/infinite Ω formulae give Lemma 3.2/Corollary 3.3; subtracting two alleged algebraic values reduces to logarithms of rationals and invokes Lindemann's theorem plus unique factorisation. candidate — narrowly use the Euler–Kronecker family separation theorem with all Ω/K hypotheses recorded; no direct Euler-constant irrationality claim.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。Theorem 1.2 concerns a constrained family of Euler--Kronecker constants over a number field. Its at-most-one-algebraic conclusion does not decide Euler's constant.。版本 Kandhil--Lunia, Bulletin of the Australian Mathematical Society 109(3) (2024), 464--470. Local text is arXiv:2402.13138v1.。页码或卷页 8。 [主来源](https://doi.org/10.1017/S0004972723000631)

### 54 · Transcendental values of the digamma function

- 版本与身份。Primary version verified: M. Ram Murty and N. Saradha, Journal of Number Theory 125(2) (2007), 298–318, DOI 10.1016/j.jnt.2006.09.017; local PDF is the publisher-formatted article. SHA-256 为 `648488550f5b1d82037741593d1287bbfac0d3fb4e1cb85193b6e22b753d46eb`。
- 本机原文定位。04:P28 / 08:G28; local PDF pp. 1–5, Theorems 1, 3, 4, 8–10
- 核对范围。For q&gt;1, Theorem 1 proves ψ(a/q)+γ transcendental (1≤a&lt;q); Theorem 3 says at most one among γ and ψ(a/q) for reduced residues is algebraic; Theorem 8 gives the analogous at-most-one assertion for Euler–Lehmer γ(a,q). It does not decide γ itself.
- 依赖与状态。Gauss's rational-argument digamma formula and the Hurwitz zeta functional equation reduce the values to logarithms; Baker linear forms in logarithms and cyclotomic linear-independence/non-vanishing inputs supply the transcendence statements. candidate — classical rational-argument digamma/Euler–Lehmer tool with q&gt;1 and reduced-residue conditions; retain the at-most-one qualifier for γ.

- 复核记录。2026-11-30T20:20:00+08:00。adopted-local。component。
- 本次依据。已重算本机正式 PDF 的 SHA-256 并实读物理页 1--4。Theorem 1 gives transcendence of \(\psi(a/q)+\gamma\) for \(q>1\), while Theorem 3 only gives an at-most-one-algebraic statement involving \(\gamma\)。定位。physical pp.1--4, abstract, Gauss formula, Theorems 1, 3--4。全卷 21 页。后续条件。Reduce the rational argument, retain the trigonometric-logarithmic Gauss expression, and do not infer anything about \(\gamma\) alone。
- 已采用构件。物理页 1, 3, 4。Exact finite Gauss decomposition and theorem-admission gate for a reduced rational digamma argument. [方法说明](rational-digamma-gauss-admission.md)。

### 55 · Transcendental values of the p-adic digamma function

- 版本与身份。Primary version verified: M. Ram Murty and N. Saradha, Acta Arithmetica 133.4 (2008), 349–362, DOI 10.4064/aa133-4-4; local PDF is the journal article. SHA-256 为 `9a1456601d7d6e300be7f937a3f5f73c1b5b0208814a4f9696fdb8302a76da69`。
- 本机原文定位。04:P32; local PDF pp. 1–4, Theorems 1–2; pp. 10–12, their proofs
- 核对范围。For Diamond's p-adic constants, Theorem 1 (prime q) gives at most one algebraic member of {γ_p,γ_p(r,q)}. Theorem 2 gives transcendence of ψ_p(r/p)+γ_p when q=p, and of p^N/(p^N−1)H'_N(r/q)+γ_p when q≠p with p^N≡1 mod q. It is not a theorem about classical γ or Morita's Γ_p without the stated identification.
- 依赖与状态。Uses Diamond's p-adic log-gamma/digamma setup, p-adic Hurwitz zeta/L-functions and Okada non-vanishing, cyclotomic-unit multiplicative independence, and Kaufman's p-adic linear-forms-in-logarithms result. candidate — p-adic-only module; keep prime/modulus, Diamond-function, and logarithm-normalization hypotheses explicit.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The theorems concern Diamond's p-adic digamma values and p-adic Euler constants. They cannot be transferred to the classical archimedean Euler constant without a separate identification.。版本 Murty and Saradha, Acta Arithmetica 133 (2008), 349–362, DOI 10.4064/aa133-4-4.。页码或卷页 14。 [主来源](https://doi.org/10.4064/aa133-4-4)

### 57 · Continued Fractions and Irrationality Measures for Chowla–Selberg Gamma Quotients

- 版本与身份。Local PDF metadata: arXiv:2510.00215v5, dated 2026-09-29. Author publication list describes an Algebra & Number Theory version as ‘to appear’; no journal VoR treated as verified here. SHA-256 为 `c2746cbbdb3c30b9c44741fe728573b42ad56ad16cba150020421ebb944928fc`。
- 本机原文定位。08:P39-02; local PDF pp. 1–3, 16–19, 20–25; actual PDF heading and arXiv metadata
- 核对范围。This is not the bundled P39 title. It defines CS(D) and proves explicit irrationality-measure bounds for 20 listed Chowla–Selberg gamma quotients/algebraic multiples; e.g. Theorem 6.2 gives μ(CS(−3))&lt;5.548, μ(CS(−7))&lt;5.282, and qualifying bounds for other CS(D). It does not concern Euler's γ, arbitrary Γ values, or p-adic quotients.
- 依赖与状态。Preprint proof chain inspected: hypergeometric/CM evaluations and continued fractions (Sections 4–6) supply rational approximants; Lemma 1.2 turns decay plus denominators into measures; Theorem 7.3 gives denominator control and Proposition 7.7 uses prime-distribution asymptotics. Theorem 6.2 depends on this whole chain, not just numerical CF recognition. candidate — preprint theorem may be used only for the named CS(D) quotients and its stated irrationality-measure bounds after retaining its complete denominator/CM hypotheses; title corrected from the mixed P39 bundle.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The explicit irrationality-measure bounds apply to named Chowla–Selberg Gamma quotients under the source's continued-fraction and denominator arguments. They do not concern Euler's constant gamma.。版本 Cohen and Zudilin, Continued Fractions and Irrationality Measures for Chowla–Selberg Gamma Quotients, arXiv:2510.00215v5.。页码或卷页 29。 [主来源](https://arxiv.org/abs/2510.00215)

### 58 · Variations on a theme of Apéry

- 版本与身份。Local PDF metadata: arXiv:2501.10090v3, dated 2025-11-03. No primary journal version was verified; handle as a preprint. SHA-256 为 `e0901974899d5586080816194e8bccfa7b473aa4497eab44e3ab7e710bc93808`。
- 本机原文定位。08:P39-01; local PDF pp. 1–4 (especially Theorem 2.1 and its warning), pp. 5–16
- 核对范围。This is the other P39 PDF, not a Chowla–Selberg irrationality-measure paper. It produces elegant rapidly convergent continued fractions, including a CF for (Γ(1/4)/Γ(3/4))^4 in Theorem 2.1 and period/quasiperiod quotients. The authors explicitly state that it gives no new irrationality results; for the displayed γ quotient the common denominators are too large for such a conclusion.
- 依赖与状态。Actual preprint derivations use Apéry acceleration/continued-fraction transformations, Ramanujan gamma-quotient CFs, Euler–Beukers integrals with creative telescoping, and Chowla–Selberg/modular period evaluations; the relevant obstruction is the denominator growth explained on local PDF p. 4. held — retain as a continued-fraction discovery/recurrence source, but prohibit use as an irrationality proof or as evidence about Euler's γ; title corrected from the mixed P39 bundle.
- 复核记录。2026-11-26T18:11:16+08:00。adopted-local。component。
- 本次依据。SHA and 16 pages verified: arXiv:2501.10090v3. Theorem 2.1 gives a specific shifted-Apery continued fraction and recurrence for (Gamma(1/4)/Gamma(3/4))^4, with two local derivations; p.4 supplies the exact common-denominator obstruction to an irrationality inference.。定位。physical pp.1--4, Theorem 2.1, recurrence (1), and denominator-growth warning。全卷 16 页。后续条件。Use a separate denominator-growth certificate before attempting any arithmetic conclusion; source explicitly says it provides no new irrationality results and it is not a result about Euler's gamma.。
- 已采用构件。物理页 1, 2, 3, 4。Use the shifted-Apery recurrence/continued fraction only to approximate (Gamma(1/4)/Gamma(3/4))^4. The source proves no irrationality result and explicitly records inadequate common-denominator growth. [方法说明](../../math-gamma-continued-fraction-recurrence/references/apery-shifted-gamma-quotient-cf-ext039.md)。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-gamma-continued-fraction-recurrence@5de359aaa5790fcbe45241140ad738c992ea16bc485697be9928609fe531261d。
- 处置依据。arXiv:2501.10090v3（2025-11-03；16 页；未核得期刊版）与本机原件哈希一致。物理页 3 的 Theorem 2.1、页 4 的递推 (1) 确为 (Γ(1/4)/Γ(3/4))^4 的移位 Apéry 连分数；以两组有理初值精确回放至 n=5，递推恒等式均成立。页 4 明言公分母增长不足，未采用无理性结论或 Euler 常数结论。

## 算术 Gevrey、特殊函数与指数动机

### 17 · Euler’s constant and exponential motives

- 版本与身份。Javier Fresán lecture slides (Pisa/Regulation V, dated 2024-06-03 in the hosted copy); non-refereed talk material, no formal publication verified. SHA-256 为 `27c9bff0c49ce226b1fa34fdaa532453b18f6ed57c0dbb8501b4cc372ddd8b0b`。
- 本机原文定位。local scanned 8-page lecture slides, pp. 1–8; no numbered proposition/proof recoverable from this scan
- 核对范围。Expository lecture connecting γ to an exponential-motive extension and period conjectures; the slide deck is not a formal-paper proof source.
- 依赖与状态。The slides state they are based on joint work with Peter Jossen; the substantive construction/proofs are in the separate local Exponential motives preprint (SHA 7da885c162606b3c7a2b377d532e59097e51a6856c7f9ba75071d559d2e5ebf5), §12.8. / No standalone proof pages or independently auditable theorem are present in this scanned talk file. blocker: use only as a pointer to the Fresán–Jossen preprint; do not distill it as a proof-bearing skill source.

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。The scanned slides are an expository pointer to joint work with Jossen and contain no independently auditable theorem proof. The conditional exponential-period consequences remain outside the operational gamma routes.。版本 Fresán, Euler's constant and exponential motives, lecture slides dated 2024-06-03. No refereed version was verified.。页码或卷页 8。 [主来源](https://javier.fresan.perso.math.cnrs.fr/beijing.pdf)

### 19 · Exponential Motives（及专论 Euler's constant and exponential motives）

- 版本与身份。Javier Fresán and Peter Jossen, Exponential motives, authors' 2024 preprint (local PDF created 2024-04-11); no peer-reviewed publication version verified. SHA-256 为 `7da885c162606b3c7a2b377d532e59097e51a6856c7f9ba75071d559d2e5ebf5`。
- 本机原文定位。local 2024 preprint pp. 277–284 (§12.8): integral (12.8.0.1), Definition 12.8.2, period matrix §12.8.5, Proposition 12.8.7, Corollaries 12.8.8, 12.8.12
- 核对范围。Constructs an exponential motive M(γ), a nontrivial extension 0→Q(0)→M(γ)→Q(−1)→0, whose displayed period matrix contains γ. The algebraic-independence/transcendence conclusions in Corollaries 12.8.8/12.8.12 are conditional on the exponential period conjecture.
- 依赖与状态。The construction depends on the preceding development of the exponential-motive category and comparison isomorphism (Chs. 2–8), plus rapid-decay/de Rham computations in §12.8. / The γ integral identity is attributed to Belkale–Brosnan in §12.8; Proposition 12.8.7 has a local proof, whereas corollaries explicitly assume Conjecture 8.2.6. held: rigorous conditional motivic framework, not an unconditional irrationality/transcendence method; preserve the period-conjecture premise.
- 复核记录。2026-11-26T18:11:16+08:00。candidate。dependency。
- 本次依据。SHA and 301 physical pages verified for the authors' 2024 preprint. Section 12.8 explicitly constructs M(gamma) and proves it is a non-split exponential-motive extension with gamma in its period data; its transcendence corollaries are explicitly conditional on the exponential period conjecture.。定位。physical pp.277--284, especially (12.8.0.1), Definition 12.8.2, Proposition 12.8.7, Corollaries 12.8.8 and 12.8.12。全卷 301 页。后续条件。A usable motive tool needs a formal caller interface for exponential motives, realizations and comparison maps; any arithmetic conclusion additionally requires the exponential period conjecture (Conjecture 8.2.6).。
- 复核记录。2026-11-26T19:04:42+08:00。adopted-local。component。
- 本次依据。The actual preprint constructs a rank-two exponential motive M(gamma), computes a period matrix containing gamma, and proves its non-split Q(0)-by-Q(-1) extension. The only arithmetic consequences recorded here retain the explicitly stated exponential-period-conjecture premise.。定位。physical pp. 277--284, (12.8.0.1), Definition 12.8.2, period matrix in 12.8.5, Proposition 12.8.7, Corollaries 12.8.8 and 12.8.12。全卷 301 页。后续条件。Use of the period matrix needs the source's exponential-motive category and Betti/de Rham comparison framework. Algebraic independence or transcendence additionally requires Conjecture 8.2.6, the exponential period conjecture.。
- 已采用构件。物理页 277, 278, 279, 280, 281, 282, 283, 284。Use the exponential-motive extension and period matrix only with the source category and comparison framework. Every algebraic-independence or transcendence conclusion must explicitly assume the exponential period conjecture. [方法说明](exponential-motive-conditional-gate-fresan-jossen.md)。

### 23 · Is Euler's constant a value of an arithmetic special function?

- 版本与身份。Local cover: HAL hal-01619235v2, submitted 20 Dec 2017. Author bibliography classifies it as “survol (2017), 10 pages”/unpublished note; no journal publication verified. SHA-256 为 `acd3276a65159df6792b07f048900a0bdaa9a7ac9fcef270d909cdba9e0808bd`。
- 本机原文定位。07:EXT-0606; local pp. 1–4, 10–11; https://hal.science/hal-01619235v2; https://rivoal.perso.math.cnrs.fr/articles/cteuler.pdf
- 核对范围。Actual local abstract and discussion explicitly say that no representation proves gamma is an E-, G-, or M-function value at an algebraic point; the note argues this is plausibly impossible and supplies representation/series context. It is a 10-page survey note, not a proof of irrationality or transcendence.
- 依赖与状态。Siegel–Shidlovsky, Chudnovsky and Nishioka results are discussed but not applicable to gamma / known Vacca-type identities and cited E/G/M-function arithmetic theory held — route only as a status/obstruction source; do not infer arithmetic properties of gamma from its representations.
- 复核记录。2026-11-26T18:11:16+08:00。citation。citation。
- 本次依据。SHA and 11 pages verified: HAL hal-01619235v2. This is an unpublished survey/status note; its extractable abstract explicitly says no displayed representation proves gamma an E-, G-, or M-function value at an algebraic point. The local text encoding is unsuitable for theorem-level operational extraction and the paper itself presents no such tool.。定位。physical pp.1--2 (HAL cover and abstract/status statement); p.10 (survey conclusion)。全卷 11 页。后续条件。Use only as a pointer/status citation; for any arithmetic-function admission test, supply a primary proof source with explicit function, algebraic point, differential/functional equation, and normalization.。

### 45 · Relations between values of arithmetic Gevrey series, and applications to values of the Gamma function

- 版本与身份。Primary record checked: local file is arXiv:2301.13518v1. No formal-journal version was established in this audit. SHA-256 为 `0f08c970d28d4fcfc7b26b64c0f55ccc6d6f05241ecaaaaab3c8693fc7a16140`。
- 本机原文定位。Local arXiv PDF pp.1-4: abstract; Theorems 1-3 and Corollary 1. arXiv:2301.13518v1 (2023-01-31).
- 核对范围。Unconditionally, Theorem 1 relates the value rings G, E, D for arithmetic Gevrey orders 0,-1,1. The statements on Gamma derivatives at nonintegral algebraic points, Gompertz delta, and Euler gamma not lying in E are conditional: Theorem 2 assumes E cap D=Q, while Theorem 3/Corollary 1 assume Conjecture 2. This paper does not prove irrationality of Euler's constant gamma.
- 依赖与状态。Preserve three distinct Gevrey regimes: E-functions (order -1), analytic continuations of G-functions (0), and divergent E-functions/renormalized values D (1), with a specified non-anti-Stokes summation direction. Selected arithmetic conclusions require exactly the stated conjecture(s), so no conditional consequence may enter an unconditional gamma skill. conditional-framework

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。Theorems 2--3 impose E cap D or Conjecture 2. They give a conditional arithmetic-Gevrey framework and no unconditional Euler-constant irrationality criterion.。版本 Fischler--Rivoal, arXiv:2301.13518v1, 2023. The local 18-page preprint is the checked text.。页码或卷页 18。 [主来源](https://arxiv.org/abs/2301.13518v1)

### 48 · Séries Gevrey de type arithmétique, II. Transcendance sans transcendance

- 版本与身份。Formal primary version checked: Ann. of Math. 151 (2000), 741-756; local file is arXiv:math/0003239v1. SHA-256 为 `676b0f33a59c84107bf0607fcfc22b1b7b019f346880207cf19de5ede75a6fe8`。
- 本机原文定位。Local arXiv PDF pp.1-4: introduction; Theorem 2.1.1 and Lemma 2.1.2. Formal article: Annals of Mathematics 151 (2000), 741-756; arXiv:math/0003239v1.
- 核对范围。Part II studies values of holonomic arithmetic Gevrey series of nonzero order. Theorem 2.1.1 applies to an order s&lt;0 series with algebraic/denominator growth and a minimal annihilator, under vanishing at an algebraic point at every infinite place; it yields a local solution basis. Its Lindemann-Weierstrass and E-function consequences are structural results, not a result on Euler's constant gamma.
- 依赖与状态。Its proofs explicitly build on Part I's singularity/purity theorems and distinguish arithmetic Gevrey orders below zero from positive-order divergent series, including p-adic summability phenomena. Do not identify formal p-adic equalities such as sum n n!=-1 with an archimedean gamma statement. foundational-framework

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。Part II is a structural theorem for holonomic arithmetic Gevrey series under its stated order, annihilator, and algebraic-point hypotheses. It does not provide such a verified representation for gamma.。版本 André, Annals of Mathematics 151 (2000), 741–756. The archived copy is arXiv:math/0003239v1.。页码或卷页 16。 [主来源](https://arxiv.org/abs/math/0003239)

### 49 · Séries Gevrey de type arithmétique, I. Théorèmes de pureté et de dualité

- 版本与身份。Formal primary version checked: Ann. of Math. 151 (2000), 705-740; local file is arXiv:math/0003238v1. SHA-256 为 `6f2b59f64f44cf46904d9013a505ab57160695975ca96b797560f606854a9ef4`。
- 本机原文定位。Local arXiv PDF pp.1-4: introduction, purity and duality theorems. Formal article: Annals of Mathematics 151 (2000), 705-740; arXiv:math/0003238v1.
- 核对范围。Part I defines arithmetic and Nilsson-Gevrey series and proves purity/duality for a minimal polynomial-coefficient differential operator. For s not equal to 0 it controls nontrivial singularities and exchanges order s at 0 with -s at infinity; for s=0 it is the G-function/Fuchsian regime. These are conditional-on-hypotheses structural tools, not a gamma irrationality theorem.
- 依赖与状态。Application requires a verified holonomic arithmetic (Nilsson-)Gevrey representation, minimal annihilator, correct sign/order s, and the specified sector/Stokes qualification in the duality statement. The use of p-adic analysis for the s=0/G-operator portion cannot be silently replaced by an archimedean statement. foundational-framework

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。-。
- 处置依据。Part I proves purity and duality for arithmetic Nilsson–Gevrey series. Its hypotheses require a verified differential operator, order, and sector data, none of which turns this source into a theorem on Euler's constant.。版本 André, Annals of Mathematics 151 (2000), 705–740. The archived copy is arXiv:math/0003238v1.。页码或卷页 36。 [主来源](https://arxiv.org/abs/math/0003238)

### 59 · Generalized Eta constants from Gumbel moments

- 版本与身份。Michael R. Powers, arXiv:2511.01849v7, dated 13 Apr 2026; no published version was located in this review. SHA-256 为 `d21affc210dfe9ba7d57c6233052be25f165b6ea305ad83f6c4e4cafea49d40b`。
- 本机原文定位。08:G52; local physical pp. 1--2, equations (5)--(9).
- 核对范围。The displayed identity defines \(\eta(r)=-r!\sum_{k\ge1}(-1)^k/(k^r k!)\) and gives \(\eta(r)=\gamma(r)+\delta(r)/e\), hence \(\eta(1)=\gamma+\delta/e\).  For every supplied finite order and truncation, the terms have decreasing positive magnitudes, so an alternating-series enclosure is independently checkable with rational arithmetic.
- 依赖与状态。The interval component uses only equations (5), (7)--(9) and the elementary alternating-series remainder theorem. It does not rely on the preprint's subsequent claims about algebraic independence or transcendence, and it cannot isolate \(\gamma\) from \(\eta(1)\). adopted-local — finite generalized-Eta enclosure and rational candidate exclusion only.
- 复核记录。2026-11-30T21:40:00+08:00。adopted-local。component。
- 已采用构件。For \(r\ge0\), compute two consecutive exact partial sums as strict endpoints for \(\eta(r)\). [方法说明](gumbel-eta-alternating-interval.md)。

- 复核记录。2026-12-02T16:30:27+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:30:27+08:00。adopted-component-rechecked。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。核对 Powers arXiv:2511.01849v7 式 (5)、(7)–(9)。一阶四项的下一项界为 1/600，重放 η(1)=γ+δ/e 的区间 (229/288,5737/7200)，排除 4/5。

- 复核记录。2026-12-02T16:54:29+08:00。adopted-local。component。
- 复核处置。2026-12-02T16:54:29+08:00。adopted-component-rechecked。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。Powers, arXiv:2511.01849v7，第1–2页 (5),(7)–(9)。复跑 eta(1),order=1,terms=4 的严格区间 (229/288,5737/7200)，下一项界 1/600，排除候选4/5；仅 eta(1)，不构成 gamma 单独包络或无理性结论。

- 复核记录。2026-12-02T17:21:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T17:21:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。Powers, arXiv:2511.01849v7，第1–2页 (5),(7)–(9)。R71 实际复跑 eta(1),order=1,terms=4 成功，严格区间 (229/288,5737/7200)，下一项界 1/600，排除候选4/5；仅 eta(1)，不构成 gamma 单独包络或无理性结论。

- 复核记录。2026-12-02T18:08:08+08:00。adopted-local。component。
- 复核处置。2026-12-02T18:08:08+08:00。adopted-component-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。R72 reran gumbel_eta_interval.py --order 1 --terms 4 --candidate 4/5 --self-test successfully: strict eta(1) interval (229/288,5737/7200), next-term bound 1/600, and 4/5 excluded. It is not a gamma-only enclosure or irrationality result.

- 复核记录。2026-12-02T19:04:19+08:00。adopted-local。component。
- 复核处置。2026-12-02T19:04:19+08:00。adopted-component-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。R73 replay of gumbel_eta_interval.py at order 1 with four terms and self-test passed. It produced eta(1) in (229/288,5737/7200), next-term bound 1/600, and excluded 4/5. Scope remains an eta(1) finite interval only.


## 素数间隙与有界整数块

### 59 · On the mean square gap between primes

- 版本与身份。Julia Stadlmann，arXiv:2212.10867v2，2026-10-25，71 页。arXiv 题录标明已获 Mathematische Zeitschrift 接收。SHA-256 为 5f36c9f967da2be720b42f25e48d398ffef71fc385561d9c7d47b2e1adede549。 [固定版本](https://arxiv.org/abs/2212.10867v2)
- 本机原文定位。第 1 节 Theorem 1，第 2.5 节式 (2.8)–(2.10) 的平方间隙计数归约。
- 核对范围。对每个固定 \(\varepsilon>0\)，以 \(p_i\le X\) 为截断的素数平方间隙和上界为 \(O_\varepsilon(X^{1.23+\varepsilon})\)。第 2.5 节从长区间减去有限少的坏起点，在双尺度分解中使用 Lemma 1 的短长区间比较及 Proposition 3 的 prime minorant。作为欧拉常数项目输入，固定移位阶数后首尾截断单元仅合并有界多个素数间隙。
- 依赖与状态。conditional-framework。有限 Farey 核验直接筛素数并计算间隙，平方间隙定理只用于渐近推论。论文 §6.3 的计算机积分留在原文的证明依赖范围。
- 调用入口。[math-euler-constant-irrationality](../SKILL.md) · [素数单元及 Farey 零输出](hasse-prime-cell-zero-output.md)

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T14:23:47+08:00。dependency-rechecked。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。核对 Theorem 1 的无条件平方间隙和、§2.5 的短长区间小量转移及 R53 的首尾截断。渐近语句保留作者的 Dirichlet 多项式与 Harman 筛输入。有限 Farey 核验直接重算间隙。

- 复核记录。2026-12-01T14:55:42+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T14:55:42+08:00。dependency-rechecked。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T15:28:53+08:00。dependency-rechecked。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T16:05:31+08:00。dependency-rechecked。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T16:29:23+08:00。dependency-rechecked。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T16:47:48+08:00。dependency-rechecked。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T17:09:43+08:00。dependency-rechecked。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T17:34:30+08:00。dependency-rechecked。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T17:55:33+08:00。dependency-rechecked。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T18:29:48+08:00。dependency-rechecked。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T18:53:03+08:00。dependency-rechecked。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T19:25:04+08:00。dependency-rechecked。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T19:45:39+08:00。dependency-rechecked。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T20:02:50+08:00。dependency-rechecked。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T13:53:41+08:00。dependency-rechecked。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:07:19+08:00。dependency-rechecked。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T14:25:20+08:00。dependency-rechecked。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T15:30:32+08:00。dependency-rechecked。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:30:27+08:00。dependency-rechecked。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T16:54:29+08:00。dependency-rechecked。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T17:21:19+08:00。dependency-rechecked。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T18:08:08+08:00。dependency-rechecked。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-02T19:04:19+08:00。dependency-rechecked。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。
