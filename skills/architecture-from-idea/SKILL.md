---
name: architecture-from-idea
description: >-
  Use when architecture is not decided yet and the user has a software idea or a
  new project, or wants to start the full flow from idea through architecture to
  coding: first choose throwaway demo vs tracer-bullet skeleton vs long-lived
  product, then pick the architecture (layers, dependency rule, ports/adapters,
  deep modules, UI-core split) and record the decisions before any code. Also
  when the user asks how to architect, layer, or modularize an app, or says
  还没定架构, 从想法开始, 怎么设计架构, 怎么分层, 怎么模块化, 先做 demo 还是长期项目, 原型还是正式项目, 从想法到架构, or
  走完全流程从想法到 Vibe Coding. Also when the user asks how to design
  runtime logging or observability into the architecture, or says 日志怎么设计,
  可观测性, 出了问题怎么定位.
---
# 从想法到架构

> **强制门禁**（本 skill 受 `project-essentials` 的 MANDATORY.md 约束）
> 1. 开始前确认档位（原型 / 曳光弹 / 长期）和条件：[D] 存真实用户数据，[P] 别人能访问。档位不明先问；问不了按曳光弹。
> 2. 本 skill 的关口：G0 开工门（第 2 步选完档位之后、写业务代码之前）。到关口输出门禁表，每项只写 PASS（附证据）/ FAIL / WAIVED / N/A。
> 3. 任一 MUST 是 FAIL 就停下，报告「未满足：M-xx」和补法，不说「完成」。豁免只认用户原话，记进 `docs/WAIVERS.md`；红线 R-1 到 R-3 不可豁免。
> 4. 没装 `project-essentials` 时，按项目 `AGENTS.md` 的「强制项」执行；两者都没有，先建立 MUST 清单再继续。

## 门口

步骤和交卷证据留在本文件。怎么用这五条，见 [`docs/five-checks.md`](../../docs/five-checks.md)。右列是要做的事。

### 借口本

| 机器人爱说 | 必须这样回 |
| --- | --- |
| 先写一点代码，架构以后再补 | 先选档，把架构写进文件，再写功能代码。 |
| 纸模型也要上全套长期文档 | 按刚选的档交卷。原型不交长期项。 |
| 我心里已经有架构了 | 写进决定记录才算定了。聊天里说过不算。 |
| 为了不加依赖，把画面稿翻译成手写 CSS | 构建期编译可以是 devDependency，先写 ADR。运行时不请求外网。搬运打开 `stitch-ui`。 |
| 先做自动识别/自动分类，手动修改以后再补 | 任何启发式或 AI 自动推断第一天就要留手动覆盖口、恢复自动口和实体改名/迁移联动，否则等于把错固化进真实数据。 |
| 界面算一套、AI 提示词再写一套差不多 | 业务口径只能在核心层写一份单一事实源，界面、筛选和 AI 摘要全部调用同一份函数。 |

### 警报清单

看见就停，并做右边的事。前三条是红线，全文在 MANDATORY.md。

| 看见 | 停，然后 |
| --- | --- |
| 密钥在仓库或日志里 | 先移出，按泄露处理。这是红线 R-1。 |
| 没有备份，却要对真实用户数据删除、覆盖或改结构 | 只做可逆的部分。这是红线 R-2。 |
| 没有真实命令输出，却要写 PASS 或「做完了」 | 没有证据就写 FAIL。这是红线 R-3。 |
| 还没选档就写功能代码 | 先选原型、曳光弹或长期。问不了就写明按曳光弹。 |
| 架构只停在聊天里 | 写进决定记录，再进入下一步。 |

用户有软件想法或新项目、要决定怎么分层/模块化、或问「先做 demo 还是长期项目」时使用本 skill。先分流，再定架构，再写约束文档。未确认路径前不要写业务代码。

**使用地图。** 维护步骤只在 [`NAVIGATION.md`](../../NAVIGATION.md)，这里不重复。

配套 skill（本步做完再打开，不要一上来全读）：
- 架构定稿后写给 AI 的文档：`agent-constraint-docs`
- 每个编码任务的循环：`vibe-coding-loop`
- 把「不能有例外」的规则变成机器检查：`architecture-guardrails`
- 要做被事件或定时器叫醒、用户不在时也干活的 agent：`always-on-agents`
- 要在软件里做人面对面的对话助手：`llm-chat-harness`。后台常驻仍用上一本。
- 产品有界面：来源按第 4 步第 12 条写进 ADR。搬运打开 `stitch-ui`。

需要向人解释术语或出处时，再读同目录 [PRINCIPLES.md](PRINCIPLES.md)。定日志字段时读 [LOGGING.md](LOGGING.md)。demo 细则见 [DEMO.md](DEMO.md)，长期细则见 [LONG.md](LONG.md)。

编码实现、仓库改动交给 `code-changes`。中文表达用 `plain-chinese`。不要在本 skill 里写死模型名或推理档位。

## 第 1 步：把想法问清楚（不写代码）

用选择题问，直到能写出一页规格。至少问清：
- 谁用、解决什么痛、一句话产品
- 范围外是什么（明确不做）
- 最重要的 1–3 个质量（快、稳、安全、易改、省钱等）
- 预期寿命、几个人或几个 agent 会改
- 有没有必须对接的现成系统
- 存不存用户数据；会不会给别人用（别人能访问到）。这两问决定要不要做数据备份和安全基础（见 `project-essentials`）
- 出了问题怎么查：谁看日志（自己、测试的人、agent、运维）；在哪看（终端、文件、日志平台）；从发现问题到定位要多快

最后一问别省。项目没有日志，测试时出了错就只能猜。OWASP 也要求在需求和设计阶段就定下记什么（[OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)「Which events to log」）。

出处：[OpenAI Codex 最佳实践](https://learn.chatgpt.com/guides/best-practices)（先访谈、挑战假设）；[Claude Code 最佳实践](https://code.claude.com/docs/en/best-practices)（访谈到能写 SPEC，再开新会话按规格做）；《The Pragmatic Programmer》Tip 75–77。

做完判据：能用一句话说出产品、用户、范围外，并且用户确认了。

### 先划出核心任务和可接受的手动路径

按真实频率、失败损失和替代成本列任务。没有频率数据就标为假设，不编百分比。对每项自动化问：拿掉模型后用户能否完成核心操作？失败时能否沿用输入继续？给出本轮必须、可手动、明确延期三栏，保留决定人和复议条件。

若同类问题每换句说法就要补分支，先用一对同词不同意图和一对同义不同词复现。区分缺业务能力、缺授权、缺证据、缺语义泛化。先确认核心任务，再决定是否扩工具。外部模型提出写操作时走 [AI 业务操作安全](../ai-action-safety/SKILL.md)。

## 第 2 步：判断走哪条路

用下表判断。任一「长期信号」成立，就不要按纯 demo 做。

| 问题 | 原型（demo）信号 | 长期信号 |
| --- | --- | --- |
| 代码以后还用吗？ | 验证完就扔 | 要演进、要上线 |
| 寿命 | 几天到几周 | 数月以上 |
| 要回答的问题 | 一个具体问题（算法行不行、界面好不好用） | 整个系统怎么连、怎么长 |
| 多少人 / agent 并行 | 1 个 | 多个（[Harness Engineering](https://openai.com/index/harness-engineering/)：agent 一多，严格分层是早期前提） |
| 钱、隐私、安全、数据迁移 | 没有 | 有（《Software Architecture in Practice》§24.3：这些要从一开始设计进架构） |

三种结果，不要混：

1. **原型（prototype）**：只为回答问题，答完就扔。《Pragmatic Programmer》Topic 13：必须讲清楚这段代码是一次性的、不完整的、无法补完的。README 第一行写「原型，会扔掉」。
2. **曳光弹（tracer bullet）**：端到端最薄的一条真实路径，留下当骨架。Topic 12；SAP §1.3：先做骨架，通信路径打通，功能最少，再增量长大。
3. **长期项目**：走第 3–5 步完整设计。

出处还有：SAP §1.3「为高可改性精心设计的架构不适合一次性原型（反之亦然）」；Ousterhout《A Philosophy of Software Design》第 3 章 tactical vs strategic。作者提到策略式投入约 6–18 个月回本、持续把约 10–20% 时间投到设计上，这是作者个人判断，引用时注明。

做完判据：写下选了哪一种、一句理由，用户确认。用户说不清、又没法再问时，按曳光弹走，并写明「档位未确认，按曳光弹」。

选定档位之后、跑 G0 之前，把 **产品闭环 5 问**写进决定记录或架构文档。答不上来的写「未定」和谁来补，不留空。

1. 哪些判断是自动或 AI 推断？对应的手动兜底与恢复自动在哪一屏？
2. 分类、状态分段、计数汇总的单一事实源放在核心层哪个模块？
3. 草稿、筛选、未保存表单的状态生存期是否独立于切页或销毁的局部视图？
4. 列表、卡片、历史、日志是否按 100 条、1 年的真实规模定好了上限，而不是按 3 条演示？
5. 高频状态表达是否具备视觉层级冗余（浅底、粗字、符号；中文强调用 Bold 700，不用 SemiBold 600）与热区、视觉尺寸解开？

做完判据：五问都有一句答案，写在决定记录里。

选定后跑 **G0 开工门**：打开 `project-essentials` 的 MANDATORY.md，按这个档位和 [D] / [P] 条件选出 MUST 项（原型 7 项：版本控制、一条命令跑 + README、密钥不进仓库、最小日志、不吞错、AI 用人话讲改动、锁文件），每项先做最低版，输出 G0 门禁表。任一 MUST 是 FAIL，不写业务代码。

## 第 3 步：列出驱动因素

长期项目必做；曳光弹做简化版；纯原型可跳过，只写下「要回答的那个问题」。

- 主要功能写成用户故事，按 P1 / P2 / P3 排。
- 最重要的质量属性写成**质量属性场景**（六要素：来源、刺激、环境、对象、响应、响应度量），放进效用树，按「业务价值 H/M/L × 技术风险 H/M/L」排序。出处：SAP §3.3、§19.4。
- 写下约束（必须用的平台、许可证、预算）与关注点。出处：SAP §20.2。
- 把「可诊断」写成一个关注点，并写一条场景。例如：「测试时一次操作失败，开发者拿着报错里的请求 ID，在日志里找到出错的那一层和原因。」能定时间就写时间，定不了标「待定标」。监控要回答两个问题：坏了什么、为什么坏（[Google SRE Book 第 6 章](https://sre.google/sre-book/monitoring-distributed-systems/)）。系统要「埋点充分」：排查问题时不需要再临时加日志（[OpenTelemetry Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/)）。

做完判据：每个排在前面的质量属性都有一条可测场景（有数字或可观察结果）。拿不到数字就标「待定标」，不编数字。

## 第 4 步：定架构

长期项目做完整 Iteration 0（SAP §24.3：中大型系统不能靠事后「涌现」补安全与性能）。曳光弹做最小版：依赖方向、核心与 UI 分开、一个装配入口、带请求 ID 的日志（下面第 8 条的简化版）。纯原型读 [DEMO.md](DEMO.md)，但下面第 1 条和第 2 条仍然要做。

按顺序做决定，每个关键决定写一行 ADR（背景 / 选项 / 决定 / 后果 / 状态）：

1. **领域核心是什么**：把业务规则列出来（校验、计价、状态转移、权限、失败条件）。它们以后只能住在 core。
2. **依赖规则**：源码依赖只能指向内圈；内圈不能提外圈的任何名字（函数、类、变量，以及外圈数据格式）。UI → 接口（seam）→ core。[Uncle Bob, 2012](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)。
3. **端口与适配器**：数据库、网络、模型服务、文件系统都放在端口后面；一个端口可插多个适配器（真实、内存假实现、测试夹具）。core 测试用假适配器跑。一个适配器只是假想接缝，两个适配器才是真接缝（mattpocock/skills `codebase-design`，MIT）。
4. **模块要深**：接口远比实现简单；按信息隐藏切模块，不按执行顺序切（时间分解是红旗）。《APOSD》第 4、5 章。
5. **按功能切片**：每片内部模板固定（domain / application(ports, use-cases) / adapters / ui / testing），对外只有一个入口。
6. **跨边界只传普通数据**：不传实体对象，不传数据库行；错误是数据（例如 Result）；一个用户操作一次调用。Uncle Bob：「simple data structures cross the boundaries」。
7. **唯一装配根**：只有一个地方 new 具体实现并注入；入口文件只装配，不写业务分支。
8. **运行日志与可观测性**：现在就定，不要等出了事再补。目标是：拿着一个请求 ID，就能找到出错的那一层和原因。逐项清单在 [LOGGING.md](LOGGING.md)。原型的底线仍以 [DEMO.md](DEMO.md) 为准。这条决定写一条 ADR。
9. **可插拔点**：预计会换的东西（服务商、引擎、存储、UI）在那里放端口或插件注册表。SAP §8.2 延迟绑定、§8.4 插件模式。
10. 用 ADD 迭代：每轮选一组驱动因素 → 选设计概念 → 实例化元素、分配职责、定接口 → 画草图并记决定 → 分析（最好找别人审）→ 风险驱动是否继续。SAP §20.2。
11. **Design it twice**：关键接口至少想两个方案再选。《APOSD》第 11 章。
12. **画面稿**：产品有界面时，视觉合同默认是 Google Stitch 导出的 `code.html`（层级、工具类、文件里的 tailwind.config）。写一条 ADR：稿在哪个目录、运行时不请求外网。用户明确说这屏不用 Stitch 时，把他的原话写进同一条 ADR。还没有导出目录就先问路径。不在本步把稿翻译成 CSS。实现打开 `stitch-ui`。没有 Tailwind 的原生 App 不在这里翻译：视觉合同改为同目录的 `DESIGN.md` 和 `preview.png`，步骤在 `stitch-ui` 的原生翻译分支。

Clean Architecture 的五个独立性（Uncle Bob）：独立于框架、可测（不靠 UI/DB/Web 测业务规则）、独立于 UI、独立于数据库、独立于任何外部机构。圈数不固定，依赖规则永远成立。

做完判据：有一张层或切片图、一张依赖允许表、一份禁止事项清单、每个关键决定一条 ADR，其中一条是日志决定（字段、级别、请求 ID 怎么传、绝不记什么、日志去哪）。

## 第 5 步：把架构写成给 AI 的约束

打开 `agent-constraint-docs`，生成：
- `AGENTS.md`（指针，约 100 行，不要写成百科）
- `PRD.md`、`ARCHITECTURE.md`、`RULES.md`
- 执行计划模板、ADR 目录、PR / 任务模板

把每条「不能有例外」的规则同时登记一个机器检查（打开 `architecture-guardrails`）。没有机器检查的标「review」。

人先手写第一个代表性功能（端到端），后面的功能让 AI「照着这个写」。出处：[Shipping Sora for Android with Codex](https://openai.com/index/shipping-sora-for-android-with-codex/)：人做架构、模块化、依赖注入、导航、鉴权和网络，再写几个代表性功能；「用同一套架构和模式做这个设置页」远好于无上下文。

做完判据：新开一个干净会话，只读 `AGENTS.md` 就能找到要读的节、能跑通测试命令。

## 第 6 步：进入编码循环

之后每个任务打开 `vibe-coding-loop`。不要在一个对话里做整个项目。

## 两条路各不能省什么

软件工程的必须项（M-01 到 M-15）对三档都强制，按 `project-essentials` 的 MANDATORY.md 的档位列执行，这里不重复。下面是各条路自己的架构底线。

即使明天就扔的原型，也必须有：[DEMO.md](DEMO.md) 里的「绝不能省」清单（原型的 7 项 MUST，加上写明是原型、业务规则不写在 UI 里、结束时写回结论）。

长期项目必须有：[LONG.md](LONG.md) 里的「绝不能省」清单（依赖方向由机器检查、core 测试不依赖 UI、入口只装配、不建 utils 垃圾桶、契约先行、门禁失败带改法、豁免要用户明说并记录、文档与代码同 PR、结构化日志加请求 ID 贯穿各层）。

来源和限度写在 [PRINCIPLES.md](PRINCIPLES.md) 末尾。引用时打开它，不在这里复述。

## 交付前自检

- [ ] 用户确认了产品一句话、范围外、走哪条路（没确认时写了「档位未确认，按曳光弹」）
- [ ] 产品闭环 5 问已写进决定记录，然后才跑 G0
- [ ] 输出了 G0 门禁表，本档 MUST 全部是 PASS 或 WAIVED 之后才开始写业务代码
- [ ] 原型的 README 第一行写了「会扔掉」
- [ ] 有依赖允许表和禁止清单，长期项目的硬规则已标机器检查或 review
- [ ] 没有编造未测量的性能数字
- [ ] 写下了出问题怎么定位：日志决定有 ADR（原型至少满足 DEMO.md 的日志底线；清单在 LOGGING.md）
- [ ] 有界面时，画面稿的来源写进了 ADR（默认是 Stitch 的 `code.html`；用户另有决定时写了他的原话）
- [ ] 门口五行警报没有被踩；红线没有写成豁免
- [ ] 若这一步实际用了本 skill：本项目 `SKILL_MAP.md` 有状态、证据和下一步理由。只打开文件不算用过

产品闭环的出处（跨项目的思维模型，打开再引用）：[自动推断必须配手动兜底](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/lessons/07-自动推断必须配手动兜底.md)、[单一事实源优先于双端对齐](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/lessons/08-单一事实源优先于双端对齐.md)、[按 100 条规模与真机物理现实设计](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/lessons/11-按100条规模与真机物理现实设计.md)。
