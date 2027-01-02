# Hosts and fallbacks

Skills describe capabilities. Use whatever your host provides; consult its docs when a name below has moved.

| Capability | Claude Code | Codex | Grok Build | Antigravity / Gemini CLI | Copilot |
| --- | --- | --- | --- | --- | --- |
| Load a skill | Skill tool | Read its SKILL.md | Skill invocation or read SKILL.md | Activate skill or read SKILL.md | Read SKILL.md |
| Independent context | Subagent | `spawn_agent` with fresh context, if enabled | Subagent | Subagent, if available | Subagent, if available |
| Project instructions | `CLAUDE.md` | `AGENTS.md` | `AGENTS.md` | `GEMINI.md` or `AGENTS.md` | `AGENTS.md`, `.github/copilot-instructions.md` |
| User instructions | `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.md` | `~/.grok/AGENTS.md` or `~/.grok/rules/` | `~/.gemini/GEMINI.md` | Personal instructions |
| Project skills | `.claude/skills/` | `.agents/skills/` | `.grok/skills/`, `.agents/skills/` | Per host docs | `.github/skills/`, `.agents/skills/` |

Plugin installs may namespace skills (`wkm-agent-skills:debug-with-logs`). A bare skill name in backticks means: load that skill the way your host does, or read `../<name>/SKILL.md` next to the current skill's folder.

## Fallbacks

| Missing | Do this instead |
| --- | --- |
| Subagents | Review in a separate pass after the work is committed: reread only the diff and the spec, as if someone else wrote it. For high risk, ask the user to start a fresh session or have a human review. Say the review was not independent. |
| Hooks | Rely on the project's check command and CI. Run the check yourself before finishing. |
| Parallel agents or worktrees | Work sequentially in dependency order. |
| Shell access | Provide the exact commands and mark results BLOCKED. |
| Browser or device | Run the closest available check and state plainly which environment was not verified. |
| Persistent memory | Put durable notes in the repository, if the user agrees. |
| Question UI | Ask in plain text with numbered options. |
