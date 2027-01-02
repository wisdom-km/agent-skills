---
name: vibe-coding-loop
description: >-
  Use for each coding task an AI agent will implement in a repo that already has
  (or is getting) agent docs: turn the request into a scoped task (goal,
  context, constraints, done-when), plan first if non-trivial, implement inside
  the architecture, verify with real commands, review against the spec, and feed
  repeated mistakes back into docs or checks; before saying a task is done or
  merging, output the gate table and stop if any MUST fails. Also when documents
  are already in place and the next step is to code, or the user says 文档已经有了,
  下一步写代码, 下一步是实现, 开始编码, 开始实现, Vibe Coding, 做一个编码任务, 按任务让 AI 写代码,
  任务循环, 做完了吗, 可以提交了吗, 可以合入了吗, is it done, ready to merge. When a
  bug's cause is still unknown, use debug-with-logs first, then come back here to
  commit and review the fix.
---
# Vibe Coding 任务循环

> **强制门禁**（本 skill 受 `project-essentials` 的 MANDATORY.md 约束）
> 1. 开始前确认档位（原型 / 曳光弹 / 长期）和条件：[D] 存真实用户数据，[P] 别人能访问。档位不明先问；问不了按曳光弹。
> 2. 本 skill 的关口：G1 任务完成门（说「完成」之前）；G2 合入门（合入 main 之前）。到关口输出门禁表，每项只写 PASS（附证据）/ FAIL / WAIVED / N/A。
> 3. 任一 MUST 是 FAIL 就停下，报告「未满足：M-xx」和补法，不说「完成」。豁免只认用户原话，记进 `docs/WAIVERS.md`；红线 R-1 到 R-3 不可豁免。
> 4. 没装 `project-essentials` 时，按项目 `AGENTS.md` 的「强制项」执行；两者都没有，先建立 MUST 清单再继续。

## 门口

步骤和交卷证据留在本文件。怎么用这五条，见 [`docs/five-checks.md`](../../docs/five-checks.md)。右列是要做的事。

### 借口本

| 机器人爱说 | 必须这样回 |
| --- | --- |
| 测试以后再补 | 没有命令和退出码，不许写「做完了」。 |
| 看起来对了 | 贴出命令、退出码和精确提交。口头「全过」不算。 |
| 一次把整个应用做完 | 这一轮只做一个切片。 |
| 审查走个形式就行 | 合入前三个检查员各给一句，并附证据。缺一句就不合入。 |
| 这轮只改了一点代码，架构文档和 README 以后统一再更新 | 新增日志事件、旁路存储、能力边界或截图变化，在合入前必须同步检查文档事实一致性，避免下一场会话读到过时地图。 |

### 警报清单

看见就停，并做右边的事。前三条是红线，全文在 MANDATORY.md。

| 看见 | 停，然后 |
| --- | --- |
| 密钥在仓库或日志里 | 先移出，按泄露处理。这是红线 R-1。 |
| 没有备份，却要对真实用户数据删除、覆盖或改结构 | 只做可逆的部分。这是红线 R-2。 |
| 没有真实命令输出，却要写 PASS 或「做完了」 | 没有证据就写 FAIL。这是红线 R-3。 |
| 一个对话里同时做多个切片 | 这一轮只留一个切片。 |
| 三个检查员缺任何一个的证据 | 不合入。先补上那一句和证据。 |

仓库里已经有（或正在写）给 AI 的文档时，每做一个编码任务就用本 skill。把请求收成有边界的任务，该计划的先计划，在既定架构里实现，用真实命令验证，对照规格审查，并把重复错误写回文档或检查。

**使用地图。** 维护步骤只在 [`NAVIGATION.md`](../../NAVIGATION.md)，这里不重复。

还没有架构分流或文档体系时，先用 `architecture-from-idea` 和 `agent-constraint-docs`。硬规则要机器强制时用 `architecture-guardrails`。具体改仓库的操作交给 `code-changes`。

不要在一个对话里做整个项目。[OpenAI 最佳实践](https://learn.chatgpt.com/guides/best-practices)：一个聊天对应一个连贯的工作单元。

## 开始前先读什么

先读 `AGENTS.md` 的「强制项」一节（档位、[D] / [P]、本档 MUST、全量检查命令、豁免文件），再读路由表，只打开当前任务类型指出的节。不要通读全部规格。

- `AGENTS.md` 不存在：停下来补文档，或明确这是原型并只遵守 README 里的几条禁止。
- `AGENTS.md` 没有「强制项」：先跑 G0（按 `project-essentials` 的 MANDATORY.md 选出本档 MUST），写进 `AGENTS.md`，再开始任务。档位不明先问；问不了按曳光弹。

## 1. 写任务单

四要素（OpenAI 最佳实践），写法像 GitHub Issue：

- **Goal**：做成什么
- **Context**：相关文件、组件、要模仿的现有模块路径、「按模块 X 的方式实现」
- **Constraints**：不要做什么、不要扩大范围、架构禁令。任务碰到新边界（入口、适配器、外部调用）时，写明要加哪些日志（按 ARCH 日志节）
- **Done when**：可观察的验收，以及要跑的命令和预期退出码；加上「G1 门禁表里本档 MUST 全部是 PASS 或 WAIVED」

有 UI 或交互时，说明「修好长什么样」。两种合理方案都说得通时，先由人选定。画面稿是 Stitch 的 `code.html` 时，Done when 还包括 `stitch-ui` 要求的两档截图路径。没有截图就写未核实，不写还原完成。出处：[How OpenAI uses Codex](https://openai.com/business/guides-and-resources/how-openai-uses-codex/)；[Claude Code 最佳实践](https://code.claude.com/docs/en/best-practices)。

做完判据：任务单可以交给一个没读过聊天记录的人（或新会话）接着做。

## 2. 非小任务先计划

小改动（单文件、行为清楚、不跨层）可以直接做。

否则：先让 AI 读相关文件、讲清现状，人纠正后再出计划。[Shipping Sora for Android with Codex](https://openai.com/index/shipping-sora-for-android-with-codex/)：先讲清数据怎么从 API 经 repository、view model 到 UI，再一起写迷你设计（改哪些文件、引入什么状态、逻辑怎么流），然后一步步执行。超长任务把计划存成文件，跨会话复用。

大任务先提交执行计划、审过再写代码。计划必须自包含。模板见 `agent-constraint-docs`。

做完判据：计划里能看出改哪些文件、不改哪些文件、如何验证。

## 3. 一次只做一个功能或一个切片

[长任务 harness](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) 的两个失败模式：想一次做完整个应用，留下半成品；后来的会话看到有进展就宣布完成。

对策：每次只做一个功能；结束时提交并写进度，保持可合入的干净状态。有功能清单时，只把完成项标为通过，不要改清单里的需求正文。

并行多个任务时用独立工作树，不要多人同时改同一文件。

## 4. 在架构里实现

- 新代码模仿已有的代表性功能，而不是另起一套分层。
- 这一轮是把 Stitch 稿搬进界面：先打开 `stitch-ui`，再写视图。类名和层级按那本技能原样搬。没有 Tailwind 的原生 App 走它的翻译分支。
- 这一轮是做应用里的对话助手：先打开 `llm-chat-harness`，再写对话代码。后台常驻仍用 `always-on-agents`。
- 业务规则放 core；UI 只经 seam 调用；新依赖边必须落在允许矩阵里。
- 强制不变量，不微管实现（harness）：在边界校验数据形状，但不为了风格琐事加规则。
- 人已经打好地基时，不要让 agent 在 UI 层塞进本该属于 core 的逻辑（Sora 文：模型缺深层架构判断时会这样做）。
- 新代码跨过边界时加日志：按 ARCH 日志节的字段和级别，带上请求 ID。错误带上下文记一次，不吞掉。core 只用注入的 logger。不记密钥和个人数据。加了新事件就更新 ARCH 事件表。

## 5. 用真实命令验证

给 AI 一条能返回通过 / 失败的检查。要求证据：跑了什么命令、输出是什么。不接受「全部通过」一句话。编造测试或检查结果是红线 R-3，任何情况下都不行。

**验法写在项目已有的权威文件里。** 一般是该项目 `AGENTS.md` 的命令表：怎么启动、关键用户流程、预期结果、证据放在哪。空白表在 `agent-constraint-docs` 的 [templates/AGENTS.md](../agent-constraint-docs/templates/AGENTS.md)。不要为了这一条给每个项目强制新建文件。表写不下时，才在该项目加一页短说明，并在命令表留链接。那一页不会因为路径同名就在每种 agent 里自动执行。

要在某个系统上成立的结论，必须在那个系统上跑。Windows 上的结论要在 Windows 上跑出来。盒子、模拟器或其他系统上的结果不能写成那个系统已通过。没有能用的环境，或这一步还没有批准，就在证据里写明被阻断，门禁状态按 `project-essentials` 的 MANDATORY.md 记 FAIL。不编造一次没有发生的运行。

按风险选端到端、属性测试或新旧对照时，用项目里已经有的工具。短说明在 `project-essentials` 的 [essentials/tests.md](../project-essentials/essentials/tests.md)。不因此新增门禁，也不因此把原型的冒烟从 SHOULD 改成 MUST。

命令表里有全量检查命令（通常是 `scripts/check`）时就跑它，退出码就是 G1 的证据。项目还没有时，从 `architecture-guardrails` 的 `templates/project/` 装上（见它的 `recipes/mandatory-gates.md`）；装好之前，逐条跑命令表里的测试和检查。

能像真实用户一样做端到端检查时就做（例如浏览器），不要只跑单测就标完成（Anthropic 长任务 harness）。

同一提交的全量检查只跑一次；失败只重跑失败项，用来排除偶发失败。重跑不是为了刷到绿。根因还不清楚的不稳定测试留下，另开记录，不删掉换绿。跳过 hook（包括 `git commit --no-verify`）不是通过。同一次检查被挡住两次，仍是 FAIL，不会改成通过。权限或安全上的拒绝写成被阻断，不写绕过步骤。

证据可以引用日志行：贴出带请求 ID 的那几行（去掉密钥和个人数据）。新加了日志时，故意触发一次错误，确认能按请求 ID 找到它。日志本身也是代码，也会写错（addyosmani/agent-skills `observability-and-instrumentation`，MIT，借思路）。

**修 bug 时先读日志，再读代码。** 原因还不清楚时，先按 `debug-with-logs` 定位（复现 → 按请求 ID 读日志 → 根因假设 → 最小修复 → 回归测试），再回到这里提交和审查。日志定位不到问题时，先补上缺的那条日志，再修 bug。补的日志是修复的一部分，同一个 PR 提交，并写回 ARCH 事件表。OpenAI 的团队让 agent 直接查询日志、指标和链路，才能自己验证「启动在 800ms 内完成」这类要求（[Harness Engineering](https://openai.com/index/harness-engineering/)）。

做完判据：PR 或 `docs/evidence/` 里有命令、退出码、精确提交号、环境和证据位置，必要时有去掉授权头的日志。文字说「点过了」或产物文件在，不算真人操作，也不算视觉合格。有界面时核对渲染出来的结果，改完再核对一次。稿来自 Stitch 时，核对清单在 `stitch-ui`，jsdom 单测不算那张清单。这不表示审美已经合格。本 skill 不规定界面方案。

### 冻结与分层验收

冻结提交、未提交差异、构建参数、数据基线、服务类型和实际产物摘要。每份证据绑定这组信息，说明能证明什么。分别标明单元、故障回放、[真实模型](../real-model-evaluation/SKILL.md)、隔离环境、实际设备，按适用性选择；未执行不得代填。更换架构、签名、服务或构建后只能沿用已证明不受影响的证据。

复核者先独立写预期变化和禁止变化，再看实现。盲题不要提前送入调参流程。并行时隔离夹具与工作树，独占同一设备的操作要串行。遇到错卡先查评测器有没有自动点错；保留首个失败、依赖阻塞与修复后的同版复验。授权不含新开代理时依照已有审查机制，不虚构独立性。

## 6. 独立审查

用没看过写作过程的新会话或子代理做审查。对照的是默认分支上已经写明的规则，加上这次被单独批准的需求，再对照 SPEC / PRD：每条相关需求是否实现、列出的边界是否有测试。只报影响正确性的缺口，跳过纯粹风格争论（Claude Code 最佳实践）。格式和 lint 留给 CI。

同一位审查者的后一轮可以沿用自己前一轮的上下文。不要再叠一层新的审查者，也不要为此另建审查系统或强制一份 `REVIEW.md`。结论写进现有门禁表或 PR，并写上审的那个精确提交。HEAD 变了，上一份通过不自动延续：按受影响的项和项目既定要测的项重验，并更新结论。

候选改动若删掉或放宽了会判它失败的检查，这次不能写成通过。规则本身要改，可以单独提出来审；这不是禁止修改规则。机器检查被放宽时，同时看 `architecture-guardrails`：不要为了过门禁而削弱规则原文。

OpenAI 建议用审查工作流，并且可以在离代码近的 `AGENTS.md` 里放代码审查规则。

### 三个检查员（合入前，G2）

合入前三个检查员各写一句，并附证据。缺一句就不合入。这三句不是新的 M 编号。编号仍只在 MANDATORY.md。三句写进 G2 门禁表或 PR。不另建 `REVIEW.md`。

| 检查员 | 要回答 | 证据 |
| --- | --- | --- |
| 做对了吗 | 任务单里的 Done when 是否成立 | 命令、退出码、精确提交 |
| 安全吗 | 密钥、真实用户数据、别人能访问时的基础安全 | 对应 M 编号的证据。碰上红线就停 |
| 房子图还在吗 | 这改动是沿用旧结构，还是新花样？新花样要有理由。调用方向有没有绕圈？所谓变干净，是少了一层，还是把乱搬走了？某一层的规矩有没有漏进公共处？ | 对照 ARCH 依赖允许表，写出文件路径 |

合入前再补一句自检，仍不是新的 M 编号：新增日志事件是否已登记到 `ARCHITECTURE.md` 日志表；新增旁路文件是否已同步接入改名与备份；README 和手册的关键能力描述与截图是否与现行代码矛盾。有一条对不上，先改文档再合入。

做完判据：三句都在，而且每句能对上证据。上面那句自检也在。缺一句时，第 7 步不能把 G2 写成通过。

## 7. 收尾：过门禁（G1，要合入时再过 G2）

这一步是强制的。不过门禁，不说「完成」，不合入。

1. 提交前让 AI 用人话讲这次 diff：改了什么、为什么、可能影响什么；讲不清就不提交（M-07）。
2. 按 `project-essentials` 的 MANDATORY.md，列出本档、本关口要查的编号。G1 一般是 M-01、M-03、M-04、M-05、M-06（原型还有 M-07）；G2 再加 M-07、M-08、M-09、M-12。没有 PR 的项目，G2 的项在提交前随 G1 一起查。要合入时，第 6 步的三个检查员必须已经各有一句和证据；缺一句，G2 不通过。
3. 输出门禁表（空白稿：`project-essentials` 的 `templates/GATE_REPORT.md`）。每项只能是 **PASS（附证据）/ FAIL / WAIVED / N/A**。证据是命令和退出码、精确提交号、环境、文件路径、日志行。没有证据就写 FAIL。被阻断写在证据里，状态仍是 FAIL，不写 WAIVED 或 N/A。
4. 任一 MUST 是 FAIL：结论写「未满足（M-xx）」。**不说「完成」「好了」「可以合入」**，不合入。写出补法，并主动提出去做；补完重跑整张表。
5. SHOULD 是 FAIL：在结论里列出，可以继续。
6. 用户说「这一条先不做」：照抄原话记进 `docs/WAIVERS.md`，表里写 WAIVED 和编号。没有用户原话，不能写 WAIVED。红线 R-1 到 R-3 不能豁免。
7. 全部 MUST 是 PASS 或 WAIVED 后：提交；更新进度文件；把门禁表贴进 PR 描述或 `docs/evidence/`；保持主干或功能分支可合入。

限度：这张表靠 agent 自觉。真正拦得住的是 CI 必需检查、分支保护和 hook（`architecture-guardrails`）。

## 8. 把重复错误写回去

同一错误犯两次 → 复盘 → 更新 `AGENTS.md` 或对应规格。文档仍然管不住 → 打开 `architecture-guardrails`，升级为 lint、测试或 hook。

日志没能定位的缺陷，复盘里写「缺了哪条日志」，补进 ARCH 事件表。审查意见、重构、用户发现的缺陷，同样回写成文档或工具（harness：「文档不够时，把规则升级成代码」）。

可定期做小清理：扫偏离已写原则的代码，开小重构，而不是攒成大爆炸。

## 给无人值守任务的五问

来自 Claude Code 最佳实践，开始长时间跑之前必须能回答：

1. 知道「完成」长什么样吗？
2. 能自检吗？
3. 能碰什么？
4. 什么让它停（轮数、预算、范围）？
5. 结果去哪、谁签字？

## 交付前自检

- [ ] 任务有 Goal / Context / Constraints / Done when
- [ ] 非小任务有自包含计划
- [ ] 有命令与退出码，没有口头「全过」；验法在该项目已有命令表（或表里链接的短说明）里
- [ ] 这一轮搬了 Stitch 稿时，证据里有 1440×900 和 390×844 的截图路径，或写明未核实
- [ ] 每个 PASS 能对上当前精确提交；被阻断和未核实没有写成通过或豁免
- [ ] 审查结论写了精确提交；没有靠放宽这次的检查来通过
- [ ] 没有一次做多个切片
- [ ] 重复错误已写回文档或检查
- [ ] 新边界有日志、带请求 ID；修 bug 时先读了日志，缺的日志已补上
- [ ] 输出了 G1 门禁表（要合入时还有 G2）；每个 PASS 都有证据；有 MUST 是 FAIL 时没有说「完成」
- [ ] 要合入时，三个检查员各有一句和证据
- [ ] 门口五行警报没有被踩；红线没有写成豁免
- [ ] 每个 WAIVED 都在 `docs/WAIVERS.md` 里有用户原话
- [ ] 若这一步实际用了本 skill：本项目 `SKILL_MAP.md` 有状态、证据和下一步理由。只打开文件不算用过
