# 相对主化的整倍数契约

**来源。** OpenAI, *Relative denominators and effective systems for log Calabi--Yau fibrations*, 2026-09-27, SHA-256 `a539053eb28e6c4d8aa1724d461504b215ec29a55ca57dd45f24a4b998dce623`。本构件重读物理页 2--3、6、15--16、21：Theorem 1.1、Proposition 6.1 和 Corollary 7.2。固定版本见 [pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Relative-denominators-and-effective-systems-for-log-Calabi-Yau-fibrations-September-27-2026/paper.pdf)。

调用者已经有实际恒等式 \(L+\operatorname{Div}(\psi)/p_0=f^*D_Z\) 及基底主化 \(\ell D_Z=\operatorname{Div}(v)\) 时，任取同时被 \(p_0\) 与 \(\ell\) 整除的正整数 \(r\)，拉回后有 \(rL=\operatorname{Div}((v\circ f)^{r/\ell}\psi^{-r/p_0})\)。

`scripts/check_relative_principal_multiple.py` 对共同有限素除子支持的四张精确系数表重放相对恒等式、\(\ell\) 倍基底主化和最终主除子。标量只能为整数或有理数字符串，拒绝浮点数。输入必须明示收缩/函数域嵌入、实际拉回恒等式、基底主化和共同支持完整性的 `attestations`；程序并不证明这些几何事实，也不求得统一 \(p_0,\ell,r\)，不构造 \(f,D_Z,\psi,v\) 或 b-Cartier 模型。
