# Lean 附件的构建与重放

## 固定复现输入

记录论文版本和定理定位、代码提交、`lean-toolchain`、Lake 依赖提交、实际 Lean 与 Lake 版本。已有本地修改时记录与目标提交的差异，复跑历史附件时使用独立工作区。需要项目级复现时先读它的构建说明与命令。Lake 配置和 Lean 文件可以运行代码，第三方附件按来源和任务要求选择隔离环境。

缺少导入的 `.olean` 时先构建所需模块。项目确实使用 Mathlib 且提供匹配的 `cache` 程序时，可在允许联网的任务中使用 `lake exe cache get` 获取相同依赖版本的产物。缓存命中、构建退出和重新从源码编译分别记录。复现固定版本时保留依赖提交和原配置。 [Lean 官方 Mathlib 构建技能](https://github.com/leanprover/skills/blob/main/skills/mathlib-build/SKILL.md)

## 对照声明及公理

先确定对外声明的全名和所在模块。必要时编写检查文件，从项目的 Lake 环境导入已构建的模块：

```lean
import MyProject.Topic

#check @MyProject.Topic.mainTheorem
#print axioms MyProject.Topic.mainTheorem
```

用 `lake env lean /absolute/path/to/Audit.lean` 执行。需要检查可访问性受限的内部声明时，在隔离工作区的原模块中运行对应命令。`#print axioms` 追踪经过其他定理引入的公理。`propext`、`Classical.choice`、`Quot.sound` 属于 Lean 的标准公理。`sorryAx` 记录为未完成，其他自定义公理逐项记录。原生求值的表示随版本而变，包括旧版 `Lean.trustCompiler` 和新版带 `_native` 的公理。对照采用的证明策略和固定版本的文档判断可信范围。 [Lean 官方证明验收说明](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)

逐项检查论文与 Lean 中的量化对象、底层定义、参数范围和结论。在不同维数、不同归一化或有限模型下成立的声明按其实际范围报告。有必要时检查定义展开、隐式实例及关键类型转换。

## 按需重放

Lean 4.28 起附带 `leanchecker`，先根据实际工具链确认支持情况。在同一个 Lake 工作区执行：

```sh
lake build +MyProject.Topic:olean
lake env leanchecker --fresh MyProject.Topic
```

旧项目若已经声明同版本的独立 `lean4checker`，按其文档使用 `lake exe lean4checker --fresh MyProject.Topic`。选择单个真实模块，记录命令、运行范围、退出状态和资源开销。`--fresh` 从新环境重放该模块及导入的声明，仍使用 Lean 自身的内核并依赖编译产物的结构有效性。公理清单仍需单独检查。 [检查器迁移说明](https://github.com/leanprover/lean4checker#readme)

需要针对独立可信陈述验证不可信附件时，使用项目支持且已配置隔离的 `lake comparator` 或适当的外部验证流程。以实际 `lake help comparator` 检查版本和环境要求。记录检查器不可用、超时及已完成的核验范围。 [Lean 官方外部检查说明](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
