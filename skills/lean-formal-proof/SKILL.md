---
name: lean-formal-proof
description: 使用 Lean 4、Lake 和项目已有的 Mathlib 形式化数学定理、补写或修复证明。适用于定理形式化、tactic 错误、模块构建和内核重放。
---

# Lean 4 形式化证明

## 确定陈述与工作区

- 对已有声明先保留类型、定义、假设、量词和命名空间。论文转写先固定版本和定理编号，再把原文里的对象、定义域、严格不等式及结论方向逐项对应到 Lean 类型。发现待修订的数学陈述时说明差异，再决定是否改声明。
- 在含 Lake 配置的项目根目录读取 `lean-toolchain`、Lake 配置及 `lake-manifest.json` 中的依赖提交。比较固定版本与实际 `lake env lean --version`。版本或导入不匹配时先解决环境问题，保留复现所需的依赖版本。独立、无项目依赖的文件可直接用匹配版本的 `lean`。
- 复用项目中的定义与引理。先查本地同类证明，再用 `#check`、`#check @lemmaName` 或 `#print` 核对类型、隐式参数与实例。使用项目已导入的 `exact?`、`apply?` 或 `rw?` 搜索当前目标的候选，实际编译选中的证明。

## 编写与诊断

先处理语法、类型、导入和实例错误。目标复杂时逐步运行 tactic，读取真实的局部假设和剩余目标，在命令行可临时用 `done` 暴露尚未关闭的目标。遇到依赖类型的改写错误时先查看改写项所在的类型，必要时用类型正确的中间等式或 `calc`。已有 Lean MCP 或编辑器能提供当前文件的目标和诊断时可使用它们，Lean Beam 可用时，按[交互诊断](references/interactive.md)读取目标并试跑候选。最终用 Lake 在匹配项目中核验。

```sh
lake env lean MyProject/Topic.lean
lake build +MyProject.Topic:olean
```

第一条适用于所需导入已经建好的逐文件诊断。第二条构建指定模块及其所需依赖。再按修改的覆盖范围运行项目相关目标。模块路径受 Lake 配置、库根和 `srcDir` 约束。遇到依赖缓存和编译问题，按 [构建与重放](references/replay.md) 定位。

## 验收证明

需要将一组已构建的定理与独立转写的陈述核对，或以允许的公理集合验收时，使用 [Lean 定理审计](../lean-theorem-audit/SKILL.md)。

- 对交付的每个主声明运行 `#print axioms Namespace.theoremName`，记录实际输出。`sorryAx` 表明存在直接或传递的证明缺口。自定义公理和原生求值产生的证明假设都须明确列出，判断是否满足任务的可信范围。
- 核对编译通过的声明与原数学目标是否一致。需要额外的内核重放时，在匹配工具链下对已经构建的模块运行实际可用的检查器。分别报告构建、传递公理、重放与论文对应的结果。正式附件的执行和报告细节见 [构建与重放](references/replay.md)。
- 保存版本、模块、声明、关键命令、退出状态与输出。用 [Lean 样例](examples/LeanProofSmoke.lean) 测试本机 toolchain 和公理输出。样例证明一个任意自然数列表的恒等式和一个具体有限比较。

## 固定上游 Comparator 工件

对外部项目宣称以 Comparator 把 challenge 与 solution 对照时，先把它当作独立的验收层，而不是 Lean 的构建同义词。先固定仓库提交、`lean-toolchain`、Lake manifest 和 challenge 的 JSON 配置；再分别报告：源码锁定、模块构建、声明配对、Comparator、公理清单及内核重放。缺少任一层就只报告已完成层，不能由源码文本或本机不同版本的 Lean smoke 推出上游证明已经接受。

OpenAI Math 中 CM Abelian Hodge 工件的已核定位和无下载锁定检查，见 [固定上游重放](references/openai-cm-hodge-upstream.md)。在已有该固定仓库的本地副本时，运行 [锁定检查脚本](scripts/check_pinned_openai_cm.sh)；它不会 clone、更新依赖或安装 Comparator。

逐步诊断参考 [Lean 官方证明技能](https://github.com/leanprover/skills/blob/main/skills/lean-proof/SKILL.md)。
