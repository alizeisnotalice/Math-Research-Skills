# 附件文献的补充文献

[回到索引](README.md)。

## AI03a · More than two thirds of the zeros of the Riemann zeta function lie on the critical line

- 原件。2026-08-11 Claude/Anthropic manuscript；本地旧稿，另有作者署名更新稿，未见正式发表版本。PDF 物理页 1, 2, 3。SHA-256 19f827bee5834d61aa6dd756cdaea582492703ddbfd6bdc2058de10b93f7e814。
- ζ 零点临界线比例的秩—迹方法。Theorem A；§1.2 的 (Z)、(P)、(L) 链。在其列出的显式公式和二阶矩输入下，有限压缩 Weil Hermitian 形式的正惯性/秩—迹不等式把简单临界线零点比例下界化为 2-R(ψ)，指标窗给出 2/3。
- 条件或证据待查。结论决定性依赖非临界线零点下的块惯性分解、Aryan/BGSTB 的无条件二阶矩及所称 Lean 形式化；本次未逐项复核这些外部输入和全证明。 只核对首三页的陈述和证明架构；旧稿被同批作者署名版本取代，不能作为已部署定理。
- 第五批定向筛选。duplicate_held。SHA and physical pp. 1--3 match collection-04 and supplemental-batch-001 review 04-01. This is the obsolete 2026-08-11 Claude/Anthropic manuscript; its Theorem A and §1.2 (Z)/(P)/(L) rank--trace chain were already held because the block-inertia and second-moment dependencies were not proof-audited. 定位。physical pp. 1--3; Theorem A; §1.2 (Z), (P), (L) 后续条件。No new adoption. If re-opened, audit the author-signed successor's full finite-compression block decomposition, tail estimate, and stated external second-moment inputs.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。This obsolete unsigned manuscript's 2/3 conclusion still needs the noncritical-zero block-inertia decomposition and every cited second-moment estimate; no successor proof was audited.。定位。Theorem A and (Z)/(P)/(L), physical pp.1--3.。全卷 17 页。后续条件。Author-signed successor plus finite-compression block decomposition, tail bound, and primary Aryan/BGSTB inputs.。
- 复核记录。2026-11-26T19:33:26+08:00。adjacent。context。
- 本次依据。This unsigned original manuscript is superseded by the author-signed AI03b v2 in the same input batch. Its rank--trace narrative should not create a parallel adopted component。定位。Physical pp. 1--3 contain Theorem A and the (Z)/(P)/(L) proof outline。全卷 17 页。后续条件。Use the successor only after auditing its finite-compression block inertia, normalization, tail estimate, and primary second-moment inputs。

## AI03b · More than two thirds of the zeta zeros are simple and on the critical line

- 原件。arXiv:2608.13637v2（2026-08-19；文稿日期 2026-08-21），预印本。PDF 物理页 1, 2, 3。SHA-256 6de3b156342e7b4a802c34f8ef40432567e9dabe006938da04233f19fc4ef444。
- ζ 零点临界线比例的秩—迹方法。Theorems A–B；§1.2，Lemma 3.2 所述秩—迹接口。对 ζ 及固定本原 Dirichlet L 函数，论文声称把有限压缩 Weil 形式的惯性控制与带宽一窗口的 Hilbert–Schmidt 二阶矩结合，推出简单临界线零点至少 (2/3-o(1))N，并给出窗口优化常数。
- 构件候选。需完整验证有限压缩的零点块分解、尾项、素数侧二阶矩以及 Lemma 3.2 的适用归一化；这些是结论而非单独从摘要可移植的事实。 已核对 v2 身份、主定理和依赖链，未审计 §§2–6 或附带 Lean 工件；只可作为待独立复核的 ζ-零点方法候选。
- 第五批定向筛选。duplicate_candidate。SHA and physical pp. 1--3 match collection-04 and supplemental-batch-001 review 04-01. The local file is arXiv:2608.13637v2 (2026-08-19); Theorems A--B and Lemma 3.2 were already indexed only as a candidate, not a reusable proof component. 定位。physical pp. 1--3; Theorems A--B; §1.2; Lemma 3.2 后续条件。No new adoption. A preprint adoption requires proof-level review of §§2--6: finite Weil-form block inertia, normalization, tail control, and prime-side Hilbert--Schmidt second moment.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。Verified arXiv:2608.13637v2 preprint. The finite-compression rank/trace criterion is stated, but no safe standalone transfer follows without its zero-block inertia, tail, and prime-side Hilbert--Schmidt arguments.。定位。physical pp. 1--3, Theorems A--B, Section 1.2 and Lemma 3.2。全卷 21 页。后续条件。Audit the actual Sections 2--6 chain: finite Weil-form compression and normalization, zero-block inertia, tail control, and prime-side second moment.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The checked arXiv v2 preprint states the finite-compression rank/trace mechanism, but the claimed zeta-zero consequence remains coupled to its zero-block inertia, tail, normalization, and prime-side Hilbert--Schmidt arguments. The listed Lean artefact does not by itself certify those analytic dependencies here。定位。Physical pp. 1--3 state Theorems A--B and Lemma 3.2; pp. 15--16 describe the formalisation status and its declared assumptions。全卷 21 页。后续条件。Check out and replay the exact Lean tag and independently audit the non-kernel numerical enclosure plus Sections 2--6, including finite Weil-form compression and all second-moment inputs。

## AI05 · AI for scientific discovery: How researchers use Claude

- 原件。本地 35 页报告；标题页作者列以 Johannes Hermle 等开头，正式发表状态未核验。PDF 物理页 1。SHA-256 20e3ec3220b0477dbb9ef07b490c013a6eb9a16506989bd5948bcef1afd7383f。
- 科学研究中 AI 使用案例。标题页与作者信息。该文为研究者使用 Claude 的叙述性案例报告，不给出可审计的数学定理、算法假设或证明构件。
- 归档定位。不适用。 仅核对身份与主题；未对报告中的经验性案例作真实性或效果复核。
- 第五批定向筛选。duplicate_irrelevant。SHA and physical p. 1 match collection-04. The local report is now identifiable as Anthropic Institute technical report, published 2026-11-05; it reports research-session usage and contains no mathematical theorem, algorithmic assumption, or proof component to distill. 定位。physical p. 1; title/authors; official technical-report metadata 后续条件。None for mathematical skills.

- 复核记录。2026-12-01T11:03:19+08:00。adjacent。context。
- 复核处置。2026-12-01T11:03:19+08:00。adjacent-reviewed。-。
- 处置依据。This empirical research-usage report supplies no mathematical theorem, proof contract, or deterministic tool component.。版本 Hermle et al., Anthropic Institute technical report, November 2026。页码或卷页 35。 [主来源](https://www.anthropic.com/research/how-researchers-use-claude)

## P13a · Generalized Lambert series and arithmetic nature of odd zeta values

- 原件。arXiv:1709.00022v3（2018-02-14），预印本版本。PDF 物理页 1, 8, 17, 18。SHA-256 99e327301e5904574166d52d38367395b445c877e1d4488589e34631b7086f71。
- 广义 Lambert 级数与 γ 的条件性判据。Theorem 1.3；Corollaries 5.3–5.4。对奇 N 的广义 Lambert 级数变换产生含 γ 与若干级数的恒等式；推论仅称这些量中至少一个超越，及在额外集合条件下得到 γ 的超越判据，并未隔离 γ。
- 版本与引用。依赖 Mellin 反演、留数计算和变换恒等式；把它用于 γ 还需独立证明条件性集合命题或消去其余级数。 未逐项复核 §§2–5 的轮廓移动与收敛；没有整数线性形式、分母界和趋零矛盾可直接输入无理性流程。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。duplicate_citation。SHA and physical pp. 1, 8, 17--18 match collection-04. The local arXiv:1709.00022v3 is superseded by the published Proceedings of the Royal Society of Edinburgh A article (online 2019; 150(2), 2020, 741--769, DOI 10.1017/prm.2018.146). Theorem 1.3 and Corollaries 5.3--5.4 give a conditional/disjunctive gamma route, not an isolated gamma result. 定位。physical pp. 1, 8, 17--18; Theorem 1.3; Corollaries 5.3--5.4 后续条件。No new adoption. Any use must compare the published statement and then prove the extra set condition or eliminate the companion series; it is not an irrationality certificate by itself.
- 复核记录。2026-11-30T23:31:48+08:00。citation。citation。
- 复核处置。2026-11-30T23:31:48+08:00。citation-only。math-euler-constant-irrationality@a15f4fc8d86536b7d1d8daa7a3757984d6ef5630118a5f356eede352ed217f57。
- 处置依据。Route is supplied solely by the supplemental citation index (collection-04.md:34-40). the installed skill does not invoke Theorem 1.3 or Corollaries 5.3-5.4. Archive SHA and 25-page extent were recomputed locally. Published identity/citation rechecked at the primary arXiv record.。版本 arXiv:1709.00022v3 (14 Feb 2018). published as A. Dixit and B. Maji, Proc. R. Soc. Edinb. A 150 (2020), 741-769, DOI 10.1017/prm.2018.146。页码或卷页 25。 [主来源](https://arxiv.org/abs/1709.00022)
- 复核记录。2026-12-01T08:40:21+08:00。citation。citation。
- 复核处置。2026-12-01T08:40:21+08:00。citation-only。math-euler-constant-irrationality@86c96982589493c881eb54f06fb0a6266e46b25431daefe0f6a55331f7496af9。
- 处置依据。Citation-index context only. Re-read local physical pp. 1, 8, 17, and 18: Theorem 1.3 and Corollaries 5.3-5.4 provide a conditional/disjunctive gamma route through generalized Lambert series, not an isolated gamma result. The current Wave31 skill invokes none of these statements and has no proof of the additional set condition or elimination of companion series.。版本 Local PDF rehashed as arXiv:1709.00022v3 (14 Feb 2018), 25 pages. published as Dixit--Maji, Proc. R. Soc. Edinb. A 150 (2020), 741-769, DOI 10.1017/prm.2018.146.。页码或卷页 25。 [主来源](https://arxiv.org/abs/1709.00022)
- 复核记录。2026-12-01T09:17:46+08:00。citation。citation。
- 复核处置。2026-12-01T09:17:46+08:00。citation-only。math-euler-constant-irrationality@74b4525d9f02aa06acabfd3314c9618dc69331f6ce4859ad95e5d4045ffff079。
- 处置依据。Published generalized-Lambert conditional gamma criterion only. no actual Wave33 component relies on its preprint proof chain.。版本 arXiv:1709.00022v3. A. Dixit and B. Maji, Proc. R. Soc. Edinb. A 150 (2020), 741-769, DOI 10.1017/prm.2018.146。页码或卷页 25。 [主来源](https://doi.org/10.1017/prm.2018.146)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The reread preprint treats generalized Lambert series and arithmetic alternatives for odd zeta values. The current gamma route uses no theorem from it and has no verified compatible auxiliary series. it remains a bibliography citation only.。版本 Archived arXiv:1709.00022v3 (2017), 25 pages. No published-version dependency was used.。页码或卷页 25。 [主来源](https://arxiv.org/abs/1709.00022)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The reread preprint treats generalized Lambert series and arithmetic alternatives for odd zeta values. The current gamma route uses no theorem from it and has no verified compatible auxiliary series. it remains a bibliography citation only. Wave 36 SHA-256 recheck matched every archived copy. the standalone Farey least-denominator interval does not supply a new use of this source.。版本 Archived arXiv:1709.00022v3 (2017), 25 pages. No published-version dependency was used.。页码或卷页 25。 [主来源](https://arxiv.org/abs/1709.00022)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Reread the generalized-Lambert-series paper, including its odd-zeta transformations and gamma criterion. No current route constructs its auxiliary series or verifies its hypotheses. the signed-Gregory enclosure does not create that bridge.。版本 Archived arXiv:1709.00022v3 (2018), 25 pages. no published-version dependency used.。页码或卷页 25。 [主来源](https://arxiv.org/abs/1709.00022)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Archive SHA-256 and 25-page extent were recomputed. Theorem 1.3 and Corollaries 5.3–5.4 are a conditional or disjunctive generalized-Lambert-series route. No current tool constructs its required auxiliary series or establishes the extra set condition, including the new finite Gregory tools.。版本 Dixit and Maji, arXiv:1709.00022v3 (14 Feb 2018), published in Proceedings of the Royal Society of Edinburgh A 150 (2020), 741–769, DOI 10.1017/prm.2018.146.。页码或卷页 25。 [主来源](https://doi.org/10.1017/prm.2018.146)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Published generalized-Lambert-series/odd-zeta context only. it supplies no installed Euler-gamma linear-form interface.。版本 Dixit–Maji, arXiv:1709.00022v3 (2018-02-14). published Proceedings of the Royal Society of Edinburgh A 150 (2020), 741–769, DOI 10.1017/prm.2018.146.。页码或卷页 25。 [主来源](https://doi.org/10.1017/prm.2018.146)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Conditional/disjunctive Lambert-series statements do not isolate gamma or certify an irrationality route.。版本 arXiv:1709.00022v3 (2018). published Proc. R. Soc. Edinb. A 150 (2020), 741–769。页码或卷页 25。 [主来源](https://arxiv.org/abs/1709.00022)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P13b · Generalized Lambert series, Raabe's integral and a two-parameter generalization of Ramanujan's formula for $\zeta(2m+1)$

- 原件。arXiv:1801.09181v1（2018-01-28），预印本版本。PDF 物理页 1, 5, 11, 36。SHA-256 72100c825556cf08f1416aa3be5a5fe9dcaa1693d307b185469157b9eb18a357。
- 广义 Lambert 级数、Raabe 积分与 γ 的析取关系。Theorems 1.3、1.10；Corollaries 1.14–1.15 及其证明。由含 digamma 的 Lambert 级数变换得到 γ 与多个快速级数的线性关系；Corollary 1.15 只断言该组数中至少一个无理，未确定 γ。
- 版本与引用。决定步骤是 Mellin/函数方程/留数变换及各无穷级数收敛；任何 γ 结论还取决于不能由恒等式本身给出的其余常数的算术关系。 核对主变换和析取结论的位置，未逐页审查长证明；不能把析取无理性误写为 γ 无理性。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。duplicate_citation。SHA and physical pp. 1, 5, 11, 36 match collection-04. The local source is arXiv:1801.09181v1; indexed statements Theorems 1.3 and 1.10 with Corollaries 1.14--1.15 produce a relation/disjunction involving gamma and other quantities, not gamma irrationality. 定位。physical pp. 1, 5, 11, 36; Theorems 1.3, 1.10; Corollaries 1.14--1.15 后续条件。No new adoption. Before any preprint-based method is adopted, audit the Mellin/function-equation/residue proof and provide an independent arithmetic separation of the remaining constants.
- 复核记录。2026-11-30T23:31:48+08:00。citation。citation。
- 复核处置。2026-11-30T23:31:48+08:00。citation-only。math-euler-constant-irrationality@a15f4fc8d86536b7d1d8daa7a3757984d6ef5630118a5f356eede352ed217f57。
- 处置依据。Route is supplied solely by the supplemental citation index (collection-04.md:42-48). the installed skill does not invoke Theorems 1.3/1.10 or Corollaries 1.14-1.15. Archive SHA and 48-page extent were recomputed locally. version rechecked at the primary arXiv record.。版本 arXiv:1801.09181v1 (28 Jan 2018)。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)
- 复核记录。2026-12-01T08:40:21+08:00。citation。citation。
- 复核处置。2026-12-01T08:40:21+08:00。citation-only。math-euler-constant-irrationality@86c96982589493c881eb54f06fb0a6266e46b25431daefe0f6a55331f7496af9。
- 处置依据。Citation-index context only. Re-read local physical pp. 1, 5, 11, and 36: Theorems 1.3/1.10 and Corollaries 1.14-1.15 yield relations/disjunctions involving gamma and additional quantities, not gamma irrationality. The current Wave31 skill invokes none of those statements, and no arithmetic separation of the companion constants has been supplied.。版本 Local PDF rehashed as arXiv:1801.09181v1 (28 Jan 2018), 48 pages. arXiv currently lists v1 only and no journal reference.。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)
- 复核记录。2026-12-01T09:17:46+08:00。citation。citation。
- 复核处置。2026-12-01T09:17:46+08:00。citation-only。math-euler-constant-irrationality@74b4525d9f02aa06acabfd3314c9618dc69331f6ce4859ad95e5d4045ffff079。
- 处置依据。Generalized-Lambert/disjunctive gamma route only. its preprint derivation is not used by the Wave33 DLMF-based components.。版本 arXiv:1801.09181v1 (A. Dixit, R. Gupta, R. Kumar, B. Maji, 2018-01-28)。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181v1)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The reread preprint derives generalized Lambert-series and Ramanujan-type formulas for odd zeta values. The current gamma route contains no companion-series construction satisfying its parameter conditions. it remains a bibliography citation only.。版本 Archived arXiv:1801.09181v1 (2018), 48 pages. No published-version dependency was used.。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The reread preprint derives generalized Lambert-series and Ramanujan-type formulas for odd zeta values. The current gamma route contains no companion-series construction satisfying its parameter conditions. it remains a bibliography citation only. Wave 36 SHA-256 recheck matched every archived copy. the standalone Farey least-denominator interval does not supply a new use of this source.。版本 Archived arXiv:1801.09181v1 (2018), 48 pages. No published-version dependency was used.。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Reread the archived preprint: it develops generalized Lambert-series transformations, odd-zeta consequences, and a conditional gamma criterion. The current signed-Gregory route is instead a finite Beta-tail enclosure and invokes neither its companion series nor its parameter hypotheses. retain citation only.。版本 Archived arXiv:1801.09181v1 (2018), 48 pages. no published-version dependency used.。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Archive SHA-256 and 48-page extent were recomputed. Theorems 1.3 and 1.10 with Corollaries 1.14–1.15 yield relations or disjunctions involving gamma and companion quantities. The current skill constructs neither its companion series nor an arithmetic separation, and the signed or log-free Gregory routes do not discharge those conditions.。版本 Dixit, Gupta, Kumar and Maji, arXiv:1801.09181v1 (28 Jan 2018).。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 48-page extent recomputed. Theorems 1.3 and 1.10 with Corollaries 1.14-1.15 remain citation-only: the skill constructs neither the companion series nor the arithmetic separation required for a gamma conclusion.。版本 Dixit, Gupta, Kumar and Maji, arXiv:1801.09181v1 (2018-01-28).。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Wave 40 independently rehashed the archive and recomputed 48 pages. The generalized Lambert-series/odd-zeta results remain citation-only. no gamma-specific companion series or arithmetic separation is used.。版本 Dixit, Gupta, Kumar and Maji, arXiv:1801.09181v1 (2018-01-28).。页码或卷页 48。 [主来源](https://arxiv.org/abs/1801.09181)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P24a · The linear independence of 1, ζ(2), and L(2,χ₋₃)

- 原件。arXiv:2408.15403v2（2024-09-16），长篇预印本。PDF 物理页 1, 3, 171, 187。SHA-256 84c672bd39259ab7cf8e004241f0c132e530d66dff1128d1dc1e7eb653aaa771。
- 算术 holonomy 与 period 线性无关。Theorem A；§13；§14.5。论文把假设的 1、ζ(2)、L(2,χ₋₃) 有理线性关系转为具有指定分母型和延拓性质的 G 函数，再用 holonomy 维数上界导出矛盾。
- 版本与引用。依赖构造的 Zagier G 函数、函数线性无关、奇点/映射控制和算术 holonomy 界；这些数据必须与新目标的生成函数、分母型和解析映射逐项重新建立。 仅核对主结论及最终反证接口；不表示 γ 的逼近序列满足该文全部 holonomy 假设。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。duplicate_citation。SHA and physical pp. 1, 3, 171, 187 match collection-04. The local file is arXiv:2408.15403v2; its Theorem A and §§13, 14.5 convert a rational relation among 1, zeta(2), and L(2,chi_-3) through specific Zagier G-functions and arithmetic holonomy. The statement is not portable to gamma without recreating every analytic/arithmetic hypothesis. 定位。physical pp. 1, 3, 171, 187; Theorem A; §§13, 14.5 后续条件。No new adoption. Supply a gamma-specific holonomic family, denominator type, linear independence, singularity control, meromorphic map, and quantitative holonomy inequality before considering transfer.
- 复核记录。2026-11-30T23:31:48+08:00。citation。citation。
- 复核处置。2026-11-30T23:31:48+08:00。citation-only。math-euler-constant-irrationality@a15f4fc8d86536b7d1d8daa7a3757984d6ef5630118a5f356eede352ed217f57。
- 处置依据。Route is supplied solely by the supplemental citation index (collection-04.md:50-56). the installed skill does not invoke Theorem A or §§13/14.5. Archive SHA and 218-page extent were recomputed locally. version/status rechecked at the primary arXiv record.。版本 arXiv:2408.15403v2 (16 Sep 2024. submitted version, comments welcome)。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)
- 复核记录。2026-12-01T08:40:21+08:00。citation。citation。
- 复核处置。2026-12-01T08:40:21+08:00。citation-only。math-euler-constant-irrationality@86c96982589493c881eb54f06fb0a6266e46b25431daefe0f6a55331f7496af9。
- 处置依据。Citation-index context only. Re-read local physical pp. 1, 3, 171, and 187: Theorem A and sections 13/14.5 use specific Zagier G-functions and arithmetic-holonomy data to establish a relation among 1, zeta(2), and L(2,chi_-3). The current Wave31 gamma skill invokes no such theorem and has no gamma-specific holonomic family, denominator type, singularity control, or holonomy inequality.。版本 Local PDF rehashed as arXiv:2408.15403v2 (16 Sep 2024), 218 pages. arXiv identifies it as the submitted version, comments welcome, with no journal reference.。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)
- 复核记录。2026-12-01T09:17:46+08:00。citation。citation。
- 复核处置。2026-12-01T09:17:46+08:00。citation-only。math-euler-constant-irrationality@74b4525d9f02aa06acabfd3314c9618dc69331f6ce4859ad95e5d4045ffff079。
- 处置依据。Arithmetic-holonomy result for 1, zeta(2), and L(2,chi_-3) only. no required gamma generating-function/denominator data is supplied or invoked in Wave33.。版本 arXiv:2408.15403v2 (F. Calegari, V. Dimitrov, Y. Tang, revised 2024-09-16)。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403v2)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The reread preprint proves a specified linear-independence result for 1, zeta(2), and L(2,chi_{-3}). The current gamma route supplies no matched holonomic or arithmetic family to which its machinery is applied. it remains a bibliography citation only.。版本 Archived arXiv:2408.15403v2 (2024), 218 pages. No published-version dependency was used.。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The reread preprint proves a specified linear-independence result for 1, zeta(2), and L(2,chi_{-3}). The current gamma route supplies no matched holonomic or arithmetic family to which its machinery is applied. it remains a bibliography citation only. Wave 36 SHA-256 recheck matched every archived copy. the standalone Farey least-denominator interval does not supply a new use of this source.。版本 Archived arXiv:2408.15403v2 (2024), 218 pages. No published-version dependency was used.。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Reread the arithmetic-holonomy preprint proving linear independence for 1, zeta(2), and L(2,chi_-3). The current gamma tool supplies none of its holonomic family, analytic map, denominator, or independence inputs, so no theorem is adopted.。版本 Archived arXiv:2408.15403v2 (2024), 218 pages. no published-version dependency used.。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Reread Theorem A and Sections 13 and 14.5. Their arithmetic-holonomy argument concerns a specified Zagier G-function construction for 1, zeta(2), and L(2,chi_-3). No gamma-specific holonomic family or required data are supplied by the current skill.。版本 Calegari–Dimitrov–Tang, arXiv:2408.15403v2 (2024).。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 218-page extent recomputed. Theorem A and the later arithmetic-holonomy sections remain citation-only: they concern the specified Zagier G-function construction for 1, zeta(2) and L(2,chi_-3), not a gamma-specific holonomic family.。版本 Calegari, Dimitrov and Tang, arXiv:2408.15403v2 (2024).。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Wave 40 independently rehashed the archive and recomputed 218 pages. Its Zagier G-function construction for 1, zeta(2), and L(2,chi_-3) remains citation-only, not a gamma-specific holonomic-family dependency.。版本 Calegari, Dimitrov and Tang, arXiv:2408.15403v2 (2024).。页码或卷页 218。 [主来源](https://arxiv.org/abs/2408.15403)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P24b · Arithmetic holonomy bounds and effective Diophantine approximation

- 原件。arXiv:2510.04156v1（2025-10-05）；本地件标有 SIAM 2026 版权，正式卷期未核验。PDF 物理页 1, 3, 4, 5。SHA-256 5f403f337fed8bfd776348a04aaaec7d57ca6f90c31dd871ed793bf24239c8f1。
- 算术 holonomy 的有效 Diophantine 界。§2.1 Theorem 2.1；Proposition 2.4；Theorem 2.6。在明确的 Apéry 极限、holonomic 函数族、LCM 分母型、解析映射及维数不等式条件下，给出 holonomy 维数上界及有效有理逼近下界接口。
- 既有方法覆盖。应用必须实际给出 A,B、B-ηA 的更大收敛半径、全部函数的 holonomic/线性无关性、分母型、φ 的亚纯延拓和严格数值门槛；这些不能由候选递推或有限项检验替代。 本地技能已把该定理作为准入门槛记录；未接受任何 γ 构造通过这些门槛。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:34:22+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The copy is byte-distinct from the ICM bundle but has the same arithmetic-holonomy context. No current gamma construction supplies the holonomy, arithmetic, or asymptotic certificates required for an application.。版本 Duplicate archived copy of Calegari, Dimitrov and Tang, arXiv:2510.04156, 20 pages.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。context。
- 复核处置。2026-12-01T09:58:09+08:00。scoped-context-reviewed。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。This byte-distinct archived copy has the same arithmetic-holonomy context. No current gamma construction, including the Gregory additions, supplies the required holonomy, arithmetic, or asymptotic certificates.。版本 Duplicate archived copy of Calegari, Dimitrov and Tang, arXiv:2510.04156, 20 pages.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:16:52+08:00。scoped-context-reviewed。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。This byte-distinct archived copy has the same arithmetic-holonomy context. No current gamma construction, including the Gregory additions, supplies the required holonomy, arithmetic, or asymptotic certificates. Wave 36 route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Duplicate archived copy of Calegari, Dimitrov and Tang, arXiv:2510.04156, 20 pages.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。context。
- 复核处置。2026-12-01T10:40:04+08:00。scoped-context-reviewed。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。This byte-distinct archived copy has the same arithmetic-holonomy context. No current gamma construction, including the Gregory additions, supplies the required holonomy, arithmetic, or asymptotic certificates. Wave 37 current-route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Duplicate archived copy of Calegari, Dimitrov and Tang, arXiv:2510.04156, 20 pages.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:03:19+08:00。scoped-context-reviewed。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Reread Theorem 2.1, Proposition 2.4 and Theorem 2.6. Application still needs an explicit Apéry limit, holonomic family, denominator type, meromorphic map, independence and numerical threshold. The signed log-free compiler does not provide these holonomy hypotheses.。版本 Calegari–Dimitrov–Tang, arXiv:2510.04156v1 (2025).。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。context。
- 复核处置。2026-12-01T11:36:25+08:00。scoped-context-reviewed。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 20-page extent were recomputed. The current gamma construction still supplies none of the required explicit Apéry limit, holonomic family, denominator type, meromorphic map, independence certificate, or numerical threshold for this arithmetic-holonomy context.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156v1 (2025), archived 20-page copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。context。
- 复核处置。2026-12-01T12:01:01+08:00。scoped-context-reviewed。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Wave 40 independently rehashed the archive and recomputed 20 pages. The current gamma route still supplies no explicit Apery limit, holonomic family, denominator type, meromorphic map, independence certificate, or numerical threshold. The exact prime-power detector is only a finite arithmetic gate and does not fill any of those interfaces.。版本 Calegari, Dimitrov and Tang, arXiv:2510.04156v1 (2025), archived 20-page copy.。页码或卷页 20。 [主来源](https://arxiv.org/abs/2510.04156)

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

## P25 · On sums involving powers of harmonic numbers

- 原件。arXiv:2507.03058v1（2025-07-03），预印本。PDF 物理页 1, 4, 14。SHA-256 3ede1a29e0576b33c0bc3053c8c041be6e72b01329433b7a020b80db98e5859a。
- 高次调和数 Dirichlet 级数。Theorems 6–8、19；§11 的可能方向。文中给出若干高次调和数 Dirichlet 级数的极点/常数项公式，并仅指出若 γ 有理则某些 Laurent 系数有理，作为“可能工具”。
- 条件或证据待查。多处定理的证明被作者明言省略；从有理性蕴含到 γ 无理性还缺少一个已证的反向算术障碍或非有理 Laurent 系数。 未将未给证明的递推、极点分布或数值观察采纳；不存在整数线性形式趋零或无穷指标分数部分条件。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。duplicate_held。SHA and physical pp. 1, 4, 14 match collection-04. The local source is arXiv:2507.03058v1. Its Theorems 6--8 and 19 give harmonic-number Dirichlet-series pole/constant formulas, while §11 only suggests a possible gamma route; the manuscript itself omits proofs for several asserted results. 定位。physical pp. 1, 4, 14; Theorems 6--8, 19; §11 后续条件。No new adoption. Obtain complete proofs and an actual converse arithmetic obstruction (or integer linear forms) before using any Laurent-coefficient observation for gamma irrationality.
- 复核记录。2026-11-26T18:35:59+08:00。hold。dependency。
- 本次依据。Several harmonic Dirichlet-series assertions are explicitly left without proofs, and Laurent-coefficient rationality supplies no converse obstruction to gamma rationality.。定位。Theorems 6--8,19 and section 11, physical pp.4,14.。全卷 15 页。后续条件。Complete proofs and an integer-linear-form or nonrational Laurent-coefficient obstruction.。
- 复核记录。2026-11-26T19:33:26+08:00。citation。citation。
- 本次依据。The preprint's harmonic-number Dirichlet-series formulas are context only: it explicitly omits proofs for relevant assertions, and the proposed Laurent-coefficient observation supplies no converse arithmetic obstruction to rationality of Euler's constant。定位。Physical pp. 4 and 14 give the stated formulas and the section-11 proposed gamma route。全卷 15 页。后续条件。Supply complete proofs and either a certified integer-linear-form route or a genuine nonrational Laurent-coefficient obstruction before use in an Euler-constant irrationality argument。
- 复核记录。2026-11-30T23:31:48+08:00。citation。citation。
- 复核处置。2026-11-30T23:31:48+08:00。citation-only。math-euler-constant-irrationality@a15f4fc8d86536b7d1d8daa7a3757984d6ef5630118a5f356eede352ed217f57。
- 处置依据。Route is supplied solely by the supplemental citation index (collection-04.md:65-75). the installed skill does not invoke Theorems 6-8/19 or the proposed section-11 route. Archive SHA and 15-page extent were recomputed locally. version rechecked at the primary arXiv record.。版本 arXiv:2507.03058v1 (3 Jul 2025)。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)
- 复核记录。2026-12-01T08:40:21+08:00。citation。citation。
- 复核处置。2026-12-01T08:40:21+08:00。citation-only。math-euler-constant-irrationality@86c96982589493c881eb54f06fb0a6266e46b25431daefe0f6a55331f7496af9。
- 处置依据。Citation-index context only. Re-read local physical pp. 1, 4, and 14: Theorems 6-8 and 19 concern harmonic-number Dirichlet-series poles/constants, while section 11 only suggests a possible gamma route and relevant assertions are not supplied with complete proofs. The current Wave31 skill does not invoke those statements or the Laurent-coefficient suggestion.。版本 Local PDF rehashed as arXiv:2507.03058v1 (3 Jul 2025), 15 pages. arXiv currently lists only v1 and no journal reference.。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)
- 复核记录。2026-12-01T09:17:46+08:00。citation。citation。
- 复核处置。2026-12-01T09:17:46+08:00。citation-only。math-euler-constant-irrationality@74b4525d9f02aa06acabfd3314c9618dc69331f6ce4859ad95e5d4045ffff079。
- 处置依据。Harmonic-power Dirichlet-series context and proposed route only. it supplies no active Wave33 Euler-Maclaurin/Binet dependency.。版本 arXiv:2507.03058v1 (Lo Ho Tin, 2025-07-03)。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058v1)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The reread preprint states harmonic-number sum identities and explicitly omits several proofs. The current routed skill neither uses an asserted identity nor receives a converse irrationality criterion from it. it remains a bibliography citation only.。版本 Archived arXiv:2507.03058v1 (2025), 15 pages. No published-version dependency was used.。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The reread preprint states harmonic-number sum identities and explicitly omits several proofs. The current routed skill neither uses an asserted identity nor receives a converse irrationality criterion from it. it remains a bibliography citation only. Wave 36 route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Archived arXiv:2507.03058v1 (2025), 15 pages. No published-version dependency was used.。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。The reread preprint states harmonic-number sum identities and explicitly omits several proofs. The current routed skill neither uses an asserted identity nor receives a converse irrationality criterion from it. it remains a bibliography citation only. Wave 37 current-route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Archived arXiv:2507.03058v1 (2025), 15 pages. No published-version dependency was used.。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Reread Theorems 6–8, 19 and Section 11. The manuscript gives harmonic-number Dirichlet-series formulas and a prospective gamma connection, while several asserted proofs remain omitted. The current finite compiler invokes none of these claims.。版本 Lo Ho Tin, arXiv:2507.03058v1 (2025).。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Harmonic-power Dirichlet-series context. its prospective Euler-gamma discussion is not invoked by the current finite compiler.。版本 Lo Ho Tin, arXiv:2507.03058v1 (2025-07-03).。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Harmonic-number Dirichlet-series context. several claimed proofs are omitted and no converse arithmetic obstruction or integer linear-form route is supplied.。版本 arXiv:2507.03058v1 (2025 preprint. no published version used)。页码或卷页 15。 [主来源](https://arxiv.org/abs/2507.03058)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## P26 · Three notes on Ser's and Hasse's representations for the zeta-functions

- 原件。arXiv:1606.02044v5（2018-03-20）；首页说明为 Integers 18A #A3（2018）期刊版副本。PDF 物理页 1, 3, 9, 28, 29。SHA-256 1269393e15b5007d215087145dda1929cd091190480b3094b4e132cd321c797b。
- Hasse/Ser 有限差分 ζ 级数。Theorem 1；ζ 的 Laurent 展开与 (93)–(105)。建立 Hasse/Ser 型全局收敛 ζ、Hurwitz ζ 级数，并由 Laurent 展开给出仅含有理项的 γ 级数族；它们是表示和数值计算公式。
- 版本与引用。公式依赖有限差分恒等式、Gregory/Cauchy 系数和级数收敛；收敛的有理部分和本身没有分母增长与非零线性形式控制。 正式版身份和相关公式已核对；未把级数表示升级为无理性判据。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。duplicate_citation。SHA and physical pp. 1, 3, 9, 28--29 match collection-04. The local v5 copy identifies the published version as Blagouchine, Integers 18A (2018), Article A3 (received 2017-05-09, accepted 2018-03-02, published 2018-03-16). Theorem 1 and equations (93)--(105) supply globally convergent Hasse/Ser-type zeta and rational-term gamma series, but only representation/numerical formulas. 定位。physical pp. 1, 3, 9, 28--29; Theorem 1; equations (93)--(105) 后续条件。No new adoption. A gamma irrationality use needs a separate denominator-growth and nonzero linear-form mechanism; convergence of rational-term series alone is insufficient.
- 复核记录。2026-11-30T23:31:48+08:00。citation。citation。
- 复核处置。2026-11-30T23:31:48+08:00。citation-only。math-euler-constant-irrationality@a15f4fc8d86536b7d1d8daa7a3757984d6ef5630118a5f356eede352ed217f57。
- 处置依据。Route is supplied solely by the supplemental citation index (collection-04.md:77-84). the installed SKILL.md and its local reference interfaces do not invoke Theorem 1 or equations (93)-(105). Archive SHA and 45-page extent were recomputed locally. Published identity/citation rechecked at the primary arXiv record.。版本 arXiv:1606.02044v5 (20 Mar 2018). published as I. V. Blagouchine, Integers 18A (2018), Art. A3, pp. 1-45。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)
- 复核记录。2026-12-01T08:40:21+08:00。citation。citation。
- 复核处置。2026-12-01T08:40:21+08:00。citation-only。math-euler-constant-irrationality@86c96982589493c881eb54f06fb0a6266e46b25431daefe0f6a55331f7496af9。
- 处置依据。Citation-index context only. Re-read local physical pp. 1, 3, 9, 28-29: Theorem 1 and (93)-(105) give Hasse/Ser zeta and rational-term gamma series, but no denominator-growth or nonzero integer-linear-form mechanism. The current Wave31 skill and its reference interfaces do not invoke that theorem or those equations. the route remains a citation rather than a dependency.。版本 Local PDF rehashed as arXiv:1606.02044v5 (20 Mar 2018), 45 pages. arXiv identifies the published version as Blagouchine, Integers 18A (2018), Art. A3, 1-45.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)
- 复核记录。2026-12-01T09:17:46+08:00。citation。citation。
- 复核处置。2026-12-01T09:17:46+08:00。citation-only。math-euler-constant-irrationality@74b4525d9f02aa06acabfd3314c9618dc69331f6ce4859ad95e5d4045ffff079。
- 处置依据。Hasse/Ser zeta-series context only. Wave33 DLMF-based Euler-Maclaurin/Binet tools do not use its gamma series.。版本 arXiv:1606.02044v5. journal-copy: I. V. Blagouchine, Integers 18A (2018), Paper A3, pp. 1-45。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044v5)

- 复核记录。2026-12-01T09:58:09+08:00。citation。citation。
- 复核处置。2026-12-01T09:58:09+08:00。citation-only。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。The reread preprint develops Ser and Hasse zeta-function representations. The current routed skill uses no stated theorem, identity, or bound from it. it remains a bibliography citation only.。版本 Archived arXiv:1606.02044v5 (2018), 45 pages. No published-version dependency was used.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)

- 复核记录。2026-12-01T10:16:52+08:00。citation。citation。
- 复核处置。2026-12-01T10:16:52+08:00。citation-only。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。The reread preprint develops Ser and Hasse zeta-function representations. The current routed skill uses no stated theorem, identity, or bound from it. it remains a bibliography citation only. Wave 36 route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Archived arXiv:1606.02044v5 (2018), 45 pages. No published-version dependency was used.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。The reread preprint develops Ser and Hasse zeta-function representations. The current routed skill uses no stated theorem, identity, or bound from it. it remains a bibliography citation only. Wave 37 current-route check: the generic Farey minimum-denominator certificate adds no use of this source. disposition unchanged.。版本 Archived arXiv:1606.02044v5 (2018), 45 pages. No published-version dependency was used.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)

- 复核记录。2026-12-01T11:03:19+08:00。citation。citation。
- 复核处置。2026-12-01T11:03:19+08:00。citation-only。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Archive SHA-256 and 45-page extent were recomputed. Theorem 1 and equations (93)–(105) give Hasse/Ser zeta and rational-term gamma series. The current skill invokes neither statement, and the signed or log-free Gregory finite certificates provide neither a source-based denominator-growth theorem nor a nonzero infinite linear-form mechanism.。版本 Blagouchine, arXiv:1606.02044v5 (20 Mar 2018), published in Integers 18A (2018), Article A3, 1–45.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)

- 复核记录。2026-12-01T11:36:25+08:00。citation。citation。
- 复核处置。2026-12-01T11:36:25+08:00。citation-only。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Archive SHA-256 and 45-page extent were recomputed. Theorem 1 and equations (93)–(105) give Hasse/Ser zeta and rational-term gamma series. The current skill invokes neither statement, and the signed or log-free Gregory finite certificates provide neither a source-based denominator-growth theorem nor a nonzero infinite linear-form mechanism. Wave 39 refresh independently rehashed the archive file and checked the current exact skill scope: Current gamma SKILL has only finite Gregory, log-cancelled Euler–Maclaurin, and admission interfaces. it invokes no Hasse/Ser theorem or formula from this source.。版本 Blagouchine, arXiv:1606.02044v5 (20 Mar 2018), published in Integers 18A (2018), Article A3, 1–45.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)

- 复核记录。2026-12-01T12:01:01+08:00。citation。citation。
- 复核处置。2026-12-01T12:01:01+08:00。citation-only。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Rehashed the archived 45-page file and reread Theorem 1 and (93)–(105). They give Hasse/Ser zeta and rational-term gamma series, but no denominator-growth or nonzero integer-linear-form mechanism. The current gamma route invokes neither statement. the new prime-power detector is an exact finite arithmetic check only and does not enlarge this citation.。版本 Blagouchine, arXiv:1606.02044v5 (20 Mar 2018), published in Integers 18A (2018), Article A3, 1–45.。页码或卷页 45。 [主来源](https://arxiv.org/abs/1606.02044)

- 复核记录。2026-12-01T12:19:17+08:00。citation。citation。
- 复核处置。2026-12-01T12:19:17+08:00。citation-only。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。citation。citation。
- 复核处置。2026-12-01T13:12:53+08:00。citation-only。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。citation。citation。
- 复核处置。2026-12-01T13:28:51+08:00。citation-only。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。citation。citation。
- 复核处置。2026-12-01T13:49:26+08:00。citation-only。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。citation。citation。
- 复核处置。2026-12-01T14:09:15+08:00。citation-only。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。citation。citation。
- 复核处置。2026-12-01T14:23:47+08:00。citation-only。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:55:42+08:00。citation。citation。
- 复核处置。2026-12-01T14:55:42+08:00。citation-only。math-euler-constant-irrationality@f8577680c860ff648146e937836917cbc75d473676272c869bea2203cf9da3af。
- 处置依据。保留既有 Hasse、Farey 及调和输出工具，新增远端支撑、逆矩修正和奇数乘数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T15:28:53+08:00。citation。citation。
- 复核处置。2026-12-01T15:28:53+08:00。citation-only。math-euler-constant-irrationality@884608358c188f4c469c1fbbe2563da1088a8d6a3b0fe2d66f16a97027837d05。
- 处置依据。保留既有显式方法，新增标准几何滤子、既约分母障碍和逆矩修正阈值。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:05:31+08:00。citation。citation。
- 复核处置。2026-12-01T16:05:31+08:00。citation-only。math-euler-constant-irrationality@fda80c51a3d6d133b7a20b43fcbaf104466120d3983aff640c7845cb9cf7c6af。
- 处置依据。新增平方核、带符号单元和单侧误差优化，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:29:23+08:00。citation。citation。
- 复核处置。2026-12-01T16:29:23+08:00。citation-only。math-euler-constant-irrationality@1ba84632981faf6c8c91f532382fe67cf603c2a52858ad3c78629e26a0331ed7。
- 处置依据。拆分系数输入分流并加入中点望远镜，既有代数及区间接口照常。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T16:47:48+08:00。citation。citation。
- 复核处置。2026-12-01T16:47:48+08:00。citation-only。math-euler-constant-irrationality@f16aded472c097ef85052b26e51f60c8c89f1c5a8773586fa8074685abb87e35。
- 处置依据。补入 Gregory 公分母的区间判据，保留平移插值和既有指数判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:09:43+08:00。citation。citation。
- 复核处置。2026-12-01T17:09:43+08:00。citation-only。math-euler-constant-irrationality@dd2a6a72bc1a8a389cb8a3a1c1060995953db5f77ab74d6be7fdf4180a8a5264。
- 处置依据。补入最小正质量积分和变位数二进判据，保留平移插值和既有判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:34:30+08:00。citation。citation。
- 复核处置。2026-12-01T17:34:30+08:00。citation-only。math-euler-constant-irrationality@ee829708f675df13f931669ef2e27f8cdafd613c67e091a520058068dc7d7654。
- 处置依据。补入相邻短移位及局部分母清除工具，保留既有无穷判据的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T17:55:33+08:00。citation。citation。
- 复核处置。2026-12-01T17:55:33+08:00。citation-only。math-euler-constant-irrationality@0a3fb9c78793284e3f29a69f1198e474d71c2bc888a3ff440127925bdf127c99。
- 处置依据。补入跨尺度调和分母轮廓及已知零区间，保留既有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:29:48+08:00。citation。citation。
- 复核处置。2026-12-01T18:29:48+08:00。citation-only。math-euler-constant-irrationality@f368b543adefbc8217cbe72bd1565cbe2f89a08b27339e96c6ff1ca036daf886。
- 处置依据。补入任选素数清除和 Bessel 截断尾段，保留已有整数形式的命题范围。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T18:53:03+08:00。citation。citation。
- 复核处置。2026-12-01T18:53:03+08:00。citation-only。math-euler-constant-irrationality@731e8d863f3ea739b49a59537bd80fdec0d70dcea7b2109cc4e6d63614634d52。
- 处置依据。加入双侧 Bessel 区间与固定中心的分离，保留已有整数形式适用的量词。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:25:04+08:00。citation。citation。
- 复核处置。2026-12-01T19:25:04+08:00。citation-only。math-euler-constant-irrationality@ec4b1a6c39d6c4b45c6adc44c955d6852791a19ac744fb092fe0c934d301e64c。
- 处置依据。加入逐整数中心 Bessel 有理区间与分母谱转移，原有正性、尾段和最小分母门槛保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T19:45:39+08:00。citation。citation。
- 复核处置。2026-12-01T19:45:39+08:00。citation-only。math-euler-constant-irrationality@0c8ca74287b4f41cce57b77c6e247ad82bbf3bfa5251004dc79f34348efd2dc1。
- 处置依据。共享精确 Euler–Maclaurin 包围并保持 Bessel 已认证端点、严格性及原算法条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T20:02:50+08:00。citation。citation。
- 复核处置。2026-12-01T20:02:50+08:00。citation-only。math-euler-constant-irrationality@feb898b450326cb7666d8ba8d4e25a650f6ec4da424503938ec1fbb4cb51eb0e。
- 处置依据。补入阶乘局部系数和四项有理修正，既有 Bessel 条件及 Laguerre 归一化保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T13:53:41+08:00。citation。citation。
- 复核处置。2026-12-02T13:53:41+08:00。citation-only。math-euler-constant-irrationality@1a755cc88dbcd1285825d29c3ea5be34d2748b0366a4c1b86c768289edd4bc89。
- 处置依据。补入同一指标的多素数模尾和关联适用范围，既有路径保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:07:19+08:00。citation。citation。
- 复核处置。2026-12-02T14:07:19+08:00。citation-only。math-euler-constant-irrationality@f5c8f454532284dc7a133a8391218c4931a8a1595f49ebcea99b2edc0a5d9a50。
- 处置依据。补入稀疏幂次的实余项相位选择和既约行列式门槛，沿用早先余项和分母条件。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T14:25:20+08:00。citation。citation。
- 复核处置。2026-12-02T14:25:20+08:00。citation-only。math-euler-constant-irrationality@1b79f79b4b93568325e8b24d25ac7c8371b18aa63d89c73a92a55951599ccce1。
- 处置依据。将 Laguerre 细分路线集中在工作台，同时保留 Gamma 的其他推导和非零性门槛。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T15:30:32+08:00。citation。citation。
- 复核处置。2026-12-02T15:30:32+08:00。citation-only。math-euler-constant-irrationality@3c1672797590d99713401d04542ba3f47848faa6d6e357ea19446a8140b693db。
- 处置依据。登记 Sondow 与 Laguerre 的共同尺度舍入，既有局部整数和实余项条件保留。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:30:27+08:00。citation。citation。
- 复核处置。2026-12-02T16:30:27+08:00。citation-only。math-euler-constant-irrationality@63330b73cd134a142a2e4eab73013ffea58adf769b57d88252d4ba3ef86b814e。
- 处置依据。补充相邻 Laguerre 和格的有限非零性检查入口，核对其与共同舍入的各自尺度。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T16:54:29+08:00。citation。citation。
- 复核处置。2026-12-02T16:54:29+08:00。citation-only。math-euler-constant-irrationality@2bd1d0442390d5a0eb8b082cb0f75ec72a042ab536660f275d3f29902fd35397。
- 处置依据。登记 Sondow 调和系数的共同素数幂极点及其有限验算入口。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T17:21:19+08:00。citation。citation。
- 复核处置。2026-12-02T17:21:19+08:00。citation-only。math-euler-constant-irrationality@565f8a0837a59a9e4cefa6f96acbf727f2e82a71ca3f73a5ddcf1a95d0fe6f49。
- 处置依据。登记 Andersen 半截项的共同调和核交叉核验。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T18:08:08+08:00。citation。citation。
- 复核处置。2026-12-02T18:08:08+08:00。citation-only。math-euler-constant-irrationality@d725e6664fc4fef222b7ab72cafb2e5ca861004f692605bbbb4f56cc087e849b。
- 处置依据。增加完整端点的短截断核验，核对半截与端点公式各自的指标。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-02T19:04:19+08:00。citation。citation。
- 复核处置。2026-12-02T19:04:19+08:00。citation-only。math-euler-constant-irrationality@6b66c8df28bbc5743e93be31bbc512e9f5b6b706c1d309f8ec010a4cdcd845d6。
- 处置依据。接入相邻 Padé 权重的局部像，核对权重分母与近似值分母。此条沿用该来源既有版本、定位及数学用途。

## Q03 · An arithmetic criterion for the values of the exponential function

- 原件。Acta Arithmetica XCVII.2（2001），pp. 183–194。PDF 物理页 1, 2, 3。SHA-256 96834652a87411ab92f1499a6a186e2ff78d6d75780e8eaaf4d71a98d2c39d7d。
- 指数函数值的辅助多项式判据。Conjectures 1–2；Theorems 1–2。给出在指定次数、高度、导数方向和格点小值条件下，α 与 exp(y) 的乘法关系的判据，并以插值引理支撑其逆向结论。
- 版本与引用。使用时必须构造满足所有量化参数和小值界的整系数多项式，并验证格点分离条件；它不是对任意特殊常数自动适用的超越性定理。 仅核对已发表版本的首部主定理；没有将其假设转移到 γ 或现有 γ 逼近。
- 第五批定向筛选。no_new_component。Published identity is verified (Roy, Acta Arith. 97(2) (2001), 183–194, DOI 10.4064/aa97-2-6), but Theorem 1 is conditional on an all-large-N auxiliary-polynomial construction and lattice-derivative small values absent from the target work. 后续条件。Provide nonzero integral Q_N with every stated degree, height, derivative, grid and parameter inequality, then apply Theorem 1.

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。-。
- 处置依据。Historical citation for an arithmetic criterion concerning exponential values. no installed skill depends on this PDF.。版本 Published Acta Arithmetica 97(2) (2001), local 12-page article PDF. author Damien Roy.。页码或卷页 12。 [主来源](https://geodesic.mathdoc.fr/articles/10.4064/aa97-2-6/)

## Q05 · Critères pour l'indépendance algébrique

- 原件。Publications Mathématiques de l'IHÉS 64（1986），pp. 5–52。PDF 物理页 1, 2, 3。SHA-256 00ed33222d6183aba775f953ec068b5cb6e85a7556599d78e2c8159f31311861。
- 代数无关性的消去判据。Introduction，Corollaries 0.1–0.4。文章以整数多项式的次数、高度和在给定点的极小值条件建立 Gel'fond、Chudnovsky–Reyssat 型代数无关性判据及相关改进。
- 版本与引用。每种转移都要具体构造全指标辅助多项式并满足严格的度/高度/小值量级；抽象判据不能补足构造、非零性或常数比较。 正式身份和导论判据已核对；未审阅完整消去证明，也未为 γ 给出任何满足假设的辅助多项式。
- 第五批定向筛选。no_new_component。Published identity is verified (Philippon, PMIHÉS 64 (1986), 5–52, DOI 10.1007/BF02699191), but the inspected material only supplies a high-level algebraic-independence criterion; no auxiliary polynomial family satisfying all degree/height/small-value hypotheses is present for the target projects. 后续条件。Construct and certify a full-index integer auxiliary-polynomial family, then check the exact relevant corollary and constants.

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。-。
- 处置依据。Historical citation for algebraic-independence criteria. no installed skill depends on this PDF.。版本 Published in Publications Mathématiques de l'IHÉS 64 (1986), pp. 5–52. local 49-page journal scan. author Patrice Philippon.。页码或卷页 49。 [主来源](https://www.numdam.org/item/PMIHES_1986__64__5_0/)

## Q07 · A refined version of the Siegel–Shidlovskii theorem

- 原件。Annals of Mathematics 163（2006），369–379。PDF 物理页 1, 2, 3。SHA-256 e5c83265d88922078fbe1554d0197b42acd195be1e4d9813881dc1caa2be7815。
- E 函数值的代数关系专门化。Theorems 1.1–1.5，尤其 Theorem 1.3。对满足一阶有理微分系统的 E 函数，非零代数点处的代数关系可由函数层面的关系专门化获得，并处理奇点处的平凡零关系。
- 版本与引用。转移前须证明候选函数确属 E 函数、给出微分系统和分母 T，并核对评价点条件；含对数的 γ 生成函数不能不经扩展 E-框架直接套用。 正式版主定理已核对；没有证明任何 γ 逼近满足普通 E 函数假设。
- 相关入口。[math-euler-constant-irrationality](../../../math-euler-constant-irrationality/SKILL.md)。
- 第五批定向筛选。no_new_component。Published identity is verified (Beukers, Ann. Math. 163(1) (2006), 369–379); its E-function specialization is not currently matched by the gamma-related generating functions or an explicit rational differential system satisfying the theorem's requirements. 后续条件。Establish E-function status, a first-order rational differential system, denominator data, and a permitted nonzero algebraic evaluation point.
- 复核记录。2026-12-01T08:58:10+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T08:58:10+08:00。dependency-rechecked。math-euler-constant-irrationality@acb93ae46ff0c5ca468d7308827383e3d283273d0b1f94cefb39aa1f2e25b75b。
- 处置依据。Actual installed dependency rechecked: e-value-normalization-gate.md invokes the refined Siegel–Shidlovskii specialization only as an E-function admission boundary. Local physical pp. 3–5 provide Corollary 1.4 and Theorem 2.1 used for the non-singular/singularity gate. The skill explicitly stops before applying this to gamma unless gamma is independently proved to be an E-value. no gamma irrationality claim is transferred.。版本 Frits Beukers, Annals of Mathematics 163(1) (2006), 369–379, DOI 10.4007/annals.2006.163.369. published version matches the archived PDF.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T09:34:22+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T09:34:22+08:00。dependency-rechecked。math-euler-constant-irrationality@6b7bbf7febb378391b54684331dc0881a9e726d26c7bf633302062e10c3a6cc7。
- 处置依据。The installed e-value normalization gate uses the refined Siegel–Shidlovskii specialization only after E-function status, a rational differential system, denominator data and a permitted nonzero algebraic point are independently supplied. The archived Theorems 1.3–1.5 and singularity discussion support this boundary. No gamma value is asserted to meet it.。版本 Beukers, Annals of Mathematics 163(1) (2006), 369–379, DOI 10.4007/annals.2006.163.369. The published 11-page PDF matches the archive.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T09:58:09+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T09:58:09+08:00。dependency-rechecked。math-euler-constant-irrationality@6c99b182b14e1895b92cd6a298735831951bdad698e70a85a92e837919d4b5ec。
- 处置依据。Actual dependency reread: the installed e-value-normalization gate invokes this refined Siegel-Shidlovskii source through Fischler-Rivoal Theorem 6. Corollary 1.4 (physical p. 3) and Theorem 2.1 (physical p. 4) support the stated regular-point/singularity boundary. Application remains conditional on a certified E-function, rational differential system and denominator data, an allowed nonzero algebraic point, and proved relation status. No gamma value is asserted to meet these hypotheses. the additive Gregory enclosure does not discharge any of them.。版本 Beukers, Annals of Mathematics 163(1) (2006), 369-379, DOI 10.4007/annals.2006.163.369. The published 11-page PDF matches the archive.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T10:16:52+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T10:16:52+08:00。dependency-rechecked。math-euler-constant-irrationality@afcc8ea7de0127863ee5c2648e1d9da455984efae42fe45831faf0bce1f02e57。
- 处置依据。Actual dependency reread: the installed e-value-normalization gate invokes this refined Siegel-Shidlovskii source through Fischler-Rivoal Theorem 6. Corollary 1.4 (physical p. 3) and Theorem 2.1 (physical p. 4) support the stated regular-point/singularity boundary. Application remains conditional on a certified E-function, rational differential system and denominator data, an allowed nonzero algebraic point, and proved relation status. No gamma value is asserted to meet these hypotheses. the additive Gregory enclosure does not discharge any of them. Wave 36 refresh: the staged E-value-normalization gate still cites only the regular-point/singularity boundary. the new Farey interval helper is explicitly constant-agnostic and does not discharge the E-function prerequisites.。版本 Beukers, Annals of Mathematics 163(1) (2006), 369-379, DOI 10.4007/annals.2006.163.369. The published 11-page PDF matches the archive.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T10:40:04+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T10:40:04+08:00。dependency-rechecked。math-euler-constant-irrationality@25ec6359fb91dd98dbc67043dfcd660fa43de0b37efae9fe412cc000d02a27f7。
- 处置依据。Actual installed dependency reread: e-value-normalization-gate.md invokes its regular-point/singularity boundary via Corollary 1.4 (physical p. 3) and Theorem 2.1 (physical p. 4). Application remains conditional on a certified E-function, rational differential system and denominator data, permitted nonzero algebraic point, and proved relation status. No gamma value is asserted to meet them. signed Gregory intervals do not discharge any prerequisite.。版本 Beukers, Annals of Mathematics 163(1) (2006), 369-379, DOI 10.4007/annals.2006.163.369. published 11-page PDF matches the archive.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T11:03:19+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:03:19+08:00。dependency-rechecked。math-euler-constant-irrationality@ca902c707f052d94cd1eda0124184ff4c279390d502da6843760821364963574。
- 处置依据。Actual dependency reread. The installed E-value normalization gate uses the regular-point and singularity boundary from Corollary 1.4 (physical p. 3) and Theorem 2.1 (physical p. 4). Its application remains conditional on a certified E-function, rational differential system and denominator data, allowed nonzero algebraic point, and proved relation status. No gamma value is asserted to satisfy them, and finite log-free Gregory forms do not discharge a prerequisite.。版本 Frits Beukers, Annals of Mathematics 163(1) (2006), 369–379, DOI 10.4007/annals.2006.163.369.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T11:36:25+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T11:36:25+08:00。dependency-rechecked。math-euler-constant-irrationality@279a494a960bbcd3b1451aae062134932efa89d57d6b7d5e3099ed0c98c712c1。
- 处置依据。Actual E-value-normalization dependency: Corollary 1.4 (archived p. 3) and Theorem 2.1 (p. 4) give the regular-point/singularity boundary, conditional on the installed gate's E-function, rational-system, denominator, point, and relation hypotheses.。版本 Frits Beukers, Annals of Mathematics 163(1) (2006), 369–379, DOI 10.4007/annals.2006.163.369.。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T12:01:01+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T12:01:01+08:00。dependency-rechecked。math-euler-constant-irrationality@43b6744ea72c735135c16703af274091c88150e0344d4991a0e0eda5bf011ba7。
- 处置依据。Actual dependency reread: Corollary 1.4 and Theorem 2.1 support only the E-function nonsingular/singularity admission boundary. gamma must separately be certified as an E-value with the requisite rational system and permitted point.。版本 F. Beukers, Annals of Mathematics 163(1) (2006), 369–379. DOI 10.4007/annals.2006.163.369。页码或卷页 11。 [主来源](https://annals.math.princeton.edu/2006/163-1/p08)

- 复核记录。2026-12-01T12:19:17+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T12:19:17+08:00。dependency-rechecked。math-euler-constant-irrationality@dbcc05bb8e3ca0d8b2ef7dbb52ebfb1527d6d20d39623142f80647b061de5779。
- 处置依据。旧的单层余数输出、数值和引文入口复算保持一致。新增可选多层模数。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:12:53+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T13:12:53+08:00。dependency-rechecked。math-euler-constant-irrationality@7567582d4f58736581716ae089d030768616c4a6336063c877815a113183ab83。
- 处置依据。既有级数区间、谐和分母与逼近接口保留，新增由项目推导的独立短平移鉴别路线。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:28:51+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T13:28:51+08:00。dependency-rechecked。math-euler-constant-irrationality@fe72a4992e79dbec3294ba3a29d5eacf55ed540fffacb110b6a970e0187a7ea4。
- 处置依据。原有区间、分母与逼近接口保留，新增 Laurent 矩区间和有理尾界。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T13:49:26+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T13:49:26+08:00。dependency-rechecked。math-euler-constant-irrationality@c2f499a64d5058a34c4515383ec9c86f87d4eb7b7242d716d3c840c47750475a。
- 处置依据。既有 Hasse 与逼近范围保留，新增有符号余项包围和素数带工具。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:09:15+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T14:09:15+08:00。dependency-rechecked。math-euler-constant-irrationality@7e9c2fe6fea5cd5f2bc00a9525dbfe8508a0e978bba8d7fc6601fe98ae03987a。
- 处置依据。保留既有 Hasse 及逼近判据，新增对有界整系数输入的素数单元验算。此条沿用该来源既有版本、定位及数学用途。

- 复核记录。2026-12-01T14:23:47+08:00。scoped-reference。dependency。
- 复核处置。2026-12-01T14:23:47+08:00。dependency-rechecked。math-euler-constant-irrationality@286caccdbaf2994e96d10e7a848a3ae94939ab28fb57604ef3b6dfa4ffc1a329。
- 处置依据。保留既有 Hasse 及逼近判据，新增 Farey 零输出与普通调和输出格。此条沿用该来源既有版本、定位及数学用途。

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

## Q10 · Periods

- 原件。Kontsevich–Zagier，IHÉS/M/01/22（2001-05）预印本。PDF 物理页 1, 3, 4。SHA-256 d076c376c4d0ce5a4289c0700eef51587da57a0fa268d104a67b2680d9a8d3bf。
- Kontsevich–Zagier periods 的定义与猜想。Chapter 1, §1.1 Definition and first examples。定义 period 为有理系数有理函数在有理多项式不等式给出的域上的绝对收敛积分的实虚部，并作为关于 period 恒等式和算术性质的纲领性来源。
- 版本与引用。该定义和猜想不提供特定常数的有理性、无理性或超越性证明；须先证明目标具有所需 period 表示并另给算术下界。 因原始文字抽取编码失真，已用页面图核对封面、§1.1 定义；未将纲领性问题当作定理。
- 第五批定向筛选。no_new_component。The local IHÉS preprint is identified and its 2001 book-chapter version is verified, but the inspected §1.1 content is a definition/programme for periods, not an irrationality or transcendence criterion for a target constant. 后续条件。First prove a period representation for the target and then supply an independent arithmetic lower-bound method.

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。-。
- 处置依据。Historical citation for the definition and conjectural program of periods. no installed skill depends on this PDF.。版本 IHÉS prepublication M/01/22 (May 2001), local 38-page PDF. authors Maxim Kontsevich and Don Zagier.。页码或卷页 38。 [主来源](https://archives.ihes.fr/document/M_01_22.pdf)

## Q11 · Transcendence of periods: the state of the art

- 原件。Pure and Applied Mathematics Quarterly 2(2)（2006），435–463。PDF 物理页 1, 2, 3。SHA-256 97428d55ee27acc74280f8d766d9bd3778bbf9f0ed2d7f38feda684052ed3bcc。
- period 超越性综述。Abstract；§1；§2.1 Theorem 4。综述 Kontsevich–Zagier periods 的算术状态、开放问题和若干已知工具；其 Baker 定理段落给出代数系数对数线性形式非零即超越的特例。
- 版本与引用。综述中的进一步结论均依赖所引原始文献及各自假设；它不构成 γ 或一般 period 的独立证明来源。 核对正式题录、综述定位和 Baker 特例；未把综述叙述替代为对引用论文的证明核验。
- 第五批定向筛选。no_new_component。Published review identity is verified (Waldschmidt, PAMQ 2(2) (2006), 435–463, DOI 10.4310/pamq.2006.v2.n2.a3); it maps results and conjectures but does not replace the original theorem/proof needed for any particular period claim. 后续条件。Select an original cited theorem and verify its hypotheses for the target constant before reuse.

- 复核记录。2026-12-01T10:40:04+08:00。citation。citation。
- 复核处置。2026-12-01T10:40:04+08:00。citation-only。-。
- 处置依据。Historical survey citation on transcendence of periods. no installed skill depends on this PDF.。版本 Published in Pure and Applied Mathematics Quarterly 2(2) (2006), pp. 435–463. local 29-page article PDF. author Michel Waldschmidt.。页码或卷页 29。 [主来源](https://intlpress.com/JDetail/1806165270953668610)
