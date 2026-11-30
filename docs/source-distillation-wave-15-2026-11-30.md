# 全库补档与精确构件复核

2026-11-30 按 SHA-256 实算核对共享文献库的 5,415 份 PDF 文件，得到 5,393 份不同字节。其中 5,392 份论文均可在当前索引按原件查到，余下一份为写作规范。共有 5,394 个索引身份，包含在可再生缓存中实测匹配的两份 Google 修订稿。 [逐篇查询](../skills/math-research/references/literature-source-lookup.md) · [Google 版本定位](../skills/math-research/references/google-cogentic-2026-11-25.md)

## 分领域蒸馏

- **数论。** 收录端点费用探测与小素数 Kloosterman Fourier 精确回放。39 元移位例的正裕量为 1，得到有限见证距离 6。p=5 的指定频点分圆域系数与 80 位工作精度直接和之差为约 \(2.43\times10^{-79}\)。素数间隙主定理另依赖 A1–A4 和数值条件。 [素数筛工具](../skills/math-l16-prime-sieve-certified-transfers/SKILL.md)
- **表示论与范畴论。** 登记两篇 Enomoto 原稿及版本。E-finite 条目核对秩至多 2 的适用条件。有限逆系统通过逐级复合和有理消元得到独立证书，三项样例的投影秩为 1、2、3。无限指标系统与外三角嵌入仍需相应证明。 [近期逐篇索引](../skills/math-research/references/recent-non-openai-sources.md) · [有限逆系统](../skills/math-cohomological-transfer/references/enomoto-inverse-system-projection.md)
- **OpenAI 构件。** 五份原稿更新了实际工具，其中四份从限定参考转为已验收构件。向日葵横截化用精确条件期望替代随机选色，2,048 个小集合族均通过独立枚举核对。循环类迹覆盖 C2 和非交换 S3。两个 BSD 算术账本样例的商为 3 和 14。插入 Gram 样例的能量为 \(108/5\)。 [逐篇索引](../skills/math-research/references/openai-sources/README.md)
- **概率与分析。** 固定二叉 Derrida–Retaux 用有理数核验有限步分布和 PGF、\(\Delta\) 递推。Tomar 平面方形的零域检查得到两个正的有理二阶增量。支撑域的结论继续依赖固定版本的两套 Arb 证书。 [有限律](../skills/probability-nonlinear-law-dynamics/references/fixed-binary-derrida-retaux.md) · [零域规约](../skills/math-centered-cube-endpoint-budget/references/tomar-square-zero-set-c4.md)
- **形式化。** Aaronson–Ambainis 固定版本的 Lean 主模块从新环境回放以退出码 0 完成。该记录涵盖主模块及其导入，扩展公理报告缺少独立的编译目标。 [回放记录](../skills/math-research/references/aa-formal-replay.md)

## 技能整合与验收

Gregory 区间算法并入欧拉常数主技能。旧技能名属于兼容入口，旧脚本转发同一实现，正负输入及原有直接导入均已回归。全库 20 项仓库测试与 20 个跨技能安装后数学验收例通过。 [Gregory 规范入口](../skills/math-euler-constant-irrationality/SKILL.md#gregory-系数的严格有理区间)
