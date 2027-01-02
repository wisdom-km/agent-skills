---
name: agent-constraint-docs
description: >-
  Use when architecture is already agreed and the next step is to write or
  update documents that coding agents follow (AGENTS.md / CLAUDE.md, PRD,
  ARCHITECTURE, RULES or standards, exec plans, ADRs, acceptance records, PR and
  task templates); when creating them from an agreed architecture; or when
  existing agent docs are too long, stale, or contradictory. Also when the user
  says 架构已经定了, 下一步写文档, 下一步是写文档, 给 AI 的约束文档, 写项目文档, 把架构写成给 AI 的约束, or asks to
  generate AGENTS.md, CLAUDE.md, PRD, ARCHITECTURE, or RULES. Also when the
  logging or observability section of these docs is missing or thin, or the user
  says 日志写进文档, 可观测性怎么写, 日志规则.
---
# 给 AI 的约束文档

> **强制门禁**（本 skill 受 `project-essentials` 的 MANDATORY.md 约束）
> 1. 开始前确认档位（原型 / 曳光弹 / 长期）和条件：[D] 存真实用户数据，[P] 别人能访问。档位不明先问；问不了按曳光弹。
> 2. 本 skill 的关口：G0 开工门（把本档 MUST 写进 `AGENTS.md`「强制项」；文档写完时输出 G0 表）。到关口输出门禁表，每项只写 PASS（附证据）/ FAIL / WAIVED / N/A。
> 3. 任一 MUST 是 FAIL 就停下，报告「未满足：M-xx」和补法，不说「完成」。豁免只认用户原话，记进 `docs/WAIVERS.md`；红线 R-1 到 R-3 不可豁免。
> 4. 没装 `project-essentials` 时，按项目 `AGENTS.md` 的「强制项」执行；两者都没有，先建立 MUST 清单再继续。

## 门口

步骤和交卷证据留在本文件。怎么用这五条，见 [`docs/five-checks.md`](../../docs/five-checks.md)。右列是要做的事。空白稿在 [templates/](templates/)，用到再打开。

### 借口本

| 机器人爱说 | 必须这样回 |
| --- | --- |
| 文档以后再补，先让它跑起来 | 架构已经定时，先写出 agent 要读的文档，再编码。 |
| 把整份 skill 贴进项目 | 项目里只放生成出来的 AGENTS、PRD、ARCHITECTURE、RULES。 |
| 旧文档大概还对 | 过期或互相矛盾就改文档，或标明冲突。不靠记忆。 |

### 警报清单

看见就停，并做右边的事。前三条是红线，全文在 MANDATORY.md。

| 看见 | 停，然后 |
| --- | --- |
| 密钥在仓库或日志里 | 先移出，按泄露处理。这是红线 R-1。 |
| 没有备份，却要对真实用户数据删除、覆盖或改结构 | 只做可逆的部分。这是红线 R-2。 |
| 没有真实命令输出，却要写 PASS 或「做完了」 | 没有证据就写 FAIL。这是红线 R-3。 |
| 把本技能库的 AGENTS.md 或 approvals 抄进使用方项目 | 只用模板生成该项目自己的文档。 |
| 文档和代码矛盾，还继续编码 | 先改文档，或把冲突写明。 |

在架构已经（或正在）定下来、需要生成或更新 coding agent 会遵循的文档时使用：`AGENTS.md` / `CLAUDE.md`、PRD、ARCHITECTURE、RULES 或标准文档、执行计划、ADR、验收记录、PR 与任务模板。也用于现有 agent 文档太长、过期或互相矛盾时。

**使用地图。** 维护步骤只在 [`NAVIGATION.md`](../../NAVIGATION.md)，这里不重复。空白模板是 [templates/SKILL_MAP.md](templates/SKILL_MAP.md) 和 [templates/SKILL_MAP.html](templates/SKILL_MAP.html)。

还没有分流（原型 / 曳光弹 / 长期）时，先用 `architecture-from-idea`。把「不能有例外」的规则变成 lint / CI / hook 时，再用 `architecture-guardrails`。每个编码任务的执行用 `vibe-coding-loop`。

详细空白模板在 [templates/](templates/) 目录，按需复制到项目里，不要把本 skill 全文贴进仓库。

## 总原则

1. 只写 AI 读代码读不出来、或每次都要花时间重新挖的东西。[Claude Code memory](https://code.claude.com/docs/en/memory)：「它读代码能找到、而且真的会去看，就别写。」
2. 每条规则要能被核对：用具体命令、路径、数字，不写「保持整洁」。
3. 一个事实只写一处，其他地方放链接。
4. 规则冲突时写明优先级。建议默认：用户当场的明确指示 > RULES > ARCHITECTURE > PRD > 历史草案。
5. 未核实的写「未核实」；数值没测就写「待定标」，不让 AI 自己填数。
6. `AGENTS.md` 是目录，不是百科。目标约 100 行，硬上限约 200 行。[Harness Engineering](https://openai.com/index/harness-engineering/)：「给一张地图，而不是 1000 页手册。」文件变大就拆到 `docs/` 并在这里引用。[OpenAI 最佳实践](https://learn.chatgpt.com/guides/best-practices)：短而准；发现重复错误后再加规则。
7. 架构图与分层规则写在 `ARCHITECTURE.md`，`AGENTS.md` 只指向它。不要在 `CLAUDE.md` / `AGENTS.md` 里抄目录结构和架构概述（Claude Code 最佳实践列为可以不再做的事）。

## 按项目类型取舍

- **原型**：`README.md`（第一行写会扔掉）+ 短 `AGENTS.md`（命令 + 3–5 条禁止）+ `DECISIONS.md` + `PROGRESS.md`。不要搭完整体系。`AGENTS.md` 写一行「日志在哪看」，禁止里有「不吞错、不打印密钥」。
- **曳光弹**：上面这些，加上一张依赖允许表，以及第一条端到端路径的简短 ARCH 笔记。笔记里写日志字段、请求 ID 在哪生成、怎么一路传。
- **必备件**（三档都适用）：`project-essentials` 选出的必备件，命令写进 `AGENTS.md` 命令表，禁止项写进 RULES 禁止清单，发布前检查写进 DoD；文档里只放结论和命令，细则不抄。
- **强制项**（三档都适用，原型也要）：`AGENTS.md` 写「强制项」一节，列出本档 MUST 编号（来自 `project-essentials` 的 MANDATORY.md）。这一节让任何 agent 每次会话都读到门禁，不依赖哪个 skill 被加载。
- **长期**：生成本文列出的全套；长正文按节拆到 `docs/prd/`、`docs/arch/`，根文件只放索引。ARCH 写完整的日志节，RULES 写日志规则（L-xx），能查的接到门禁。

## 生成顺序

1. 从已确认的架构决定收集：一句话产品、范围外、依赖规则、禁止清单、命令、质量场景。
2. 先写 `ARCHITECTURE.md` 和 `PRD.md`（真相源），再写 `RULES.md`，最后写短 `AGENTS.md` 做路由。
3. 在 `AGENTS.md` 写「强制项」一节：档位、[D] / [P]、本档 MUST 编号和一句话、全量检查命令、豁免文件 `docs/WAIVERS.md`、「任一 MUST 不满足不得说完成」。再让各工具都读到它：
   - `CLAUDE.md` 写一行 `@AGENTS.md`（Claude Code 支持 `@path` 导入）。
   - Cursor：`.cursor/rules/` 下放一条类型为 Always Apply 的规则，只写一句「先读 `AGENTS.md` 的强制项，按它执行」（[Cursor rules](https://cursor.com/docs/context/rules)）。
   - Codex 在做任何工作之前读取 `AGENTS.md`（[OpenAI 文档](https://developers.openai.com/codex/guides/agents-md)），不用另加。
4. 补模板：`docs/adr/`、`docs/exec-plans/`、`docs/acceptance/`、`docs/evidence/`、PR 与任务模板。需要正式批准时加 `docs/approvals.md` 和 `docs/spec-changelog.md`。
5. 每条硬规则在 RULES 或 ARCH 的「怎么拦」列写上门禁或标「review」。然后打开 `architecture-guardrails`。
6. 输出 G0 门禁表（`project-essentials` 的 `templates/GATE_REPORT.md`）。M-12（文档）和本档其他 G0 项要有证据。
7. 做完判据：新开一个干净会话，只读 `AGENTS.md` 就能找到要读的节、说出本档 MUST，并且能按命令表跑通测试。

## AGENTS.md（或 CLAUDE.md）必须有的节

1. 一句话产品 + 不是什么。
2. 冲突优先级，并声明「本文只做指针」。
3. 开工前必读（通常是禁止清单和 DoD 的指针）。
4. **强制项（MUST）**：档位、本档 MUST、全量检查命令、豁免文件、「任一 MUST 不满足不得说完成」。原型也要有这一节。
5. **按任务类型读哪些节**（表格：任务类型 → 文件和节）。这是最有价值的路由表。不要要求 agent 先通读 PRD 和 ARCHITECTURE。产品有界面且稿来自 Stitch 时，表里加一行：先打开技能库的 `stitch-ui`。依赖规则写「构建期的 Tailwind 可以进 devDependencies，页面不加载 cdn.tailwindcss.com」。步骤不要抄进 `AGENTS.md`。
6. 命令表：安装、lint、类型检查、单测（含「只跑一个文件」）、全量检查、看日志（按请求 ID 查）；最好附上次实测退出码与日期，不把旧测量改写成新的。同一张表写下关键用户流程、怎么启动、预期结果和证据位置。验法写在这张已有的表里；只有写不下，才在项目里加一页短说明并在表中链接。不假设每种 agent 都会自动执行同一个路径。路由表里加一行「排查 bug → 先看日志，再读 ARCH 日志节」。
7. 禁止事项摘要，或指向 RULES 的清单。
8. 完成标准指针（DoD）。
9. 何时停下问人（规格冲突、范围变化、缺接口、花钱、密钥、改门禁）。
10. 可选：容易误导的地方（看着没用其实在用的目录、不许再抄的旧模式）。
11. 可选：子目录 `AGENTS.md` 只写本目录工具链，冲突以根为准。
12. 可选：Skills 使用地图。根 `AGENTS.md` 用两三句指向本项目的 `SKILL_MAP.md` 和 `SKILL_MAP.html`（怎么维护只看技能库 `NAVIGATION.md`）。不要把地图正文抄进 `AGENTS.md`。装上或打开网页都不会自动更新。

加载机制备忘：Codex 从项目根往下合并每层 `AGENTS.md`，越近越优先，默认合计上限 32 KiB（[Agents.md 指南](https://developers.openai.com/codex/guides/agents-md)）。Claude Code 没有 `CLAUDE.md` 时读 `AGENTS.md`，或用 `@AGENTS.md` 导入后再追加专属内容（[memory](https://code.claude.com/docs/en/memory)）。聊天里的明确指示覆盖文档。

空白稿见 [templates/AGENTS.md](templates/AGENTS.md)。

## PRD（做什么）

1. 状态行 + 版本 + 同级文档指针 + 依据来源
2. 一句话
3. 为谁（用户与场景）
4. 范围：范围内 / **范围外（明确不做）**
5. 产品层核心原则（3–5 条，能当判断依据）
6. 用户故事（编号 US-xx，可按 P1/P2/P3）
7. 验收标准：确定性标准（AC-xx，必须能写成自动测试）与质量/性能标准（QM-xx，没基准前写「待定标」）分开
8. 边界情况
9. 有性能或质量目标时，写基准集或定标前提
10. 里程碑：每个写「交付 + 退出条件（可观察证据）」，不估时间
11. 决策记录或指向 ADR
12. 术语表
13. 假设

模板节借鉴了 github/spec-kit 的 `spec-template.md`（MIT）。空白稿见 [templates/PRD.md](templates/PRD.md)。

## ARCHITECTURE（怎么搭）

1. 设计目标，按优先级排
2. 进程 / 部署拓扑
3. 分层与依赖规则（图 + 文字；写明 UI → seam → core）
4. 调研依据（来源 → 要点 → 落到本项目的具体规定）——让 AI 理解「为什么」
5. 接口（seam）形状规则：只传普通数据、错误是数据、一个用户操作一次调用、大数据传 ID、不含展示信息、小而深
6. 目录结构 + 每个切片的统一模板
7. 模块清单；切片之间的依赖允许矩阵
8. 禁止事项表（编号 | 禁止什么 | 为什么 | 怎么拦）
9. 文件与函数大小（建议上限 / 硬上限 / 例外；豁免只走 ADR 且带到期）
10. 端口与引擎抽象、插件或注册表
11. 数据模型与存储、配置与密钥隔离、版本与迁移
12. 协议与版本协商（如有）
13. 运行日志与可观测性。目的：测试或线上出问题时，拿一个请求 ID 就能定位到哪一层、什么原因。字段、级别、绝不记什么，按 [`LOGGING.md`](../architecture-from-idea/LOGGING.md) 逐项写进项目的 ARCH，不要在这里重抄一遍。空白节在 [templates/ARCHITECTURE.md](templates/ARCHITECTURE.md)。按项目类型取舍：原型只在 `AGENTS.md` 写一行日志在哪；曳光弹写字段和请求 ID 怎么传；长期写全节，并写明指标和链路是「未落地」还是「已落地」。
14. 测试策略（core / 适配器契约 / 协议 / ui / e2e / 基准）
15. CI 门禁表（编号 | 工具 | 内容）。未落地的门禁要写明，避免「CI 全绿」被理解成全部已强制
16. 教训章（如果有旧系统）
17. 开发环境与命令
18. 质量属性场景 / 效用树
19. 决策记录与变更

空白稿见 [templates/ARCHITECTURE.md](templates/ARCHITECTURE.md)。

## RULES / 标准文档（怎么协作）

1. 适用对象（人和 AI）、冲突优先级
2. 编码约定（严格度、错误处理、禁止的逃逸注释等）；运行日志规则（L-xx：错误带上下文和请求 ID 记一次、不吞错、core 只用注入的 logger、新边界加日志、不记密钥和个人数据）
3. 测试命名与组织（建议「&lt;结果&gt; when &lt;条件&gt;」，带 AC 编号）
4. 依赖引入规则（用途、许可证、体积、替代方案；白名单 / 黑名单）
5. 分支、提交、PR：一次一件事或一个切片；Draft 是否优先按项目选择
6. 并行：开工前声明要改的切片与热点文件；契约先行；热点文件尽量小改
7. 测试纪律：同一提交全量只跑一次；失败只重跑失败项；flaky 隔离，根因未明不删除；skip 视为失败；跳过 hook 不算通过；被挡住两次仍不放行；付费或真机测试是否进门禁要写明
8. 评审清单（证据能对上精确提交；不能靠放宽本次检查通过。不强制另建 `REVIEW.md`）
9. Agent 绝不能做的事（编号 | 禁止 | 机器兜底：门禁编号或 review）。典型：force push、直推主干、自己合入（若项目不允许）、发版、写入密钥、扩大范围、绕过门禁、手改生成文件、编造上游能力或测试结果
10. 文档规则（唯一真相源、改规格同 PR、变更记录、未核实标记）
11. 关键架构约束的执行细则 + 交接时必须原样引用的一句话 + 完成说明模板
12. Definition of Done：只列条件并指向已有条文，不另写一套

空白稿见 [templates/RULES.md](templates/RULES.md)。

## 执行计划

默认用轻型（适合有人审计划再写代码）：现状理解 / 计划-实际-证据表 / 决策记录 / 证据链接 / 自检「影响 ARCH 或 PRD 吗」。建议门槛：改动会跨模块，或预计超过一小块有边界的工作（[How OpenAI uses Codex](https://openai.com/business/guides-and-resources/how-openai-uses-codex/) 提到约一小时或几百行的粒度）。第一笔提交可以只有计划，审过再写实现。计划必须自包含，不依赖聊天记录。

长任务、可能跨多个上下文窗口时，改用 OpenAI 的重型 `PLANS.md`（页面标注 archived，结构仍可用）：Purpose / Progress / Surprises / Decision Log / Outcomes / Context / Plan of Work / Concrete Steps / Validation / Idempotence / Artifacts / Interfaces。要求：自包含、活文档、新手能端到端实现、产出可演示行为、术语用白话定义；验收写成可观察行为，不是内部属性。[cookbook 原文](https://cookbook.openai.com/articles/codex_exec_plans)。

两种骨架见 [templates/EXEC-PLAN.md](templates/EXEC-PLAN.md)。

## ADR 与其他记录

ADR 五节（Michael Nygard 2011）：背景 / 选项 / 决定 / 后果 / 状态（提议 / 采纳 / 被取代）。被取代时改状态并指向新页，不在旧文追加「后来改为」。SAP §22.7 可补：证据、谁做的、为什么走捷径。见 [templates/ADR.md](templates/ADR.md)。

- 任务单：关联 US/AC、切片、约束、涉及文件（标层与热点）、参照实现（要模仿的现有模块）、要做 / 不要做、验收命令与预期退出码。对应 OpenAI 的 Goal / Context / Constraints / Done when，以及「按模块 X 的方式实现」。
- PR 模板：改了什么为什么、计划或现状理解、测试证据（命令、结果、SHA）、新边界加了哪些日志、G2 门禁表、未验证项、自审表。
- 豁免记录：项目的 `docs/WAIVERS.md`（空白稿在 `project-essentials` 的 `templates/WAIVERS.md`）；长期项目每条豁免另写一条 ADR。
- 验收记录：结果只能是 PASS / FAIL / 未核实。另记事实（通过 / 失败 / 被阻断 / 未核实）、精确 head、环境和证据位置。被阻断或未核实不能把结果写成 PASS。可记密钥是否存在，不写值；日志去掉授权头。
- bug 报告：不在项目文档里另写，用 `debug-with-logs` 的 BUG_REPORT.md；需要时拷到项目的 `.github/ISSUE_TEMPLATE/bug.md`。
- 事故复盘：无指责；时间线、影响、检测、数据是否离开本机、修复、验证；哪条日志定位了问题，缺了哪条日志、补在哪。用来看规则会不会误报时，留一个失败案例和一个正常对照，不另建评测平台。
- 批准记录（若需要）：时间 | 原话 | 来源 | 批了什么 | 不包括 | 落点；没记在这里的不算批准。批准原文不放进公共 README。
- 门禁改法目录：每个门禁 ID → 问题、改法、规格位置；工具失败时把这段说明追加给 agent。

## 写完后的维护

- 同一错误犯两次：复盘并更新 `AGENTS.md`；文档管不住就升级为代码检查（OpenAI 最佳实践与 harness）。
- 定期检查文档是否过期（链接、状态行、目录是否还存在）。可选工具思路：文档 linter、漂移检查。
- Slack、文档站点、脑子里的决定，对 agent 等于不存在，要写进仓库（harness）。
- 强制不变量，不微管实现：例如要求在边界解析数据形状，但不规定必须用哪个库。

### 验收条件变了，四处一起改

记录旧条款及版本 → 决策者、时间和可核对的授权来源 → 新条款、生效范围、延期项与复议条件。同步产品说明、任务计划、验收样本和发布说明，保留旧失败的解释。涉及权限或安全底线时仍按适用门禁处理。

用反向断言证明被取消的行为不会悄悄恢复，再验证保留的手动路径。例：改为审核后发布，检查预览可用、未审核内容在重启后仍不可见、授权审核后才发布。旧要求与新指令冲突未澄清时，不得自行删除测试或改成跳过。

## 交付前自检

- [ ] AGENTS.md 明显短于真相源，且有「按任务类型读哪些节」表
- [ ] 每条硬规则都有「怎么拦」
- [ ] 没有把目录结构和架构长文抄进 AGENTS.md
- [ ] 命令表可复制执行；未测数字标了待定标；表里有关键流程、预期结果和证据位置
- [ ] ARCH 有日志节（原型至少在 `AGENTS.md` 有一行日志在哪），命令表里有看日志的命令
- [ ] `AGENTS.md` 有「强制项」一节，列出本档 MUST；`CLAUDE.md` 有 `@AGENTS.md`；用 Cursor 时有 Always Apply 规则指向它
- [ ] 输出了 G0 门禁表
- [ ] 门口五行警报没有被踩；红线没有写成豁免
- [ ] 若这一步实际用了本 skill：本项目 `SKILL_MAP.md` 有状态、证据和下一步理由。只打开文件不算用过
