# 接入 Google Stitch MCP

[English](mcp-setup.md) | **简体中文**

Google Stitch 提供一台远程 MCP 服务。Cursor、Codex、Claude Code、Grok Build、Antigravity、Gemini CLI 都可以接它。

这一页只写接入。接上之后，助手按 [SKILL.md](SKILL.md) 第 0 步把 `code.html` 存到本机，再原样搬进界面。各客户端的配置块不在第 0 步里再写一遍。

## 大家相同的部分

- 地址：`https://stitch.googleapis.com/mcp`
- 请求头名：`X-Goog-Api-Key`
- 在 Google Stitch 里打开 Settings，再到 API Keys 创建密钥。官方说明：[Stitch via MCP](https://stitch.withgoogle.com/docs/mcp/setup/)。
- 密钥放在环境变量 `STITCH_API_KEY`，或该客户端自己的本机配置里。项目仓库、提示词、日志都不是放密钥的地方。这是 [`MANDATORY.md`](../project-essentials/MANDATORY.md) 的红线 R-1。
- 官方页另外写了 OAuth：`Authorization: Bearer` 再加上 `X-Goog-User-Project`。下面的配置用 API key。
- 配置保存后新开一个对话。进行中的对话不会带上刚加上的服务器。
- 本仓库没有用真实密钥从 Cursor、Codex、Claude Code、Grok Build 连通过。每一节都标明配置出自哪一页。

## Cursor

官方接入页写了这台服务器。用环境变量的写法来自 [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)。

所有项目用 `~/.cursor/mcp.json`。只给一个项目用，写在该项目的 `.cursor/mcp.json`。环境变量这种写法可以提交进仓库。

```json
{
  "mcpServers": {
    "stitch": {
      "url": "https://stitch.googleapis.com/mcp",
      "headers": {
        "X-Goog-Api-Key": "${env:STITCH_API_KEY}"
      }
    }
  }
}
```

重新加载 MCP，新开对话，问当前有哪些 Stitch 工具。

## Codex

[stitch-skills](https://github.com/google-labs-code/stitch-skills) 用同一个地址写了 Codex。该仓库说明它不是 Google 官方支持产品。

在启动 Codex 的 shell 里导出 `STITCH_API_KEY`。把下面这段加进 `~/.codex/config.toml`。`env_http_headers` 下面的值是变量名。

```toml
[mcp_servers.stitch]
url = "https://stitch.googleapis.com/mcp"

[mcp_servers.stitch.env_http_headers]
X-Goog-Api-Key = "STITCH_API_KEY"
```

如果改用明文密钥，写在同一份本机文件的 `[mcp_servers.stitch.http_headers]` 下。重启 Codex，再新开对话。

## Claude Code

官方接入页和 stitch-skills 都用 `claude mcp add`。在终端里换掉占位符。`--scope user` 把服务器记在用户配置里，不进项目仓库。

```bash
claude mcp add --transport http stitch https://stitch.googleapis.com/mcp --header "X-Goog-Api-Key: YOUR_STITCH_API_KEY" --scope user
```

Windows 的 PowerShell 写成一行。用 `claude mcp list` 核对，然后新开对话。

## Grok Build

Stitch 已公布的客户端名单里没有 Grok Build。Grok Build 自己的说明支持远程 HTTP MCP 和自定义请求头（`grok mcp add --transport http`，以及 `~/.grok/config.toml` 里的 `headers`）。下面用的是这套机制，地址仍是 Stitch 的。这里没有用真实密钥再试一次。

Grok Build 是 `grok` 这条命令。它和 Groq 不是同一个产品。

Grok 在读配置时展开 `${STITCH_API_KEY}`：

```toml
[mcp_servers.stitch]
url = "https://stitch.googleapis.com/mcp"
headers = { "X-Goog-Api-Key" = "${STITCH_API_KEY}" }
```

也可以从 shell 添加。PowerShell 里用单引号，把 `${STITCH_API_KEY}` 留给 Grok 展开：

```powershell
grok mcp add --transport http stitch https://stitch.googleapis.com/mcp --header 'X-Goog-Api-Key: ${STITCH_API_KEY}'
```

除非关掉 `[compat.cursor] mcps`，Grok Build 还会读取 `~/.cursor/mcp.json`。两边都有名为 `stitch` 的服务器时，以 `config.toml` 为准。用 `grok mcp list` 核对。本仓库没有通过那份 Cursor 文件打通过 Stitch。

## Antigravity

官方接入页点了 Antigravity 的名。下面 JSON 的键，包括 `serverUrl`，来自 stitch-skills。文件是 `~/.gemini/config/mcp_config.json`。密钥留在这份本机文件里。

```json
{
  "mcpServers": {
    "stitch": {
      "serverUrl": "https://stitch.googleapis.com/mcp",
      "headers": {
        "X-Goog-Api-Key": "YOUR_STITCH_API_KEY"
      }
    }
  }
}
```

在 Customizations → Installed → MCP Servers 里确认，或在 CLI 里用 `/mcp`。2026-12-06 曾用 Antigravity 下载过一张已经挂在画布上的画面。那次没有把本页其他客户端再测一遍。哪些句柄能被 `download_file` 看到，写在 [SKILL.md](SKILL.md) 第 0 步。

## Gemini CLI

官方接入页用这条命令安装 Gemini CLI 扩展：

```bash
gemini extensions install https://github.com/gemini-cli-extensions/stitch
```

在 CLI 里用 `/mcp list` 看工具。扩展仓库还写了 `--auto-update`。

## 其他客户端

OpenCode 和 VS Code / GitHub Copilot 的例子在 [stitch-skills README](https://github.com/google-labs-code/stitch-skills)。地址和请求头与上面相同。

## 接上之后

先问工具列表，或问项目列表。然后按 [SKILL.md](SKILL.md) 第 0 步，把每个画面存成本地 `code.html`。`downloadUrl` 先放下：那条地址要凭证，返回的是包了一层的 JSON。第 0 步因此用 `download_file` 或 `file_get`。
