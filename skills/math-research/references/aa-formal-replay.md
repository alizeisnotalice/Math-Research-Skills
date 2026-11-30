# Aaronson–Ambainis Lean 主模块回放

## 固定对象

本记录对应 *The Aaronson–Ambainis conjecture on influences* 的本机 PDF，SHA-256 为 `7b411d8daf83c29a4a613e8c19f3d82810deff82f413f25b8cd52285ae9ea87d`。PDF 与公开源码提交 `2a6ceaef872ae993708950f951989134084b851a` 中的论文文件逐字节一致。审计对象是该提交导出的独立工作区，源码审核摘要为 87 个文件的 SHA-256 `593eda9c5d897c139e9b797820498b001a6151d2e1d6e19371f6d2bb5b5261bd`。

工作区的 `lean-toolchain` 固定为 Lean `4.33.0`，其 `lake-manifest.json` 固定 Mathlib `db584cd6d46c92f209a44c0f1c829460d327499d`。在运行前，`make imports audit digest` 报告 84 个库模块、2 个 comparator 模块和零导入错误。静态审核在 86 个文件中没有发现占位符，只有 comparator challenge 中明确记录的 4 个开放证明孔。

## 已完成的主模块验收

以下命令在固定工作区实际完成：

```sh
lake --no-cache build +AaronsonAmbainis.Main:olean
lake env leanchecker --fresh AaronsonAmbainis.Main
```

第一个命令以退出码 0 结束，日志显示 8,779 个构建工作完成，并在 `AaronsonAmbainis.Main` 中输出四个交付声明的公理报告：

- `AaronsonAmbainis.aaronson_ambainis`
- `AaronsonAmbainis.aaronson_ambainis_explicit`
- `AaronsonAmbainis.aaronson_ambainis_pm`
- `AaronsonAmbainis.aaronson_ambainis_of_fbsDegreeBound`

每项报告仅包含 Lean 的标准公理 `propext`、`Classical.choice` 和 `Quot.sound`。项目提供的公理输出检查器解析到 13 项声明、零错误。第二个命令以退出码 0 完成，实际耗时 1075.495 秒。它从新环境重放 `AaronsonAmbainis.Main` 及其导入的声明。

对照论文时，另以精确有理数重算了三变量样例的 Walsh 系数、逐坐标影响力、零一立方体到符号立方体的方差四倍关系，以及显式常数的有理下界。这覆盖 `Conjecture.lean` 的相关归一化和常数转换，不能替代对所有定义、量词及论文文字的人工语义审计。

## 扩展 AxiomReport 的补齐

在相同隔离工作区、固定 Lean `4.33.0` 和同一 Mathlib 锁定版本下，补建了最小目标：

```sh
lake build +AaronsonAmbainis.AxiomReport:olean
```

该命令以退出码 0 完成；此前缺失的 `AaronsonAmbainis.DetBij.Bijection.olean` 与 `AaronsonAmbainis.AxiomReport.olean` 均已实际生成。总墙钟时间为 99.44 秒，工具报告的最大常驻内存为 5,671,206,912 字节。

随后运行供应方的 `scripts/print_axioms.sh`，并以其 `scripts/check_axioms.py` 检查完整输出。输出脚本和检查器都以退出码 0 完成；检查器解析到 119 个声明、报告 0 个错误，且每个被解析的传递公理集合都只含 `propext`、`Classical.choice`、`Quot.sound` 的子集。这是对该扩展报告所列声明的构建/精化与供应方公理白名单检查结果，不是新的数学语义对照，也不是对该扩展模块的 `leanchecker --fresh` 回放。

## 覆盖边界

`--fresh AaronsonAmbainis.Main` 的成功覆盖主模块及其导入声明；本次没有重复该已完成的主模块 fresh replay。扩展 `AxiomReport` 现有独立的成功构建和供应方公理报告检查，但尚未单独运行 `leanchecker --fresh AaronsonAmbainis.AxiomReport`。因此，构建、公理输出和 fresh 内核重放的范围应继续分别理解。

需要复现或扩大此记录时，先复核项目提交、工具链和 manifest，再依照 [Lean 附件的构建与重放](../../lean-formal-proof/references/replay.md) 重新构建目标、收集 `#print axioms` 输出，并对单独的扩展模块运行检查器。该流程核验已形式化声明的构建、公理依赖和内核重放。论文陈述与 Lean 定义的一致性仍须逐项审计。

## Theorem 1.1 / Corollary 1.2 的声明逐项对照（Wave17）

本段只核对固定 PDF 的 TeX 源 `paper/aaronson_ambainis_paper.tex` 第 1 节（Theorem 1.1
在第 232--238 行，Corollary 1.2 在第 255--269 行）和固定提交的
`AaronsonAmbainis/Conjecture.lean`、`Main.lean`；它不把论文中的普通数学等价关系自动算作
已在此处重新形式化。为避免复跑已有的 long fresh replay，实际以保留的 Lean 4.33.0 对四个接口
执行 `#check @`，并分别精化精确目标试项：

```lean
example : PrintedConjecture := aaronson_ambainis
example : ExplicitBound := aaronson_ambainis_explicit
example : ExplicitBoundPM := aaronson_ambainis_pm
example : FbsDegreeBound → ExplicitBoundImproved := aaronson_ambainis_of_fbsDegreeBound
```

`lake env lean` 对该轻量文件以退出码 0 完成；命令、工具链提交和试项已保存于本机该批验收记录。这只验收导出接口和
类型精化，主模块的 fresh replay 仍以本记录前述一次为准。

|论文结果|固定 Lean 导出声明|已逐项相符|不应越过的边界|
|---|---|---|---|
|Theorem 1.1|`aaronson_ambainis_pm : ExplicitBoundPM`|均在均匀符号立方体；范围分别是 `[-1,1]` / `abs(p) ≤ 1`；形式化方差为有限平均 `E[(p-Ep)^2]`；影响力恰为 `E[((p(x)-p(x^i))/2)^2]`；`sqrt(15)/(500*pi^4)`、`5/2` 与 `d^6` 的表达式相同。|论文把对象写成任意 `f : {-1,1}^n → [-1,1]` 的 Walsh/Fourier 次数至多 `d`；接口量化的是 `MvPolynomial (Fin n) ℝ` 的 `totalDegree ≤ d`。二者通常经多线性表示对应，但这一次接口审计没有单独复核该等价的全部形式化链。论文结论直接用 `Var(f)`；接口用任意 `ε > 0` 和 `Var ≥ ε`。取 `ε = Var` 给出论文形式，推广到任意 `ε` 还依赖实幂单调性。论文显式假定 `n,d ≥ 1`，接口没有写出，须由正方差前提排除退化情形；该排除没有在本段另证。|
|Corollary 1.2 的显式常数半句及其 “`Var ≥ ε > 0`” 版本|`aaronson_ambainis_explicit : ExplicitBound`|均是 `{0,1}^N`、`0 ≤ p ≤ 1`、总次数至多 `d`、有限均匀方差与 Aaronson--Ambainis 未除以 2 的影响力；常数精确为 `8*sqrt(15)/(125*pi^4)`，幂为 `ε^(5/2)/d^6`。|论文的先行陈述以 `Var[p] > 0` 写出并同时断言 `n,d ≥ 1`；接口改为带参数的 `ε` 蕴含式且不返回这些附带结论。它覆盖推论的显式下界部分，不是逐字符同一量词次序。|
|Corollary 1.2 的 `Inf_i[p] ≥ (ε/d)^7` 半句|`aaronson_ambainis : PrintedConjecture`|同一 `{0,1}` 取值、`MvPolynomial.totalDegree ≤ d`、正 `ε`、方差下界和未除以 2 的影响力；结论常数/指数正是 `(ε / d)^7`。|该声明对应论文 Corollary 的 “in particular” 后半句（也即原 Aaronson--Ambainis 猜想的显式指数），而不是把 Corollary 的两条不等式打包在一条结论中。论文由显式常数不等式推出此句所用的 `Var[p] ≤ 1/4` 与数值比较，不因两个导出定理同时存在而在本段自动得到复核。|
|不是 Theorem 1.1 或 Corollary 1.2 的无条件重述|`aaronson_ambainis_of_fbsDegreeBound : FbsDegreeBound → ExplicitBoundImproved`|它的结论仍是 `{0,1}` 归一化、同一方差/影响力定义，但常数是四倍的 `32*sqrt(15)/(125*pi^4)`。|它明确额外假设 `FbsDegreeBound`（注释指向另一篇论文的 Theorem 1.7），故不能作为本 PDF 的 Theorem 1.1/Corollary 1.2 的无条件接口匹配或替代。|

因此，符号、方差、影响力、显式常数、次数上界和存在坐标的主量词在相应归一化下已做逐项文本/接口核对；四个顶层名称也已由保留工具链实际加载。Wave17 的普通数学桥接已用 Walsh 字符正交性补齐，包含多线性代表、次数、方差、翻转影响力、仿射归一化、参数单调性和退化情形。它与 Lean 接口试项分别记录。 [多线性桥接与精确试算](../../probability-boolean-fourier-invariance/references/walsh-multilinear-bridge.md)

本轮没有重新运行 `leanchecker --fresh` 或完整构建。随后以独立转写 `ExplicitBoundPM` 的可选定理审计探针尝试定义相等性比较，在五分钟资源界内未结束后停止，因此它没有产生新的 Main-module、内核重放或语义验收结论。
