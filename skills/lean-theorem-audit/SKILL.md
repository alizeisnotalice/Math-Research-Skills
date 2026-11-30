---
name: lean-theorem-audit
description: 核对 Lean 4 已构建的定理声明与独立转写的目标命题，可用显式等价桥接命题，并按公理名单验收传递依赖。适用于论文 Lean 附件、补证后的交付验收和 CI 回归。
---

# Lean 4 定理审计

先确定正式声明的全名、导入模块、项目提交、Lean 工具链和 Lake 依赖。构建模块后，在独立的检查文件中导入 `LeanTheoremAudit` 和目标模块，并自行写出待核对的命题。论文转写和结果记录见 [论文定理与 Lean 声明对照](references/paper-statement-audit.md)。

```lean
import LeanTheoremAudit
import MyProject.Topic

def expectedMain : Prop := ∀ n : Nat, n + 0 = n

#audit_theorem MyProject.main against expectedMain
```

把例中的命题、名称和模块替换为实际目标。从目标项目的 Lake 根目录执行，临时编译目录遵循 `TMPDIR`。

```sh
sh /path/to/lean-theorem-audit/scripts/run_theorem_audit.sh /path/to/Probe.lean
```

- 在 `against` 后提供类型为 `Prop` 的已命名定义，把前提和参数写在命题内部。工具比较实际声明的完整类型和该定义的值，要求定义相等，逐位置对应刚性 universe 参数。用 `#check @MyProject.main` 另外核对绑定方式、推断及调用接口。
- 量词改写、等价表示或归一化需要证明时，在 `against` 之后加 `via MyProject.statementEquiv`。桥接必须是一个定理，其完整类型为“实际声明类型 ↔ 独立转写的命题”。实际定理和桥接定理分别核验公理。把论文记号、表示对应和桥接方向记入对照表。
- 每条通过的声明会输出传递公理。默认允许 `propext`、`Classical.choice` 和 `Quot.sound`。用 `allowing [propext]` 提供完整替换名单，用 `allowing []` 要求无公理。`sorryAx` 始终拒绝。记录额外公理的名称及采用理由。
- 对可信工具链和已构建模块运行该命令。源码重编译、全新环境重放、外部验证及自然语言陈述对应分别记录。导入不可信附件且需要独立验证时，按 [Lean 官方验证说明](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) 选择隔离与 Comparator。

[通过示例](examples/AuditPass.lean) 包含 universe 多态、无公理和经典公理三个案例。[拒绝示例](examples/AuditReject.lean) 应以非零退出，覆盖错误命题、经其他定理传入的自定义公理、传递 `sorryAx` 和缺失声明。

[桥接正例](examples/AuditBridgePass.lean) 覆盖自然数加法与 universe 多态的等式换向。[桥接拒绝例](examples/AuditBridgeReject.lean) 覆盖缺失桥接、相反方向、额外公理和传递 `sorryAx`。
