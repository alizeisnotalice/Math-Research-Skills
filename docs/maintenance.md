# 维护与安装

规范文件位于 `skills/<name>/`，`catalog/skills.json` 提供分类、名称与兼容目标，`catalog/skill-files.json` 列出公开文件、SHA-256 和大小。源仓库修改后先重建清单并验证，再安装到本机。

## 数学工具技能的登记与发布

适用于为本机数学研究创建计算工具、后端适配器或工具引导技能。先在 Math-Research-Skills 的 skills/<name>/SKILL.md 维护规范入口。已有同类技能能覆盖时优先改进或复用，旧名称需要保留时登记兼容入口。

1. 在 scripts/rebuild_catalog.py 登记工具类别。把新的可选能力接到 math-tool-router 的对应决策分支。只有部分安装实际依赖该能力时才添加 RUNTIME_SKILLS 依赖；兼容别名用 ALIASES。运行 scripts/rebuild_catalog.py，生成 catalog/README.md、catalog/skills.json 和 catalog/skill-files.json。
2. 用 skill-creator 的 quick_validate.py 和仓库 scripts/validate_repo.py 检查技能、索引和公开包。运行代表性计算，保存最小输入、实际版本、输出和核验结果；检查本次启动的进程已退出。工具不可用时据实记录。先预览选定技能的安装，再备份、安装并核验文件哈希和调用入口。
3. 只暂存明确核对的技能、必要脚本、索引和测试文件。原文 PDF、本机证据备份、下载件、凭据和临时日志留在本地。提交后推送到 Math-Research-Skills 的现有 GitHub origin，并核对远端包含本次提交。已提交但未推送成功时保留本地提交和真实状态。对其他仓库、其他类别技能和未授权公开的内容，沿用当前任务约定。

## 来源使用

OpenAI Math 采用现行、未撤回原稿的陈述和显式假设作为默认输入。常规蒸馏直接提取方法、适用条件与构件，验收本地实现和数值或符号证书。只有用户另行要求时安排独立证明复核。史料中的已知反例、修订与撤回记录原样保留。其他来源按具体任务核对正式版本或实际使用的预印本证明。

## 文献复核队列

源索引区分可执行构件、限定参考和引用用途。复核实际调用的前提、版本和来源。引用或背景已有明确处置时，在来源节保留带日期的范围和依据。新的已复核处置用 `复核处置` 绑定当时涉及的技能文件指纹。当前技能或关联路线变动后，由队列重新列出该来源供复核。

对历史标为「已有技能」的文献，先查当前路由、实际调用的结论和适用条件。确认支撑在用方法时登记 `existing-method-rechecked`。只为邻近背景时登记 `existing-context-reviewed`。两者保留历史分类和当前路由指纹。找到题录后仍无法确认实际用途的记录继续留在待办。复核依据写明版本、条件与使用位置。

对已经标为限定参考、逐项核实后只承担题录或背景用途的记录，可登记 `scoped-context-reviewed`。绑定当前技能和复核范围时仍保留限定参考分类。实际调用的定理前提或独立证明未满足时继续保留待办。

在仓库根目录先运行 `python3 scripts/build_literature_archive_inventory.py ARCHIVE INVENTORY` 生成私有 PDF 路径、字节数和 SHA-256 清单。相同字节的多个路径在队列中合并为一个身份。新出现且暂无来源索引的身份进入 `identify-unindexed-source` 待办。

在仓库根目录用 `python3 scripts/build_literature_review_queue.py . OUTPUT --inventory INVENTORY` 生成本机队列。清单和输出留在本机，生成的已复核角色仍保留在来源查找结果中。可执行构件的采用状态独立登记。

需要覆盖多个下载目录或项目目录时，扫描各根分别加 `--namespace`，为相同相对路径保留不同根标识。生成队列时重复传入 `--inventory`。同一身份在多根中合并，完整记录各路径；同一带命名空间路径出现两个不同字节身份时先厘清快照版本再重跑。

私有盘点中经核实为本机生成的研究稿、计划或其他项目附件，可逐条标记 `"kind": "project-artifact"`。只有这些记录出现的未索引身份会登记为项目产物。任一盘点仍把同一身份列作论文输入时，按论文核对来源和适用范围。省略 `kind` 表示默认按论文输入核查。归档的旧快照可以同本轮实扫清单共同入队，各根的实际可读状态需如实记录。

OpenAI 的生成表记录归档分类与版本。[逐篇复核记录](../skills/math-research/references/openai-sources/review-dispositions.md)补充实际用途。来源查找只把与当前表格分类一致的记录作为现行复核。 版本关系已核实的条目保留原有版本分类，并登记版本复核处置。路由哈希覆盖可调用资源。复核记录所在的欧拉常数来源台账和 OpenAI 逐篇台账不进入该哈希，避免登记结果使其自身失效。

已采用构件完成一次可重放复查后，可登记 `adopted-component-rechecked`。保留现有采用分类，写明本次实际核对的命题、构件路径、输入与结果。只给本次运行的技能入口绑定指纹。只有定理论述、版本及适用条件完成复查时，用 `adopted-statement-rechecked` 记录该范围。对已采用来源只核对了正式版本及引文时，登记 `adopted-citation-rechecked`，原采用记录继续提供历史范围。其他入口沿用各自的复核证据。逐份证据报告以原路由仍在且指纹匹配为当前记录。

### 核对每份文献的复核证据

需要检查全库证据时，在仓库根目录运行以下命令。

~~~sh
python3 -B scripts/audit_literature_evidence.py . --inventory INVENTORY
~~~

工具包括已安装、已采用、归档和正常待办状态。按文件身份分别统计源索引、日期、明确处置、采用标记和当前路由绑定。按需给出多个 `--inventory`。追加 `--output PRIVATE_JSON` 可在本机保留逐份证据。盘点报告用于定位现有记录缺口，实际复核仍按来源状态和已用命题进行。现行未撤回的 OpenAI 稿件继续采用原陈述及显式假设，验收实际使用的构件。

### 从本机副本定位实际可读的 PDF

先生成上节的逐份证据 JSON。对已知本机来源目录生成路径及哈希清单，不带 `--namespace`。复核目录与其清单成对传入，可重复使用 `--local-inventory`。

~~~sh
python3 -B scripts/build_local_literature_worklist.py EVIDENCE PRIVATE_OUTPUT \
  --local-inventory LOCAL_ROOT LOCAL_INVENTORY \
  --classification adopted-local --without-current-disposition
~~~

逐项重算候选 PDF 的完整 SHA-256。首选副本失效时尝试其余匹配的记录，结果保留验证通过的路径与失败原因。`--classification` 可重复，省略则覆盖证据中的索引类别。输出含本机路径，留在私有目录。原件的字节验证提供读取入口，发表版本、预印本依赖和工具计算仍在实际复核时登记。

## 安装与恢复

`python3 scripts/install_skills.py` 只预览。加 `--apply` 后更新清单内文件，相同字节不重写；未在清单中的本地全文、证据和其他文件保留。部分安装也包含总入口和工具引导的依赖及兼容入口对应的主技能。根目录中已有的 CODEX_HOME 符号链接按真实位置解析；技能内部被替换路径出现符号链接时拒绝写入，避免误改其他目录。

每次实际替换前创建 `.local/install-backups/<运行号>/`，保存旧字节、模式和 `journal.json`。先核对备份，再逐个原子替换，最后核验全部选定文件。中断时保留 journal，检查实际状态后恢复或重试，不把部分安装称为成功。

恢复先预览，再实际执行：

```sh
python3 scripts/install_skills.py --restore /absolute/path/journal.json
python3 scripts/install_skills.py --restore /absolute/path/journal.json --apply
```

恢复仅处理该次安装的文件；对安装之后又被编辑的文件拒绝覆盖。原来没有的文件只在其字节仍匹配本次安装内容时移除。不会删除其他文件或整个技能目录。

`.local/` 是持久本机材料，属于项目备份范围，禁止提交。安装备份和远端推送均不代表用户“备份”磁盘上的实际备份已完成；本次任务不更改备份配置。

## 计算运行

项目位于 `/Volumes/data/CodexProjects/Math-Research-Skills`。验证和可再生日志位于 `/Volumes/data/CodexTemp/Math-Research-Skills`，遵守 TMPDIR/TMP/TEMP/XDG_CACHE_HOME。data 未挂载时停止依赖磁盘的写入，不回退系统盘。Python 运算的重要脚本与最终输入/结果保留在研究项目，临时日志使用独立运行目录。

MATLAB 正式计算完成、输出保存并核验后及时退出进程。用户原有未保存工作先妥善保留；CLI 使用 `-batch`，超时只清理本次创建的进程组。

## 校验范围

结构校验检查 YAML、命名、兼容路由、校验和、明确的相对链接、脚本语法和公开包边界。 规范入口中以行内代码写出的相对资源路径须能由安装清单提供。若要说明历史材料的证据范围，请指向随技能发布的来源卡。旧来源清单可能列出未公开的 PDF/ZIP，不应用它验证当前公开子集。原作者阅读卡与数学验证记录作为来源保留，工具链演示仅证明对应功能实际执行，不验证技能中的全部数学结论。

新建或实质修改的技能另用当前可用 skill-creator 的 `scripts/quick_validate.py` 检查。安装和执行器的测试覆盖预览、保留旧证据、备份恢复、后续编辑保护、依赖失败与进程超时。
