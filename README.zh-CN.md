# WKM Agent Skills

[English](README.md) | 简体中文

一套给编程 agent 用的通用工程技能。装一次，之后只管说需求。agent 会自己选流程，按风险决定检查的轻重，在真实运行的程序里验证结果，并告诉你哪些验证过、哪些没有。

支持 Claude Code、Codex、Grok Build，以及其他支持 Agent Skills 的工具。

## 工作原理

![WKM Agent Skills 工作原理：你用日常语言提需求，agent 依次听懂需求、判断风险、选择做法、小步实现、实际验证并审查，最后如实汇报。三条红线贯穿每一步。](docs/assets/how-it-works.zh-CN.svg)

三条[红线](skills/project-essentials/MANDATORY.md)在每一步都适用：不泄露密钥，没有备份不对真实数据做不可逆操作，不编造结果。图中是开发和修复类任务的典型流程；只提问、讨论或单独做代码审查时，agent 只查看、不修改。如果在你的环境里没有自动启用，见[自动启用](#自动启用)。

## 安装

**Claude Code**

```sh
/plugin install wkm-agent-skills --marketplace wisdom-km/agent-skills
```

**Codex**

```sh
codex plugin marketplace add wisdom-km/agent-skills
codex plugin add wkm-agent-skills@wisdom-km
```

**Grok Build**

```sh
grok plugin install wisdom-km/agent-skills --trust
```

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add wisdom-km/agent-skills
copilot plugin install wkm-agent-skills@wisdom-km
```

**Antigravity**

```sh
agy plugin install https://github.com/wisdom-km/agent-skills
```

**其他工具**

```sh
npx skills add wisdom-km/agent-skills
```

建议全部安装，自动路由才能用上所有能力。同一个工具只用一种安装方式，避免重复。

### 自动启用

插件带一个会话启动 hook，只输出一句提醒，让 agent 先读 `skill-orchestrator`。它不依赖任何运行时，不读项目文件，也不向外发送数据。Codex 需要你先在 `/hooks` 里信任插件 hook。设置环境变量 `WKM_SKILLS_NO_HOOK=1` 可以关闭它。

如果你的安装方式不支持 hook，而 agent 又没有主动使用技能，把下面这句加进用户级指令：

```text
For any software task, load the `skill-orchestrator` skill first and follow it.
```

## 使用

像平常一样提需求，中文就行。技能正文是英文，agent 会用你的语言回答。

- “我想给店里做个记库存的应用。”
- “从周二开始结账偶尔失败，修一下。”
- “安装包有 300 MB，帮我弄小一点。”

你不需要挑技能。agent 还会自动适应你：你写得专业，它就简洁直接；你不熟悉编程，它会多引导、少用术语。随时可以说“简洁点”或“一步步带我做”。

## 包含什么

| 技能 | 层级 | 用途 |
| --- | --- | --- |
| [`skill-orchestrator`](skills/skill-orchestrator/SKILL.md) | 入口 | 入口：判断任务和风险，自动选择流程 |
| [`architecture-from-idea`](skills/architecture-from-idea/SKILL.md) | 核心 | 从想法出发，选档位、技术栈和架构 |
| [`agent-constraint-docs`](skills/agent-constraint-docs/SKILL.md) | 核心 | 编写精简的 AGENTS.md、规格和决策记录 |
| [`vibe-coding-loop`](skills/vibe-coding-loop/SKILL.md) | 核心 | 实现功能：计划、编码、验证、提交 |
| [`project-essentials`](skills/project-essentials/SKILL.md) | 核心 | 工程基础项、门禁、豁免和发布检查 |
| [`architecture-guardrails`](skills/architecture-guardrails/SKILL.md) | 核心 | 把规则变成类型约束、lint、CI、hook 和预算 |
| [`debug-with-logs`](skills/debug-with-logs/SKILL.md) | 核心 | 通用排障方法和日志规范 |
| [`runtime-verification`](skills/runtime-verification/SKILL.md) | 核心 | 为项目生成并运行真实验证流程 |
| [`independent-code-review`](skills/independent-code-review/SKILL.md) | 核心 | 独立代码审查 |
| [`optimize-speed-and-size`](skills/optimize-speed-and-size/SKILL.md) | 核心 | 用实测数据优化速度、安装包和导出体积 |
| [`llm-chat-harness`](skills/llm-chat-harness/SKILL.md) | 专项 | 开发由大模型驱动的功能 |
| [`ai-action-safety`](skills/ai-action-safety/SKILL.md) | 专项 | 让模型安全地修改业务状态 |
| [`real-model-evaluation`](skills/real-model-evaluation/SKILL.md) | 专项 | 评测真实模型的表现 |
| [`always-on-agents`](skills/always-on-agents/SKILL.md) | 专项 | 无人值守、按事件或定时运行的 agent |
| [`data-recovery-drill`](skills/data-recovery-drill/SKILL.md) | 专项 | 演练数据损坏、中断和迁移后的恢复 |
| [`stitch-ui`](skills/stitch-ui/SKILL.md) | 专项 | 按 Google Stitch 设计稿实现界面（按需） |

另外还有接手旧代码、重构与迁移、接口与数据设计、界面质量、并行协作和发布等任务手册，以及常见陷阱索引和各平台要点。详见 [NAVIGATION.md](NAVIGATION.md)。

## 它怎么做事

- **流程跟着风险走。** 改一句文案只跑一项检查、留一行记录；改数据库结构要过完整门禁和独立审查。
- **少打扰。** 先给方案，只问会改变结果的问题。花钱、发布和不可逆操作之前一定会问你。
- **三条红线：** 不泄露密钥；没有备份不对真实数据做不可逆操作；不编造结果。详见 [MANDATORY.md](skills/project-essentials/MANDATORY.md)。
- **默认不往你的仓库里放东西。** 需要锁定版本的团队可以用[项目同步](skills/skill-orchestrator/references/sync.md)。

## 局限

技能能让表现更稳定，但无法保证任何模型都达到专家水平。各工具对 hook 和子代理的支持不同，缺少时会[降级处理](skills/skill-orchestrator/references/hosts.md)。`stitch-ui` 保持原样，正文以中文为主。

## 维护

见 [AGENTS.md](AGENTS.md)、[编写指南](docs/authoring.md)、[评测](evals/README.md)和[参考来源](docs/sources.md)。MIT 许可。
