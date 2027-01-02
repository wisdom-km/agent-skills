# 一次接入，之后只谈项目

[中文导航](../NAVIGATION.md) · [入口原文](../skills/skill-orchestrator/references/start.md) · [对齐示范](../skills/skill-orchestrator/references/alignment.md) · [增量同步](../skills/skill-orchestrator/references/sync.md)

## 从哪里开始

个人使用时，把入口原文追加到受信任的用户级指令中，将 `{ROOT}` 换成本机已审查的发行目录（含 `skills`、`scripts`、`bundle.json`）。保留原有内容，先备份并仔细检查是否已有更高优先级规则。完全不用安装普通 Skill 也可通过这个指针开始。不要把本机绝对路径提交到项目。

团队或云环境用同一份协议。将审查过的库固定在客户端允许读取的工作区位置，用相对路径指向它。已有受管项目的入口使用 `.agents`，只携带项目选中的能力，优先读锁内副本。云端没有受信任的完整库时，能继续使用已随仓库提交的能力，不能自行从网络补装。未配置任何启动指令的空工作区无法自行发现这套流程。

| 宿主 | 一次性接入 | 验证 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | 用户目录 `~/.codex/AGENTS.md` 或实际 CODEX_HOME，项目根 AGENTS.md | 注意 override 文件。全新会话查入口是否可见及读取命令结果 |
| [Cursor](https://cursor.com/docs/context/rules) | 个性化 User Rules 中放入口，或根 AGENTS.md。使用专有规则时核对客户端支持的规则类型 | 新项目、新聊天实测，不靠安装目录存在判断 |
| [Claude Code](https://code.claude.com/docs/en/memory) | 用户 `~/.claude/CLAUDE.md` 放入口。受管项目另有 CLAUDE.md 指向 AGENTS.md | 核对实际加载的项目指令与文件读取 |
| Grok Build | 按 1.0.122 随附 README 的 AGENTS.md 章节，支持 `~/.grok/AGENTS.md` 与项目根 AGENTS.md | 先用 `grok inspect` 检查发现结果，再在隔离空间验证表述变化 |
| 其他或云端 Agent | 工作区指令或任务启动模板带上同一入口，预置可信快照 | 只支持聊天、无文件权限时仍可分轮对齐，不能宣称自动安装 |

对用户保持简洁。第一轮可只问“这件事现在谁最费时间？做完后怎样判断有效？”根据回答继续。用户已经完整委托的低风险工作不反复请示。只讨论时不开工，确认方向不等于允许外部写入。用户不用学习目录或编号。

## 判断与执行分开

由宿主模型结合完整上下文判断最后意图，目录由导航中的职责表生成。系统没有自然语言分类脚本。`evals/routing.json` 只用于维护者的静态碰撞检查。不得把它的锚点、用户原话或行业词送入同步工具。不要扫描其他会话、个人目录、外部知识库或无关项目。只读已授权的当前工作区和可信能力库。

已部署的库在 `scripts/portable.py` 提供可选的受管同步。标准库 Python 3.10+，只处理结构化编号和已有的风险判断。用户授权开工后，Agent 可按 [同步协议](../skills/skill-orchestrator/references/sync.md) 自行完成预览、核对和落盘。不要从业务仓库执行来历不明的脚本。已有用户规则先合并，遇到来源不明的内容或覆盖规则先停。项目根的两张表只显示当前阶段，选择文件保留历史。项目规则、锁、去敏后的选择、两份地图与精选副本应一起交接。规则文件与地图有人工修改时禁止覆盖。

整个发行目录由维护者从受信任的提交生成，清单摘要用于发现差异，不能证明作者身份。不要把含敏感信息的计划或恢复副本提交到仓库。初装和换版前先保证项目已备份。现有锁对应旧发行时可继续用旧版，勿自动覆盖。工作区只有只读权限时先口头澄清，说明尚未同步。没有 Python 时仍能按文本执行流程，不能声称锁定或恢复已通过。

## 维护与验证

[真实 Agent 试验与适用边界](portable-evaluation.md)

1. 维护职责表和技能正文。用 `python scripts/catalog.py --write` 生成精简目录。核对 Git 暂存范围，加入已审查的新文件，再用 `python scripts/bundle.py --write` 生成文件摘要。预览新清单，确认没有密钥、原始会话和未批准的技能。脚本不增加 Git 暂存项。
2. 在库根运行 `python scripts/catalog.py`、`python scripts/bundle.py`、`pwsh scripts/check-routing.ps1`、`python -B -m unittest discover -s evals -p "test_*.py"`。包含拒绝冲突、写入故障和跨阶段复测。
3. 真实验收用空工作区和新会话。不要在任务里点名技能，留出未公开样本，测试含糊到明确、撤回、改域、只读和普通聊天。分开统计宿主是否加载、专业能力是否读到、实际业务行为是否正确。检查文件与权限差异。真实用户信息不得作为测试材料。
4. 保留宿主、版本、参数、失败和未测范围。一次通过不等于所有客户端均支持。过程以项目最小需要为限。更新自动入口不改变业务门禁。

## English quick start

Append the [entry](../skills/skill-orchestrator/references/start.md) once in the host's user instructions. Replace `{ROOT}` with a trusted, pinned library path readable from that host. For shared workspaces use project-relative paths. Ask about the product in your own language. Resolve consequential unknowns across turns and confirm the current scope before writing. Prior decisions still apply within their original scope. A host without file access can clarify requirements but cannot install skills. The optional Python tool consumes explicit identifiers, checks the declared risks and previews a versioned change. Keep the full toolkit outside untrusted repositories. Test discovery and execution separately in each host.
