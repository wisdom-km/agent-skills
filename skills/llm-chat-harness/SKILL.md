---
name: llm-chat-harness
description: >-
  Use when embedding an interactive AI chat assistant inside a mobile, web, or
  desktop app, where the user talks to it face to face. Covers routing,
  context injection, streaming, reply layout, and chat state. Workflows before
  agents: a local instant path for plain acknowledgements, facts computed in
  code, finish_reason before an empty body is treated as failure, and a client
  layout engine instead of fill-in templates. Also when replies are slow, cut
  off, or badly formatted, or the user says 应用内嵌AI助手, 给软件加AI对话,
  AI回答太慢, AI回答截断, AI回复排版, 思考烧空正文, llm chat harness,
  in-app assistant, chat UX.
---
# 应用内嵌对话助手

> **强制门禁**（本 skill 受 `project-essentials` 的 MANDATORY.md 约束）
> 1. 开始前确认档位（原型 / 曳光弹 / 长期）和条件：[D] 存真实用户数据，[P] 别人能访问。档位不明先问；问不了按曳光弹。
> 2. 本 skill 的关口：G0 开工门（第 2 步把路由、上下文和日志边界写进决定记录之后、写对话功能代码之前）。到关口输出门禁表，每项只写 PASS（附证据）/ FAIL / WAIVED / N/A。
> 3. 任一 MUST 是 FAIL 就停下，报告「未满足：M-xx」和补法，不说「完成」。豁免只认用户原话，记进 `docs/WAIVERS.md`；红线 R-1 到 R-3 不可豁免。
> 4. 没装 `project-essentials` 时，按项目 `AGENTS.md` 的「强制项」执行；两者都没有，先建立 MUST 清单再继续。

## 门口

步骤和交卷证据留在本文件。提示词骨架在 [references/prompt-blueprint.md](references/prompt-blueprint.md)，用到再打开。怎么用这五条，见 [`docs/five-checks.md`](../../docs/five-checks.md)。右列是要做的事。

### 借口本

| 机器人爱说 | 必须这样回 |
| --- | --- |
| 把整库和规则直接塞进一条 user prompt 让模型自己算 | 确定性统计、分类、时间分组全由代码从单一事实源预计算；规则放静态 system 吃前缀缓存，动态数据用 XML 放 user。 |
| 用户回「好」「谢谢」也发给推理模型顺手答一下 | 零意图纯确认与确定性命令走 0ms 本地快通道，能用流程就不叫代理。 |
| 用几句填空模板逼模型按固定格式说话 | 客户端先做好通用排版渲染（Bold 700、标题、逐行列表、有序列表、提示条），提示词给通用自适应排版原则和多项 Few-Shot。 |
| 正文返回空或半截 JSON 就直接报错或把思考永久关掉 | 流式先捕 `finish_reason` 再判空 delta；思考烧空只对这一问单次关思考重试，不永久拉黑模型；半截结构化输出只展正文、绝不执行半截动作、脏历史不回传。 |

### 警报清单

看见就停，并做右边的事。前三条是红线，全文在 MANDATORY.md。

| 看见 | 停，然后 |
| --- | --- |
| 密钥在仓库或日志里 | 先移出，按泄露处理。这是红线 R-1。提示词、正文、思维链都不进日志。 |
| 没有备份，却要对真实用户数据删除、覆盖或改结构 | 只做可逆的部分。这是红线 R-2。模型输出不能直接改真实数据。 |
| 没有真实命令输出，却要写 PASS 或「做完了」 | 没有证据就写 FAIL。这是红线 R-3。 |
| 确认词或确定性统计还要发给推理模型 | 先做第 1 步和第 2 步。能本地做完的不发网络。 |
| 半截输出被拿去执行，或思考被永久关掉 | 只展示已读出的正文。只对这一问单次重试。脏历史不回传。 |

要在移动、Web 或桌面软件里做人面对面的对话助手时使用本 skill。它和 `always-on-agents` 成对：那一本管被事件或定时器叫醒、用户不在场的常驻 agent；这一本管用户就在屏幕前、一句一句问的助手。

**使用地图。** 维护步骤只在 [`NAVIGATION.md`](../../NAVIGATION.md)，这里不重复。

下面三种不用本 skill：

- 用户不在场、靠事件或定时器叫醒：打开 `always-on-agents`。
- 只是选一家模型或接一个补全接口，没有对话界面：本 skill 不选模型，也不写厂商名。
- 编程助手自己的技能路由：那是技能库的抢答测验，不是应用里的对话框。

配套 skill：
- 还没定档位和整体架构：先用 `architecture-from-idea`。产品闭环 5 问里的单一事实源，就是第 2 步要调用的那份函数。
- 设计写进决定记录之后，写成给 AI 的文档：`agent-constraint-docs`。
- 每一段实现、验证和合入：`vibe-coding-loop`，一个步骤一个任务。
- 密钥不进提示词、不进日志：`architecture-guardrails`。
- 跑起来答非所问或超时：`debug-with-logs`，按请求 ID 查耗时和 `finish_reason`，不查正文。

不要在本 skill 里写死模型名、推理档位或某家云服务。

## 第 1 步：路由分级

先分三类，写进决定记录。能用流程就不叫代理。

| 类别 | 怎么走 | 耗时 |
| --- | --- | --- |
| 零意图纯确认，以及确定性命令 | 本地快通道。整句相等才算命中 | 设计上 0ms，不发网络 |
| 要数字、分类、时间分组 | 代码先算完，再决定要不要叫模型 | 计算在本地 |
| 要读内容、组织人话 | 才进推理模型 | 记下预算 |

快通道用严格全句匹配，不用「包含」。包含会把真问题拦进本地回复。确认词表由人写定，不让模型自己判断这一句算不算确认。

做完判据：三类都有一句例子；确认词表里的句子发不出去。

## 第 2 步：单一事实源上下文注入

确定性统计、分类、时间分组全部由代码从核心层那一份函数预计算。界面、筛选和这里的摘要调用同一份。模型不重算，也不另写一套口径。

- 规则放静态 `system`，好让前缀缓存命中。静态段里不放会变的记录。
- 动态数据放 `user`，用 XML 包住：预计算事实、当前屏幕、干净历史、用户这一句。
- 不把整库塞进一条 user prompt。

骨架在 [references/prompt-blueprint.md](references/prompt-blueprint.md)。换项目时只替换尖括号里的说明，不把某份业务数据写进本技能。

做完判据：决定记录里写了那份核心函数的模块路径；`system` 里没有本轮才会变的记录。然后跑 **G0 开工门**。任一 MUST 是 FAIL，不写对话功能代码。

## 第 3 步：流式容错与截断防御

1. 先定 token 预算，写进决定记录。
2. 流式先捕获 `finish_reason`，再判断正文 delta 是不是空。
3. 正文空，且结束原因是思考占满了预算：只对这一问关掉思考，重试一次。不把这个模型永久拉黑，也不因此改掉别的问题的设置。
4. 结构化输出只回来半截：解包，只展示已经能读的正文。绝不执行半截里的写动作。
5. 失败、半截、空正文不放回下一轮历史。

做完判据：空正文、思考烧空、半截 JSON 三种都有一条测试或一次演练记录。演练里没有写动作发生。

## 第 4 步：通用可读性排版引擎

客户端先能渲染这些，再写提示词：真粗体 Bold（700）、标题、逐行无序列表、有序列表、提示条、分隔线。中文强调不用 SemiBold（600）。

提示词给通用的自适应原则，再给多项 Few-Shot，示范「短的用段落、并列用逐行列表、步骤用有序、提醒用提示条」。不用几句填空模板逼每一句都长一样。

防刷屏：一次回复默认不把全部记录摊成卡片墙。要展开时由用户再要，或只给计数加少数几条。

做完判据：上面六种排版在客户端各有一处渲染；Few-Shot 在 `prompt-blueprint.md` 或项目自己的提示词文件里，不在填空模板里。

## 第 5 步：聊天交互与状态卫生

- 草稿、未发送的输入跨页留存，不随这一页销毁丢掉。
- 移动端：发送时收起软键盘并清掉焦点；桌面 / Web 端发送后保留输入框焦点，方便连续输入。
- 移动端：程序把列表滚到底，不能因此把键盘收掉；只有手指真的在拖，才随手势收键盘。
- 日志每个请求一行：耗时、输入字数、输出字数、`finish_reason`。不记正文，不记思维链，不记密钥和提示词。这条并进 ARCH 日志表。保留天数和单日体积上限仍按 `project-essentials` 的 `essentials/errors.md`。

做完判据：离开对话页再回来，草稿还在；程序滚底之后键盘还在（移动端；若这一步本来不该收）；日志样例里没有正文。

## 第 6 步：交接

1. 用 `agent-constraint-docs`：把路由表、核心函数路径、token 预算、日志字段写进 ARCHITECTURE；提示词文件的位置写进同一节。
2. 用 `vibe-coding-loop` 实现。推荐顺序：快通道 → 预计算摘要 → 流式和截断 → 排版 → 草稿与键盘。
3. 「半截输出不能执行写动作」「日志不出现正文」能写成测试的，交给 `architecture-guardrails`。

出处：[应用内嵌 AI 助手的 Harness 原则](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/lessons/10-应用内嵌AI助手的Harness原则.md)。本技能是跨项目的步骤，不是那篇笔记的复述。

## 交付前自检

- [ ] 确认词走本地全句匹配，不发网络
- [ ] 统计、分类、时间分组来自核心层同一份函数，不在提示词里重算
- [ ] 静态 `system` 与动态 XML `user` 分开；`system` 里没有本轮数据
- [ ] 先看 `finish_reason`；思考烧空只单次重试；半截输出只展示、不执行；脏历史不回传
- [ ] 客户端能渲染粗体、标题、两种列表、提示条、分隔线
- [ ] 草稿跨页还在；程序滚底不收键盘（移动端）
- [ ] 日志只有耗时、字数、`finish_reason`
- [ ] 输出了 G0 门禁表；有 MUST 是 FAIL 时没有开始写对话功能代码
- [ ] 门口五行警报没有被踩；红线没有写成豁免
- [ ] 若这一步实际用了本 skill：本项目 `SKILL_MAP.md` 有状态、证据和下一步理由。只打开文件不算用过
