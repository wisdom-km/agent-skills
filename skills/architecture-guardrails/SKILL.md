---
name: architecture-guardrails
description: >-
  Use when an architecture rule must hold without exceptions (dependency
  direction, UI must not import core internals, file size caps, no secrets,
  generated files untouched) and should be enforced by a linter, structural
  test, CI gate, or agent hook instead of prose. Also when rules are already
  written and the next step is machine enforcement, or the user says 下一步做门禁,
  下一步做机器检查, 把规则变成 CI, 把规则变成 lint, 架构护栏, 强制依赖方向, 不能有例外的规则, or to turn a rule into
  a hook. Also when logging rules (no bare print in core, no empty catch, no
  secrets in logs, structured logging) should become checks, or the user says
  日志规则做成检查, 禁止空 catch, 日志不记密钥. Also when the project needs
  scripts/check, a pre-commit config, a CI workflow, branch protection with a
  required check, or an agent Stop hook, or the user says 装门禁, 接 CI, 分支保护,
  pre-commit, Stop hook.
---
# 架构护栏

> **强制门禁**（本 skill 受 `project-essentials` 的 MANDATORY.md 约束）
> 1. 开始前确认档位（原型 / 曳光弹 / 长期）和条件：[D] 存真实用户数据，[P] 别人能访问。档位不明先问；问不了按曳光弹。
> 2. 本 skill 的关口：G2 合入门。本 skill 做的检查是 M-03、M-04、M-06、M-08、M-09 的机器证据；没接进 CI 的检查不算「已强制」。到关口输出门禁表，每项只写 PASS（附证据）/ FAIL / WAIVED / N/A。
> 3. 任一 MUST 是 FAIL 就停下，报告「未满足：M-xx」和补法，不说「完成」。豁免只认用户原话，记进 `docs/WAIVERS.md`；红线 R-1 到 R-3 不可豁免。
> 4. 没装 `project-essentials` 时，按项目 `AGENTS.md` 的「强制项」执行；两者都没有，先建立 MUST 清单再继续。

## 门口

步骤和交卷证据留在本文件。怎么用这五条，见 [`docs/five-checks.md`](../../docs/five-checks.md)。右列是要做的事。配方和可拷贝文件在 `recipes/`、`templates/project/`，用到再打开。

### 借口本

| 机器人爱说 | 必须这样回 |
| --- | --- |
| 文档里写过了，不必再做成检查 | 不能有例外的规则，要有非 0 退出的检查，或标明还没落地。 |
| CI 全绿就等于已经在拦 | 没接进 CI 的检查，门禁表不写「已强制」。 |
| 为了过门禁把规则放宽 | 规则要改就单独提议。这一次不靠放宽来通过。 |

### 警报清单

看见就停，并做右边的事。前三条是红线，全文在 MANDATORY.md。

| 看见 | 停，然后 |
| --- | --- |
| 密钥在仓库或日志里 | 先移出，按泄露处理。这是红线 R-1。 |
| 没有备份，却要对真实用户数据删除、覆盖或改结构 | 只做可逆的部分。这是红线 R-2。 |
| 没有真实命令输出，却要写 PASS 或「做完了」 | 没有证据就写 FAIL。这是红线 R-3。 |
| 检查还没接入，却写成「已强制」 | 未落地就写未落地。 |
| 为了变绿而删掉或放宽这次的检查 | 单独提议改规则。这一次保持 FAIL。 |

当某条架构规则必须没有例外、应该由 linter、结构测试、CI 门禁或 agent hook 强制，而不是只写在文档里时，使用本 skill。典型对象：依赖方向、UI 不得引用 core 内部、文件大小上限、密钥不入库、生成文件不可手改。

**使用地图。** 维护步骤只在 [`NAVIGATION.md`](../../NAVIGATION.md)，这里不重复。

先有规则正文（通常在 `ARCHITECTURE.md` / `RULES.md`），再做本 skill。文档怎么写见 `agent-constraint-docs`。编码任务循环见 `vibe-coding-loop`。

## 哪类规则必须进机器

把指令分成两类（[Claude Code 最佳实践](https://code.claude.com/docs/en/best-practices)）：

- **非确定性**：提示、`AGENTS.md`、skill。模型会决定听不听。适合偏好和判断。
- **确定性**：hook、deny 规则、CI、lint、结构测试。环境每次都执行。适合不能有例外的不变量。

判断：如果你已经在文档里把某行加粗、复述、强调过，它还是被忽略，就把这行变成检查。反过来，只是风格偏好的 hook 应删掉。强制集合要小；规则多到变成爱好清单时，大多不该进门禁。

[Harness Engineering](https://openai.com/index/harness-engineering/)：强制不变量，不微管实现；文档不够时，把规则升级成代码。自定义检查的**报错信息要写成给 agent 的修复指令**，并指向规格位置。

没有检测违规的机制时，分层会在几年后被重新填满业务逻辑（Cockburn；以及「像推石头上山」的依赖规则执行问题）。

## 工作步骤

1. 从 ARCH / RULES 收集硬规则，列出表：编号 | 规则 | 现有怎么拦 | 缺口。
2. 每条缺口选一种最小强制手段（见下）。不要一上来上重型框架。
3. 把检查接到一条本地命令和 CI。默认用模板里的 `scripts/check`：新检查加进它的 `LINT_CMD` / `LOG_CHECK_CMD`，或直接加一段。命令写进 `AGENTS.md` 命令表。
4. 建立「门禁改法」说明：每个门禁 ID → 问题、怎么改、规格位置。检查失败时把这段输出给 agent。
5. 豁免只能由用户明确说出，记进 `docs/WAIVERS.md` 并写到期日；长期项目另写 ADR。过期后检查重新失败。红线（密钥进仓库等，见 MANDATORY.md R-1 到 R-3）不能豁免。
6. 用一个故意违规的最小样例，证明门禁真的会拒绝。样例不要留在主干，可放在会失败的分支或文档里的复现步骤。
7. 在禁止清单的「怎么拦」列填上门禁编号。未落地的必须写「未落地」，不能因「CI 全绿」被理解成已经在拦。

做完判据：故意违规会被对应命令以非 0 退出码拒绝；报错里有改法；`AGENTS.md` 能找到这条命令。

### 把写入边界变成可失败的测试

- 对持久副作用列出唯一命令入口，限制界面、解析器和后台任务绕过它。授权、对象版本、约束检查和写入同属一个原子决定。用两个并发请求和进程重建验证唯一结果；另测相似但独立的新事件。
- 涉及数量、币种或单位时先定义精度、上限、换算来源及尾差归属。独立计算原单位和汇总值，测极值、部分退回和最后一次抵消。总数相等仍须逐对象核对。
- 数据空间与服务类型是两条轴。分别列库、附件、缓存、导入导出、密钥、定时任务和在途回调的归属；明确允许共享项。用两个合成空间测切出再切回、重置和恢复。让旧请求最后返回，断言不能写入或展示旧结果。真实模型评测也只连接获准的合成环境。
- 对已经发出的外部副作用不能承诺事务回滚。断点前后分别验证回执、补偿和未知状态。

## 强制手段（由轻到重）

按项目语言选择，不要把工具名写死成唯一方案。

哪一档必须接哪些机器检查（例如曳光弹起 CI 是 MUST、长期要分支保护），见 `project-essentials` 的 MANDATORY.md（M-01、M-03、M-08、M-09 和第 9 节）。现成模板已提供：[templates/project/](templates/project/) 里有一条命令跑全部机器检查的 `scripts/check`（另有 PowerShell 版）、`.pre-commit-config.yaml`、GitHub Actions `ci.yml`、三种 agent 的 Stop hook 和 Cursor 的 Always Apply 规则。怎么装、每项检查对应哪个 M 编号、怎么开分支保护、各 agent hook 能拦到什么程度，见 [recipes/mandatory-gates.md](recipes/mandatory-gates.md)。

- **依赖方向 / 分层**：模块边界 linter 或结构测试。例如 JS/TS 的 dependency-cruiser、Python 的 import-linter、Java 的 ArchUnit。规则写成「谁不能 import 谁」，与 ARCH 的依赖允许表一一对应。见 [recipes/dependency-boundaries.md](recipes/dependency-boundaries.md)。
- **文件或函数大小**：仓库内脚本，按扩展名设建议上限和硬上限。见 [recipes/file-size.md](recipes/file-size.md)。
- **运行日志**：core 禁用裸 print / console.log；core 禁止 import 具体日志库；禁止空 catch；扫描日志调用里的密钥字段；禁止字符串拼接写日志。哪些能机器查、哪些只能 review，见 [recipes/logging.md](recipes/logging.md)。[Harness Engineering](https://openai.com/index/harness-engineering/) 写明他们用自定义 lint 静态强制结构化日志。
- **密钥与危险路径**：gitignore、密钥扫描、agent 的 deny / PreToolUse（例如拒绝读 `.env`、拒绝改迁移目录）。新手版做法和「密钥已泄露怎么办」见 `project-essentials` 的 `essentials/config-and-secrets.md`、`essentials/data-safety.md`。
- **生成文件**：对生成目录做只读检查或格式化后的 diff 门禁。
- **格式**：PostToolUse 或 CI 里自动格式化，不要靠文档强调空格。
- **测试契约**：core 测试套件禁止引用 UI 或网络库；每个端口的内存实现与真实实现跑同一组契约测试。
- **文档新鲜度**：检查规格链接、状态行、目录路径是否还存在（doc gardening）。可选外部工具只作参考，引入前要审计。
- **agent 文档本身**：可选 linter 检查 `AGENTS.md` / skill 是否过期或自相矛盾；未审计前不要当必装项。

## Hook 与 CI

- Hook 适合「每次工具调用都要发生」的事（自动格式化、拦住读密钥）。CI 适合可重复的仓库不变量。
- 给 hook 的强制集合保持很小。
- 失败输出必须可执行：缺了哪个文件、应改成什么样、规格在哪一节。
- 同一提交的全量门禁只跑一次。

## 不要做的

- 不要用门禁规定用哪个无关紧要的库，或执行风格偏好。
- 不要照搬「门禁越少越好、agent 自己合入」。那是高吞吐团队的取舍，原文写明在低吞吐环境里不负责任。
- 不要在检查还没接入 CI 时，把规格写成「已经强制」。
- 不要为了过门禁而削弱规则原文，也不要靠删掉或放宽会失败的检查来宣布通过。规则要改，就单独提议并审查，再走规格变更；长期项目写 ADR。这不是禁止修改规则。审查步骤见 `vibe-coding-loop` 第 6 步。

## 交付前自检

- [ ] 每条硬规则要么有非 0 退出的检查，要么明确标 review
- [ ] 报错里有改法，并指向规格
- [ ] 至少做过一次故意违规被拒
- [ ] 豁免带到期日，记在 `docs/WAIVERS.md`（长期另有 ADR）
- [ ] 每个检查都标了对应的 M 编号；还没接进 CI 的，门禁表里不写成「已强制」
- [ ] 日志规则里能机器查的已接门禁，其余标了 review
- [ ] 项目里有 `scripts/check`，本档要求的 pre-commit / CI / 分支保护已接上（见 recipes/mandatory-gates.md），故意违规验证的命令和退出码已贴进门禁表
- [ ] 门口五行警报没有被踩；红线没有写成豁免
- [ ] 若这一步实际用了本 skill：本项目 `SKILL_MAP.md` 有状态、证据和下一步理由。只打开文件不算用过
