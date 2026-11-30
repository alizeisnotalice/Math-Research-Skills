# Lean Beam 交互诊断

需要反复查看目标或试跑 tactic 时，可选择当前 toolchain 自带且能响应的 Lean Beam。先从项目根目录确认版本并运行 `lean-beam doctor --json`，检查报告的 Lean 安装与项目选择器一致。已有匹配的 Beam MCP 时，按当前客户端实际列出的工具获取目标和诊断。不同版本以当前 `lean-beam --help` 为准。 [Lean Beam 官方设置](https://github.com/leanprover/lean-beam/blob/main/docs/SETUP.md)

已验证的 Lean 4.36.0 CLI 流程如下。必要时用项目已安装选择器的 `elan run SELECTOR lean-beam` 调用。启动前用 `status` 查看现有会话，后续命令使用相同项目根目录和会话目录。本次另启会话时，将 `serve` 保持在一个前台进程中，在另一终端查询。

```sh
lean-beam --root "$PWD" serve
```

```sh
lean-beam --root "$PWD" update MyProject/Topic.lean
lean-beam --root "$PWD" sync MyProject/Topic.lean +all-diagnostics
lean-beam --root "$PWD" goals before MyProject/Topic.lean "$version" "$line" "$character"
lean-beam --root "$PWD" run-at MyProject/Topic.lean "$version" "$line" "$character" -- "rfl"
```

其中 `version` 是 `update` 返回的文档版本，`line` 和 `character` 是从零起计的 LSP 坐标，字符位置按 UTF-16 计。文件改动后保存并重新 `update`。`rfl` 是示例候选 tactic，`run-at` 返回试跑结果。将可用 tactic 写入正式源文件，再运行 Lake 构建和声明公理检查。

会话完成后停止本次启动的前台服务并用 `status` 确认退出。复用已有会话时保留其所有者进程。 [Lean Beam 官方工作流](https://github.com/leanprover/lean-beam/blob/main/skills/lean-beam/SKILL.md)
