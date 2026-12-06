# stitch-ui

Use this skill when a screen was designed in Google Stitch and the agent is implementing or updating it from a local `code.html`. The file can come from a manual export at https://stitch.google.com/ or from Stitch MCP (`download_file` on MCP v1, `file_get` on MCP v2). Copy the HTML structure and Tailwind class names as-is, compile Tailwind at build time, and compare browser screenshots with the export.

On a `DESIGN_V2` canvas project, a screen that is already a `node_` canvas node can be downloaded. A UUID returned by `generate_screen_from_text` is not on the canvas until Stitch mounts it; `download_file` does not see that handle. That limit was checked in Antigravity on 2026-12-06. The official v2 path lists the canvas after generation and then reads the file.

Client setup for Cursor, Codex, Claude Code, Grok Build, Antigravity, and Gemini CLI is [mcp-setup.md](mcp-setup.md). The Chinese copy is [mcp-setup.zh-CN.md](mcp-setup.zh-CN.md).

The agent definition is `SKILL.md`. The top of `SKILL.md` has the excuse table and five stop lines. Usage: `../../docs/five-checks.md`.

This skill does not choose the product architecture, and it does not invent a layout when there is no `code.html`.
