# 五条借用：使用指南

这五条借自 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 的用法，写进本库自己的九个 Skill。没有把他的 26 个技能抄进来。不是他的官方配套，也不是某家公司的标准。

红线 R-1 到 R-3 的全文仍只在 [`skills/project-essentials/MANDATORY.md`](../skills/project-essentials/MANDATORY.md)。本页和每本 Skill 门口只是把它们贴在手边。M-01 到 M-15 的编号、三档和四个关口都没有改。

## 五条分别在哪

| 条 | 你打开哪里 | 谁来用 |
| --- | --- | --- |
| 借口本 | 每个 `skills/<名字>/SKILL.md` 的「门口」 | agent 一打开这本 Skill 就读 |
| 警报清单 | 同上，紧挨着借口本，固定五行 | 同上 |
| 口袋要轻 | `SKILL.md` 留步骤和交卷证据；长讲解在旁边的文件 | 要解释、要定日志、要维护使用地图时再打开 |
| 抢答小测验 | [`evals/routing.json`](../evals/routing.json)，用 [`scripts/check-routing.ps1`](../scripts/check-routing.ps1) 跑 | 改了 `description` 之后，人来跑 |
| 三个检查员 | [`skills/vibe-coding-loop/SKILL.md`](../skills/vibe-coding-loop/SKILL.md) 第 6 步 | 要合入之前 |

## 1. 借口本

机器人爱说「测试以后再补」「看起来对了」。每本 Skill 开头有一张表：左列是这种话，右列是必须做的事。

按右列做。不要把左列再念一遍就算回答过。没有命令和退出码，不许写「做完了」。门禁表仍然要交；借口本只是在走到表之前先拦住。

## 2. 警报清单

每本 Skill 有五行「看见就停，然后做右边的事」。

前三行在九本里相同，因为它们是红线：

1. 密钥在仓库或日志里：先移出，按泄露处理。R-1。
2. 没有备份，却要对真实用户数据删除、覆盖或改结构：只做可逆的部分。R-2。
3. 没有真实命令输出，却要写 PASS 或「做完了」：没有证据就写 FAIL。R-3。

后两行跟这本 Skill 的工作有关。例如编码循环里，一个对话同时做多个切片就要停。

红线不能写进豁免。用户亲口说的话才能豁免其他 MUST，并记进该项目的 `docs/WAIVERS.md`。

## 3. 口袋要轻

`description` 里的中文触发词留着，agent 靠它们决定要不要打开这本 Skill。教学段落不堆在 `SKILL.md` 开头。

用到才打开：

| 要做什么 | 打开 |
| --- | --- |
| 维护项目的使用地图 | 技能库上一级的 [`NAVIGATION.md`](../NAVIGATION.md)。九本 Skill 不再各抄一遍那段步骤 |
| 向人解释架构词 | [`skills/architecture-from-idea/PRINCIPLES.md`](../skills/architecture-from-idea/PRINCIPLES.md) |
| 定运行日志的字段和级别 | [`skills/architecture-from-idea/LOGGING.md`](../skills/architecture-from-idea/LOGGING.md) |
| 按 12 步查 bug | [`skills/debug-with-logs/WORKFLOW.md`](../skills/debug-with-logs/WORKFLOW.md) |
| 解释常驻 agent 的比方 | [`skills/always-on-agents/PRINCIPLES.md`](../skills/always-on-agents/PRINCIPLES.md) |
| 这五条怎么用 | 本文件 |

步骤和「做完算什么」仍在对应的 `SKILL.md` 里。旁边的文件补不上交卷证据。

## 4. 抢答小测验

九句人会说的话。每句规定谁站起来。两个人同时站起来，或没有人站起来，测验就不通过。

| 人说的话 | 应该站起来的 Skill | 锚点 |
| --- | --- | --- |
| 我还没定架构，不知道怎么分层。 | `architecture-from-idea` | 还没定架构 |
| 架构已经定了，下一步写文档。 | `agent-constraint-docs` | 下一步写文档 |
| 文档已经有了，可以合入了吗？ | `vibe-coding-loop` | 可以合入了吗 |
| 下一步做门禁，把规则变成 CI。 | `architecture-guardrails` | 下一步做门禁 |
| 昨天还好好的，今天白屏了。 | `debug-with-logs` | 昨天还好好的 |
| 这是新项目，上线前检查一下哪些是强制的。 | `project-essentials` | 上线前检查 |
| 请做一个常驻 agent，每天早上发我。 | `always-on-agents` | 每天早上发我 |
| Stitch 导出了 code.html，按它做界面。 | `stitch-ui` | code.html |
| 给这个软件加一个应用内嵌AI助手，回答太慢。 | `llm-chat-harness` | 应用内嵌AI助手 |

锚点必须出现在该 Skill 的 `description` 里，并且不能出现在另外八本里。改触发词之后跑：

```powershell
pwsh scripts/check-routing.ps1
```

在已经装好的技能目录上跑（只看 routing.json 里的文件夹）：

```powershell
pwsh docs/check-routing.ps1 -SkillsRoot skills -CasesPath docs/routing.json
```

上面第二条里的路径，是相对「`skills` 的上一级」来说的。本仓库的脚本在 `scripts/`，题目在 `evals/routing.json`。装到本机时，这两份会放在上一级的 `docs/` 里，文件名相同。

通过只说明：这些锚点没有撞车。它不启动 agent，也不证明真实会话里一定会选对。issue [#8](https://github.com/wisdom-km/agent-skills/issues/8) 仍开着：机器门禁还没有在真实 agent 会话里核实。

这个脚本不读 Addy 的 26 本 Skill。两套说明放在同一个 `skills` 目录时，仍不要让两边同时当总路由。

## 5. 三个检查员

合入之前，在 `vibe-coding-loop` 第 6 步，三个检查员各写一句，并附证据。缺一句就不合入。

| 检查员 | 要回答的事 | 证据长什么样 |
| --- | --- | --- |
| 做对了吗 | 任务单里的 Done when 是否成立 | 命令、退出码、精确提交 |
| 安全吗 | 密钥、真实用户数据、别人能访问时的基础安全 | 对应 M 编号的证据。碰上红线就停 |
| 房子图还在吗 | 沿用旧结构还是新花样；调用方向有没有绕圈；所谓变干净是少了一层，还是把乱搬走了；某一层的规矩有没有漏进公共处 | 对照该项目 ARCH 依赖允许表，写出文件路径 |

这三句不是新的 M 编号。编号仍只在 MANDATORY.md。三句写进 G2 的门禁表或 PR。不另建 `REVIEW.md`，也不另派五个审查文件。

可以直接说：

> 可以合入了吗？请按 vibe-coding-loop：先给三个检查员各一句，并附证据。缺一句就不要说可以合入。任一 MUST 是 FAIL，就说未满足。

## 装到 agent 能读到的地方

第一次安装仍用 README 里的拷贝步骤。那个脚本在目标里已经有同名文件时会停，不会覆盖。

已经装过这些 Skill 时，只替换下面名单里的文件夹，并放上本指南。其他名字的 Skill 不要动。在本仓库根目录执行，把 `PARENT` 改成你的上一级（里面有 `skills` 和 `NAVIGATION.md`）：

```powershell
$PARENT = "$env:USERPROFILE\.agents"
$names = @(
  "architecture-from-idea", "agent-constraint-docs", "vibe-coding-loop",
  "project-essentials", "architecture-guardrails", "debug-with-logs", "always-on-agents",
  "stitch-ui", "llm-chat-harness"
)
foreach ($name in $names) {
  $dest = Join-Path $PARENT "skills\$name"
  if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force }
  Copy-Item -LiteralPath "skills\$name" -Destination $dest -Recurse
}
Copy-Item -LiteralPath "NAVIGATION.md" -Destination (Join-Path $PARENT "NAVIGATION.md") -Force
New-Item -ItemType Directory -Force -Path (Join-Path $PARENT "docs") | Out-Null
Copy-Item -LiteralPath "docs\five-checks.md" -Destination (Join-Path $PARENT "docs\five-checks.md") -Force
Copy-Item -LiteralPath "scripts\check-routing.ps1" -Destination (Join-Path $PARENT "docs\check-routing.ps1") -Force
Copy-Item -LiteralPath "evals\routing.json" -Destination (Join-Path $PARENT "docs\routing.json") -Force
```

不要把本仓库的 `AGENTS.md` 或 `docs/approvals.md` 拷进那个上一级。

Skill 里的 `../../docs/five-checks.md` 要找得到，本指南必须在 `skills` 的上一级的 `docs/` 里，和 `NAVIGATION.md` 那一层相邻。

这次拷贝在 Windows 上会随本库的更新做一次。README 里原来的 bash 安装步骤，仍只在 Linux 上按文件布局核对过，没有在正在运行的 agent 里核对。

## 不要借的

- 不要一次装上 Addy 的 26 个技能来替换这九本。
- 不要改成全英文。触发词保留中文。
- 不要丢掉原型、曳光弹、长期这三档。
- 不要用三个检查员换掉 `architecture-from-idea`。画整栋房子仍是那一本的事。三个检查员只问：房子图还在不在。
- 不要在 issue #8 关掉之前，说 hook、`check.ps1` 或分支保护已经在真实环境里核实过。
