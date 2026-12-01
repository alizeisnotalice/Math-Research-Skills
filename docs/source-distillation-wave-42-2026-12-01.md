# V22 正式发布式、独立 Lean 局部重放与依赖复核

## 147 条残差的精确展开

固定上游提交 eb618fc。用有理数和整数计算分别复核约分分母、曲线点与四次展开。147 条二次残差的平方和逐项匹配正式发布文本，得到 3,196 项和 175 个坐标。计算核对系数本原性和第一个坐标的规范。 [平方和证书](../skills/math-l21-local-to-global-lattice-certificates/references/sparse-quartic-sum-of-squares.md)

## 局部方程与实际依赖

新工具接受给定的两条曲线点，验证其精确方程和平方类，再复算 V22 的三个局部方程。示例取 \(d=112/225\)，得到 \(U=29/15\) 和 \(V=113/580\)，三个残差均为零。另复核了直接平方补数分支、原文中两个 Monsky 输入和四个有限双星法扭曲，后二元核与 genus 奇偶结果以本机计算留档。修复旧证明说明中的 \(e=0\) 分支，并提供无需因子分解的分母平方检查。 [局部换元](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-native-pole-transfer.md) · [有限二下降](../skills/math-l21-local-to-global-lattice-certificates/references/monsky-finite-checker-usage.md)

## Lean 证据

使用隔离的 Lean 4.35.0 构建有限有理平方和零集的等价式，核对了独立陈述，并用 leanchecker --fresh 重放证明和审计模块。上游现有 Lean 合同的范围仍为先前的多项式条件存在命题。175 变量整数刻画的完整全局证明和对应的端到端 Lean 声明保留待核。 [发布及形式化范围](../skills/math-l21-local-to-global-lattice-certificates/references/zq-v22-release-evidence.md)

## 来源覆盖与验收

将实际采用的 Bhargava–Burungale v2 固定原件归入主库。逐路径和旧清单比对，唯一新增为此文件。当前有 5,417 条路径、5,395 个 SHA-256 身份，以及已索引的 63 个早期项目补充身份。主库的 763 个 OpenAI 身份全部有来源记录。所有主库身份都有来源或非论文资产登记，V22 的完整陈述是当前唯一开放项。

通过 10 项命令行验收、3 个独立符号残差等式、两次本机 Lean 内核重放与 34 项仓库测试。
