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
