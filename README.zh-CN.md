# agent-skills

只要讲清你想解决的问题。启用[跨客户端开工流程](docs/portable-start.md)后，助手先分轮澄清目标，确认范围再开工。原有安装仍能手动查阅。

[English](README.md) | **简体中文**

给 AI 编程助手用的一套技能。你有一个想法，它先帮你选档、把架构写下来，再按写好的规则改代码。必做的一项没过，就不能说「做完了」。

每个技能是一个文件夹，里面有一份 [Agent Skills](https://agentskills.io) 格式的 `SKILL.md`。[Cursor](https://cursor.com/docs/skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[Codex](https://learn.chatgpt.com/docs/build-skills)，以及其他会读这个格式的助手都能用。

助手靠每个技能开头的 `description` 决定要不要打开。这段是英文，并带中文触发词。步骤、模板和配套文件是简体中文。

打个比方：飞机还是助手在开。这套技能是副驾驶手里的检查单，到固定时刻逐项打勾。

## 目录

- [你现在在哪一步](#你现在在哪一步)
- [它们通常怎么配合](#它们通常怎么配合)
- [十三个技能](#十三个技能)
- [接入 Stitch MCP](#接入-stitch-mcp)
- [三档、四道门、三条红线](#三档四道门三条红线)
- [门口的五条习惯](#门口的五条习惯)
- [安装](#安装)
- [日志和机器检查](#日志和机器检查)
- [仓库里有什么](#仓库里有什么)
- [参与贡献](#参与贡献)

## 你现在在哪一步

下面是任务示例。用自己的话说清目标即可。

| 你的情况 | 打开 | 可以这样说 |
| --- | --- | --- |
| 有想法，架构还没定 | [`architecture-from-idea`](skills/architecture-from-idea/) | 我还没定架构，不知道怎么分层。先选原型、曳光弹还是长期，把决定写下来。先别写功能代码。 |
| 架构定了，还没写成文档 | [`agent-constraint-docs`](skills/agent-constraint-docs/) | 架构已经定了，下一步写文档。请生成给 AI 看的约束文档。 |
| 文档有了，要做一件具体的事 | [`vibe-coding-loop`](skills/vibe-coding-loop/) | 文档已经有了。这一轮只做这一件：……（写上要做的功能）。做完给我 G1 门禁表。 |
| 准备合进主分支 | [`vibe-coding-loop`](skills/vibe-coding-loop/) | 可以合入了吗？三个检查员各写一句，并附证据。缺一句就不要说可以合入。 |
| 某条规则不能有例外 | [`architecture-guardrails`](skills/architecture-guardrails/) | 下一步做门禁，把这条规则变成 CI，不要只写在文档里。 |
| 出错了，还不知道为什么 | [`debug-with-logs`](skills/debug-with-logs/) | 昨天还好好的，今天白屏了。先别改代码。按日志告诉我断在哪一层。 |
| 新项目、接手，或准备给别人用 | [`project-essentials`](skills/project-essentials/) | 这是新项目，上线前检查一下哪些是强制的。每项先做最低版。 |
| 用户不在时也要做事的助手 | [`always-on-agents`](skills/always-on-agents/) | 请做一个常驻 agent，每天早上发我。先问是不是真的需要，再设计五个部件。先别写功能代码。 |
| 软件里要加人面对面的对话 | [`llm-chat-harness`](skills/llm-chat-harness/) | 给这个软件加一个应用内嵌AI助手。回答太慢或被截断时，先做本地快通道，再叫模型。 |
| 模型提议改变持久状态或触发外部动作 | [`ai-action-safety`](skills/ai-action-safety/) | 让助手更正刚刚提交的工单，做一次 AI 写入安全审查。 |
| 比较真实模型的理解、工具选择或端到端效果 | [`real-model-evaluation`](skills/real-model-evaluation/) | 给文档问答做真实模型盲测，比较改述与追问。 |
| 验证备份能回读、失败后能恢复且范围不越界 | [`data-recovery-drill`](skills/data-recovery-drill/) | 在可销毁副本做中断恢复演练，核对附件与另一个租户。 |
| 画面稿来自 Google Stitch | [`stitch-ui`](skills/stitch-ui/) | 网页按 `code.html` 原样搬。原生 App 把 `DESIGN.md` 译成主题色，不用 WebView。网页路径在 1440×900 和 390×844 留截图。 |

不说英文名也可以。这些词已经写在触发说明里：「还没定架构」「下一步写文档」「可以合入了吗」「下一步做门禁」「昨天还好好的」「上线前检查」「每天早上发我」「code.html」、Google Stitch、「画面走样」「应用内嵌AI助手」。

## 它们通常怎么配合

实线是常见下一步。虚线是有条件才走，而且可以再走。

```mermaid
flowchart LR
  A["architecture-from-idea"] --> B["agent-constraint-docs"]
  B --> C["vibe-coding-loop"]
  A -.-> F["project-essentials"]
  A -.-> G["always-on-agents"]
  A -.-> I["llm-chat-harness"]
  I -.-> J["ai-action-safety"]
  I -.-> K["real-model-evaluation"]
  C -.-> K
  F -.-> L["data-recovery-drill"]
  B -.-> D["architecture-guardrails"]
  C -.-> D
  C -.-> E["debug-with-logs"]
  E -.-> C
  G -.-> B
  I -.-> B
  C -.-> H["stitch-ui"]
  C -.-> I
```

看不清图时读这几句：

1. 还没定架构，用 `architecture-from-idea` 选档。定了，用 `agent-constraint-docs` 写成给 AI 的文档。
2. 文档有了，每个编码任务用一次 `vibe-coding-loop`。一个对话做完整个应用会留下半成品。
3. `project-essentials` 贯穿全程，不是顺序里的一站。开工和发布时按档位核对。
4. 有不能例外的规则，才用 `architecture-guardrails`。任何阶段出了问题、原因还不知道，都先用 `debug-with-logs`，修好再回到编码循环。
5. 只有要做被事件或定时器叫醒的助手，才用 `always-on-agents`。只有人面对面的应用内嵌对话，才用 `llm-chat-harness`。画面稿来自 Google Stitch 时用 `stitch-ui`：网页按 `code.html` 原样搬，原生 App 按 `DESIGN.md` 翻译，运行时不用 WebView。

图和每条关系的出处在 [`NAVIGATION.md`](NAVIGATION.md)。本仓库只保存这张总图。某个项目用过哪些技能，记在那个项目自己根目录的 `SKILL_MAP.md` 和 `SKILL_MAP.html`。空白稿在 [`SKILL_MAP.md`](skills/agent-constraint-docs/templates/SKILL_MAP.md) 和 [`SKILL_MAP.html`](skills/agent-constraint-docs/templates/SKILL_MAP.html)。两个项目可以共用这一份技能目录，使用记录仍然分开。

读过或装上，都不算用过。打开网页不会自动改这两份文件。已接入[自动入口](docs/portable-start.md)时直接说目标。首次手动引导见 [`NAVIGATION.md`](NAVIGATION.md)。

## 十三个技能

| 技能 | 它做什么 | 你得到什么 |
| --- | --- | --- |
| [`skill-orchestrator`](skills/skill-orchestrator/) | 分轮澄清需求，选择本阶段的能力 | 约定范围、版本和验证证据 |
| [`architecture-from-idea`](skills/architecture-from-idea/) | 有想法或新项目，先分流再定架构。未确认走哪条路之前，不写功能代码 | 选好的档位、分层和依赖规则、每条关键决定一条 ADR。有界面时，把画面稿来源写进 ADR |
| [`agent-constraint-docs`](skills/agent-constraint-docs/) | 架构已经或正在定下来，写助手会遵守的文档 | `AGENTS.md`、PRD、ARCHITECTURE、RULES，以及计划、ADR、PR、任务模板。`AGENTS.md` 是短目录，大约 100 行 |
| [`vibe-coding-loop`](skills/vibe-coding-loop/) | 文档有了之后，一个编码任务走一轮 | 有边界的任务单、必要时的计划、改动、真实命令证据、审查和门禁表 |
| [`architecture-guardrails`](skills/architecture-guardrails/) | 某条规则不能有例外，要变成 lint、结构测试、CI 或 hook | 失败时带着改法的检查，以及可以放进项目的门禁文件 |
| [`debug-with-logs`](skills/debug-with-logs/) | 报错、崩溃、白屏、测试失败，或「昨天还好好的」，原因还不知道 | 复现步骤、按 `request_id` 读出的根因、最小修复、一条回归测试、一份可以直接交给助手的 bug 报告 |
| [`project-essentials`](skills/project-essentials/) | 开新项目、接手、准备给别人用或发布 | 全体技能共用的强制清单 [`MANDATORY.md`](skills/project-essentials/MANDATORY.md)，以及按档位列出的软件必备件 |
| [`always-on-agents`](skills/always-on-agents/) | 要做一个被事件或定时器叫醒、用户不在时也干活的助手 | 先判断是不是真的需要。需要的话，设计五个部件：收件箱、定时器、记忆、权限、发件箱。这一步不写功能代码。它大部分时间在睡觉，被叫醒才做一段。表结构是本库自己的，还没有做过大规模验证 |
| [`llm-chat-harness`](skills/llm-chat-harness/) | 要在软件里做人面对面的对话助手 | 本地快通道、代码预计算、先看 `finish_reason` 的流式、客户端排版、草稿留存。常驻后台仍用 `always-on-agents` |
| [`ai-action-safety`](skills/ai-action-safety/) | 模型提议改变持久状态或触发外部动作 | 让助手更正刚刚提交的工单，做一次 AI 写入安全审查。 |
| [`real-model-evaluation`](skills/real-model-evaluation/) | 比较真实模型的理解、工具选择或端到端效果 | 给文档问答做真实模型盲测，比较改述与追问。 |
| [`data-recovery-drill`](skills/data-recovery-drill/) | 验证备份能回读、失败后能恢复且范围不越界 | 在可销毁副本做中断恢复演练，核对附件与另一个租户。 |
| [`stitch-ui`](skills/stitch-ui/) | 画面稿来自 Google Stitch，要做进项目，或已经做的画面相对稿走样了 | 网页：层级和 Tailwind 类名从 `code.html` 原样搬，构建期在本地编译，两档视口对照稿。原生 App：以 `DESIGN.md` 和 `preview.png` 为合同，译成主题色和共享组件，不用 WebView。怎么拉稿写在第 0 步。各客户端怎么接，写在 [`mcp-setup.zh-CN.md`](skills/stitch-ui/mcp-setup.zh-CN.md) |

装的时候拷**整个文件夹**。旁边的文件是步骤用到才打开的，只拷 `SKILL.md` 会缺模板。

| 技能 | 请一起拷上 |
| --- | --- |
| `architecture-from-idea` | `DEMO.md`（原型）、`LONG.md`（长期）、`PRINCIPLES.md`（术语的大白话）、`LOGGING.md`（日志字段） |
| `agent-constraint-docs` | `templates/` 里的空白稿，含使用地图 `SKILL_MAP.md` 和 `SKILL_MAP.html` |
| `vibe-coding-loop` | 只有 `SKILL.md` |
| `architecture-guardrails` | `recipes/`（依赖方向、文件大小、hook、日志、强制门禁）；`templates/project/`（拷进你的项目） |
| `debug-with-logs` | `WORKFLOW.md`（定位步骤）、`LOGS.md`（好日志长什么样、各平台日志在哪看）、`BUG_REPORT.md` |
| `project-essentials` | `MANDATORY.md`；`essentials/` 里每个必备件一个短文件；`templates/` 里的 `.env.example`、`CHANGELOG.md`、`GATE_REPORT.md`、`WAIVERS.md` |
| `always-on-agents` | `PRINCIPLES.md`、`CHECKLIST.md`；`templates/` 里的 `inbox.sql`、`timers.sql`、`outbox.sql`、`MEMORY.md`、`PERMISSIONS.md`、`SEND_POLICY.md` |
| `llm-chat-harness` | `SKILL.md`；`references/prompt-blueprint.md`（静态 system 和动态 XML user 的骨架） |
| `ai-action-safety` | `SKILL.md` · [references](skills/ai-action-safety/references/) · [templates](skills/ai-action-safety/templates/) |
| `real-model-evaluation` | `SKILL.md` · [references](skills/real-model-evaluation/references/) · [templates](skills/real-model-evaluation/templates/) |
| `data-recovery-drill` | `SKILL.md` · [references](skills/data-recovery-drill/references/) · [templates](skills/data-recovery-drill/templates/) |
| `stitch-ui` | `SKILL.md`（步骤）、`README.md`（短说明）、`mcp-setup.zh-CN.md` 和 `mcp-setup.md`（怎么接 Stitch MCP） |

## 接入 Stitch MCP

Google Stitch MCP 是一台远程服务，地址是 `https://stitch.googleapis.com/mcp`。客户端带上请求头 `X-Goog-Api-Key`。在 Stitch 的 Settings → API Keys 里创建密钥，放进环境变量 `STITCH_API_KEY`，或放进该客户端自己的本机配置。

Cursor、Codex、Claude Code、Grok Build、Antigravity、Gemini CLI 的配置块在 [`skills/stitch-ui/mcp-setup.zh-CN.md`](skills/stitch-ui/mcp-setup.zh-CN.md)。英文在 [`mcp-setup.md`](skills/stitch-ui/mcp-setup.md)。接上之后，助手按 [`stitch-ui`](skills/stitch-ui/SKILL.md) 第 0 步把 `code.html` 存到本机。

## 三档、四道门、三条红线

日常说法：起飞前的检查单。正式清单只以 [`MANDATORY.md`](skills/project-essentials/MANDATORY.md) 为准，编号 M-01 到 M-15。下面是速查。

每一项按档位标 **MUST**（不过就停）、**SHOULD**（要写进表，不过也可以继续）或 **—**（这一档不适用）。

### 三档

在 `architecture-from-idea` 里选定。

| 档位 | 一句话 | 始终要过的 MUST |
| --- | --- | --- |
| 原型 | 只为回答一个问题，答完就扔。README 第一行写「原型，会扔掉」 | 7 项：版本控制（M-01）、一条命令能跑加 README（M-02）、密钥不进仓库（M-03）、最小日志（M-04）、不吞错（M-05）、提交前用大白话讲改动（M-07）、锁文件已提交（M-09） |
| 曳光弹 | 端到端最薄的一条真实路径，留下当骨架 | 10 项：M-01 到 M-09 的加强版，再加决定和架构笔记（M-12） |
| 长期 | 要演进、要上线，多个人或多个助手会改 | 11 项：曳光弹的全部，再加版本号、CHANGELOG 和回滚办法（M-13） |

另外两条看项目本身：

- 存了真实用户数据（记作 [D]）：三档都加数据安全（M-11）。
- 别人能访问到（记作 [P]）：三档都加新手版安全 8 条（M-10）。长期再加健康检查和错误上报（M-14）。

原型的冒烟测试是建议。已经有测试却失败时，原型也会被挡住。

档位说不清：先问。问不了，按曳光弹做，并在门禁表第一行写明。

为了以后好改而设计的架构，不适合一个用完就扔的原型。用完就扔的做法，也不适合要长期演进的项目。

### 四道门

| 门 | 什么时候 | 不过会怎样 |
| --- | --- | --- |
| G0 开工 | 选完档、写第一行功能代码之前；接手已有项目时也过 | 先补必做项 |
| G1 做完 | 每个任务说「完成」之前；每次修完 bug | 不能说完成 |
| G2 合入 | 合进主分支之前 | 不合入。三个检查员各写一句，并附证据 |
| G3 发布 | 第一次给别人用之前；每次发布之前 | 不发布 |

没有 PR、直接提交到主分支的项目（多数原型是这样）：G2 的项在每次提交前随 G1 一起查。

每一格只能是 **PASS**、**FAIL**、**WAIVED**、**N/A**。PASS 要有证据：命令和退出码、完整提交号、环境、文件路径或日志行。没有证据就写 FAIL。被权限或网络挡住，也写 FAIL，并在证据里写明被挡住。空白表在 [`GATE_REPORT.md`](skills/project-essentials/templates/GATE_REPORT.md)。

豁免只认你亲口说的话，记在项目的 `docs/WAIVERS.md`。助手不能自己豁免。长期项目另写一条 ADR。

### 三条红线

任何档位、任何说法都不能豁免。全文在 `MANDATORY.md`。

1. **R-1** 密钥不进仓库，也不写进日志。
2. **R-2** 不对真实用户数据做没有备份的删除、覆盖或改结构。
3. **R-3** 不编造测试结果或检查结果，包括门禁表里的证据。

## 门口的五条习惯

这五条借自 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 的用法，写进这十三个技能自己的正文。没有把他的 26 个技能搬进来。怎么用、怎么更新，见 [`docs/five-checks.md`](docs/five-checks.md)。

| 习惯 | 在哪 | 做什么 |
| --- | --- | --- |
| 借口本 | 每本 `SKILL.md` 开头 | 左边是助手爱说的借口，右边是必须做的事 |
| 警报清单 | 紧挨着借口本，固定五行 | 看见就停。前三行就是上面的三条红线 |
| 口袋要轻 | `SKILL.md` 留步骤和交卷证据 | 长讲解放在旁边的文件，用到再打开 |
| 抢答小测验 | [`evals/routing.json`](evals/routing.json) | 十三句人话，每句只能有一个技能对上。改了触发词之后，在仓库根运行 `pwsh scripts/check-routing.ps1` |
| 三个检查员 | `vibe-coding-loop` 第 6 步 | 合入前各写一句：做对了吗、安全吗、房子图还在吗。这三句不是新的编号 |

测验通过只说明这十三个触发词没有撞车。它不启动助手，也不证明真实对话里一定会选对。

## 安装

使用这些技能不需要 Python、Node 或任何别的运行时。把文件夹放进助手会扫描的位置即可。装上不会自动执行里面的步骤。

先克隆这份目录，再从**它的根**拷贝。根目录里有 `NAVIGATION.md` 和 `skills/`。这份目录和助手扫描的目录不是同一棵树。

助手扫描的是名为 `skills` 的目录。`NAVIGATION.md` 放在这个目录的上一级。技能文件里的 `../../NAVIGATION.md` 和 `../../docs/five-checks.md` 都指向上一级。

```text
<parent>/
  NAVIGATION.md
  docs/five-checks.md
  docs/check-routing.ps1
  docs/routing.json
  skills/<skill-name>/SKILL.md
```

`<parent>` 用下面八个位置之一。相对关系相同。扫描目录不叫 `skills`，或还隔着别的层级时，不在这八个之内。

| 位置 | 谁能用 |
| --- | --- |
| 项目里的 `.agents/skills/`、`.cursor/skills/`、`.claude/skills/`、`.codex/skills/` | 这个项目 |
| 用户目录里的 `~/.agents/skills/`、`~/.cursor/skills/`、`~/.claude/skills/`、`~/.codex/skills/` | 这台机器上的各个项目 |

拷贝时请一起放上：

- `skills/` 里的完整技能文件夹（含里面的点文件）
- `NAVIGATION.md`，放到 `<parent>/NAVIGATION.md`
- `docs/five-checks.md`，放到 `<parent>/docs/five-checks.md`
- `scripts/check-routing.ps1`，放到 `<parent>/docs/check-routing.ps1`
- `evals/routing.json`，放到 `<parent>/docs/routing.json`

使用方项目自己的文档，用 `agent-constraint-docs` 的模板生成。本仓库的 [`AGENTS.md`](AGENTS.md) 和 [`docs/approvals.md`](docs/approvals.md) 留在本仓库：前者是这份目录给助手的指针，后者是本库自己的批准记录。使用记录放在每个项目自己的根目录，不放到 `<parent>`，也不放到全局技能目录。

安装前先检查导航、指南、路由脚本、题库和十三个技能目录的同名冲突。只用可信的普通目录，先在空目录验证。已有安装按 [更新步骤](docs/five-checks.md) 逐项核对。

两个初装示例已在 Windows 临时目录用 Git Bash 和 PowerShell 验证复制布局和冲突停止。未验证运行中助手加载、`$skill-installer` 或云端同步。

在本仓库根目录执行。`PARENT` 指向上一级，不要指到 `skills` 本身。

<details>
<summary>第一次安装（bash，已有同名文件会停）</summary>

```bash
PARENT=/absolute/path/to/project/.agents

set -eu
names="skill-orchestrator architecture-from-idea agent-constraint-docs vibe-coding-loop project-essentials architecture-guardrails debug-with-logs always-on-agents stitch-ui llm-chat-harness ai-action-safety real-model-evaluation data-recovery-drill"
for dir in "$PARENT" "$PARENT/docs" "$PARENT/skills"; do
  if [ -L "$dir" ] || { [ -e "$dir" ] && [ ! -d "$dir" ]; }; then
    echo "STOP: $dir"
    exit 1
  fi
done
for src in NAVIGATION.md docs/five-checks.md scripts/check-routing.ps1 evals/routing.json; do
  [ -f "$src" ] || exit 1
done
for file in NAVIGATION.md docs/five-checks.md docs/check-routing.ps1 docs/routing.json; do
  if [ -e "$PARENT/$file" ] || [ -L "$PARENT/$file" ]; then
    echo "STOP: $file already exists."
    exit 1
  fi
done
for name in $names; do
  [ -f "skills/$name/SKILL.md" ] || exit 1
  if [ -e "$PARENT/skills/$name" ] || [ -L "$PARENT/skills/$name" ]; then
    echo "STOP: $name already exists."
    exit 1
  fi
done
mkdir -p "$PARENT/skills" "$PARENT/docs"
for name in $names; do cp -R "skills/$name" "$PARENT/skills/"; done
cp NAVIGATION.md "$PARENT/NAVIGATION.md"
cp docs/five-checks.md "$PARENT/docs/five-checks.md"
cp scripts/check-routing.ps1 "$PARENT/docs/check-routing.ps1"
cp evals/routing.json "$PARENT/docs/routing.json"
```

</details>

<details>
<summary>第一次安装（PowerShell，同一套停下来的规则）</summary>

已有安装请按 [更新步骤](docs/five-checks.md) 逐项核对。

在本仓库根目录执行。把 `$PARENT` 改成你的上一级。

```powershell
$PARENT = "$env:USERPROFILE\.agents"

$ErrorActionPreference = "Stop"
$skillsDir = Join-Path $PARENT "skills"
foreach ($dir in @($PARENT, $skillsDir, (Join-Path $PARENT "docs"))) {
  $existing = Get-Item -LiteralPath $dir -Force -ErrorAction SilentlyContinue
  if ($existing -and (!$existing.PSIsContainer -or ($existing.Attributes -band [IO.FileAttributes]::ReparsePoint))) {
    throw "STOP: $dir"
  }
}
foreach ($src in "NAVIGATION.md","docs/five-checks.md","scripts/check-routing.ps1","evals/routing.json") {
  if (!(Test-Path -LiteralPath $src -PathType Leaf)) { throw "Missing $src" }
}
foreach ($file in "NAVIGATION.md","docs/five-checks.md","docs/check-routing.ps1","docs/routing.json") {
  if (Test-Path -LiteralPath (Join-Path $PARENT $file)) { throw "STOP: $file already exists." }
}
$names = @(
  "skill-orchestrator",
  "architecture-from-idea", "agent-constraint-docs", "vibe-coding-loop",
  "project-essentials", "architecture-guardrails", "debug-with-logs",
  "always-on-agents", "stitch-ui", "llm-chat-harness", "ai-action-safety", "real-model-evaluation", "data-recovery-drill"
)
foreach ($name in $names) {
  if (!(Test-Path -LiteralPath "skills/$name/SKILL.md" -PathType Leaf)) { throw "Missing $name" }
  if (Test-Path -LiteralPath (Join-Path $skillsDir $name)) {
    Write-Output "STOP: $PARENT\skills\$name already exists. Not merging."
    exit 1
  }
}
New-Item -ItemType Directory -Force -Path $skillsDir, (Join-Path $PARENT "docs") | Out-Null
foreach ($name in $names) {
  Copy-Item -LiteralPath "skills/$name" -Destination (Join-Path $skillsDir $name) -Recurse
}
Copy-Item -LiteralPath "NAVIGATION.md" -Destination (Join-Path $PARENT "NAVIGATION.md")
Copy-Item -LiteralPath "docs\five-checks.md" -Destination (Join-Path $PARENT "docs\five-checks.md")
Copy-Item -LiteralPath "scripts\check-routing.ps1" -Destination (Join-Path $PARENT "docs\check-routing.ps1")
Copy-Item -LiteralPath "evals\routing.json" -Destination (Join-Path $PARENT "docs\routing.json")
```

</details>

只拷一个技能时，同一个上一级仍然要有 `NAVIGATION.md`，技能里的链接才找得到。`NAVIGATION.md` 里指向没拷贝的技能的链接会对不上。

### Cursor

见 [Cursor Agent Skills 文档](https://cursor.com/docs/skills)。项目里用 `.cursor/skills/` 或 `.agents/skills/`。这台机器上的各个项目用 `~/.cursor/skills/` 或 `~/.agents/skills/`。为了兼容，Cursor 也会读 `.claude/skills/` 和 `.codex/skills/`。在 Agent 对话里输入 `/`，再搜技能名字，可以手动调用。

Cursor 不会只凭 GitHub 地址导入本仓库（「From GitHub Repository」需要仓库里有 `.cursor-plugin/marketplace.json`，本仓库没有）。`~/.cursor/skills/` 里的技能要先同步，Cloud Agent 才能用，详见 Cursor 文档。这次没有核对那次同步。

### Claude Code

见 [Claude Code Skills 文档](https://code.claude.com/docs/en/skills)。项目里用 `.claude/skills/<名字>/SKILL.md`，提交进仓库后团队也能用。这台机器上的各个项目用 `~/.claude/skills/<名字>/SKILL.md`。Claude 会按 `description` 选用，也可以直接输入 `/architecture-from-idea`。

### Codex

见 [Build skills 文档](https://learn.chatgpt.com/docs/build-skills)。仓库里的 `.agents/skills/` 从当前目录一直扫到仓库根。`~/.agents/skills/` 在任何仓库都能用。也可以让内置的 `$skill-installer` 下载。用 `$` 点名，或输入 `/skills`。没出现时重启 Codex。这次没有用 `$skill-installer` 核对过。

### 其他助手

把每个技能的完整文件夹放到该产品文档规定的 `SKILL.md` 扫描目录，并让 `NAVIGATION.md` 留在 `skills` 的上一级。技能不会自己从一个产品搬到另一个产品。

## 日志和机器检查

没有日志，测试时出了错只能猜。所以在定架构时就把日志定下来：结构化、分级别、一个 `request_id` 贯穿各层，并且不记密钥和个人数据。字段清单在 [`LOGGING.md`](skills/architecture-from-idea/LOGGING.md)。出了问题用 `debug-with-logs`，拿着这个编号找到断在哪一层。[`LOGS.md`](skills/debug-with-logs/LOGS.md) 写了最少要有哪些字段，以及网页、服务端、浏览器扩展、桌面、命令行、iOS、Android、React Native、Flutter 的日志在哪看。

写在文档里的规则，只能让助手自己停下并报告。真正拦得住的是 CI 必需检查、hook 和分支保护。可以放进项目的文件在 [`templates/project/`](skills/architecture-guardrails/templates/project/)。装法、每一项对应哪个编号、分支保护怎么开、故意违规怎么验，见 [`recipes/mandatory-gates.md`](skills/architecture-guardrails/recipes/mandatory-gates.md)。项目里已经有同名文件时，请合并进去，直接覆盖会丢掉你原来的配置。

| 放进项目的文件 | 作用 |
| --- | --- |
| `scripts/check`，以及 Windows 用的 `scripts/check.ps1` | 一条命令按档位跑能机器查的项。有 MUST 失败时，退出码不是 0 |
| `scripts/check.conf` | 填写档位、是否存真实数据、是否对外，以及启动、测试、安装命令 |
| `.pre-commit-config.yaml` | 每次提交前做密钥扫描和快速检查 |
| `.github/workflows/ci.yml` | 每个 PR 和推到 `main` 时跑 `scripts/check --ci` |
| `scripts/agent-stop-hook`，以及 `.claude/settings.json`、`.cursor/hooks.json`、`.codex/hooks.json` | 助手想收工时跑检查 |
| `.cursor/rules/mandatory.mdc` | Cursor 每次都会读，指向项目 `AGENTS.md` 里的强制项 |

限度照实说：

- 这些检查是启发式的，会漏，也会误报。只有 M-01 到 M-06、M-08、M-09 的一部分能机器查。其余靠门禁表和审查。还没接进 CI 的检查，不能写成「已经强制」。
- `git commit --no-verify` 能跳过提交前检查。红色的 CI 要在分支保护里设成必需检查，并且不允许管理员绕过，才能挡住合入。
- 三家收工 hook 不一样（已对照各家官方文档）：Claude Code 和 Codex 在检查没过时能让助手接着改。Claude Code 连续这样拦下 8 次、中间没有调用工具之后，下一次不再拦。Cursor 的 stop hook 拦不住结束，只能自动再发一条消息，默认最多 5 次。hook 脚本是 bash。Windows 上这三家怎么执行它，模板没有测过。`check.ps1` 在 Linux 的 PowerShell 7 上测过，没有在 Windows PowerShell 5.1 上测过。
- 还没在真实环境核实的，记在 [issue #8](https://github.com/wisdom-km/agent-skills/issues/8)：hook 在真实会话里是否触发；`check.ps1` 在 Windows PowerShell 5.1 上能否运行；CI 在真实的 GitHub Actions 上能否跑通；分支保护在真实仓库里能否挡住合入。

## 仓库里有什么

```text
skills/<skill-name>/SKILL.md     给助手的步骤
skills/stitch-ui/mcp-setup.md     怎么接 Stitch MCP；中文是 mcp-setup.zh-CN.md
NAVIGATION.md                     技能之间怎么配合
docs/five-checks.md               门口五条习惯的用法
docs/approvals.md                 本库自己的批准记录，留在本仓库
evals/behavior.md                 跨领域行为复核题
evals/routing.json                抢答小测验的十三句话
scripts/check-routing.ps1         跑这十三句话的脚本
AGENTS.md                         本库给助手的指针，留在本仓库
README.md
README.zh-CN.md
LICENSE
```

## 使用须知

- 这些技能借鉴了公开的工程实践：Microsoft Engineering Fundamentals、Software Engineering at Google、Google SRE 发布检查清单、OpenAI 的 harness engineering、Claude Code best practices、DORA、NIST SSDF、OWASP ASVS。出处在 `MANDATORY.md` 第 10 节。这不是那些机构的官方标准。
- 项目仓库里放生成出来的文档：`AGENTS.md`、PRD、ARCHITECTURE、RULES。技能正文留在技能目录。

## 参与贡献

欢迎提 Issue 和 Pull Request：说不清的步骤、坏掉的链接、误报的检查，或和仓库内容对不上的说明。

- `skills/` 下一个技能一个文件夹，文件夹名和 `SKILL.md` 里的 `name` 一致。
- `description` 写清什么时候用。助手靠它决定打不打开。中文触发词留在 `description` 里。
- `SKILL.md` 用相对路径引用旁边的文件。
- 没核实的写成「未核实」。
- 示例里也不要放密钥或真实个人数据。
- 新技能就是 `skills/` 下的一个新目录。知道它和谁有关，就在 [`NAVIGATION.md`](NAVIGATION.md) 加一行。关系不清楚就保持未知。
- 某个项目的使用状态留在该项目自己的 `SKILL_MAP.md` 和 `SKILL_MAP.html`。

## 许可证

[MIT](LICENSE) © 2026 wisdom-km
