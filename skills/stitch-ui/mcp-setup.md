# Connect Google Stitch MCP

**English** | [Chinese](mcp-setup.zh-CN.md)

Google Stitch exposes one remote MCP server. Cursor, Codex, Claude Code, Grok Build, Antigravity, and Gemini CLI can all use it.

This page is the client setup. After the server is connected, the assistant follows [SKILL.md](SKILL.md) step 0 to save `code.html` and port the screen. The per-client blocks are not repeated there.

## Shared facts

- Endpoint: `https://stitch.googleapis.com/mcp`
- Header name: `X-Goog-Api-Key`
- Create the key in Google Stitch under Settings, then API Keys. The official page is [Stitch via MCP](https://stitch.withgoogle.com/docs/mcp/setup/).
- Keep the key in the environment variable `STITCH_API_KEY`, or in that client's local config file. A committed project file, a prompt, and a log are the wrong places. That is red line R-1 in [`MANDATORY.md`](../project-essentials/MANDATORY.md).
- The official page also documents OAuth: an `Authorization: Bearer` token plus `X-Goog-User-Project`. The blocks below use the API key.
- Open a new chat after the config is saved. The current chat does not pick up a server added mid-session.
- Cursor, Codex, Claude Code, and Grok Build were not connected from this repository with a live key. Each block names the page it was taken from.

## Cursor

The official setup page shows this server. The environment-variable form is from [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills).

Write `~/.cursor/mcp.json` for every project, or `.cursor/mcp.json` for one project. The environment form can sit in a committed project file.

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

Reload MCP, then open a new chat and ask which Stitch tools are available.

## Codex

[stitch-skills](https://github.com/google-labs-code/stitch-skills) documents Codex against the same endpoint. That repository says it is not an officially supported Google product.

Export `STITCH_API_KEY` in the shell that starts Codex. Add this to `~/.codex/config.toml`. The value under `env_http_headers` is the variable name.

```toml
[mcp_servers.stitch]
url = "https://stitch.googleapis.com/mcp"

[mcp_servers.stitch.env_http_headers]
X-Goog-Api-Key = "STITCH_API_KEY"
```

A literal key, if you use one, belongs under `[mcp_servers.stitch.http_headers]` in that same local file. Restart Codex and open a new chat.

## Claude Code

The official setup page and stitch-skills both use `claude mcp add`. Replace the placeholder in your terminal. `--scope user` stores the server in the user config, outside the project.

```bash
claude mcp add --transport http stitch https://stitch.googleapis.com/mcp --header "X-Goog-Api-Key: YOUR_STITCH_API_KEY" --scope user
```

On Windows PowerShell, keep it on one line. Check with `claude mcp list`, then open a new chat.

## Grok Build

Stitch's published client list does not name Grok Build. Grok Build's own guide does support a remote HTTP MCP server and a custom header (`grok mcp add --transport http`, and `headers` in `~/.grok/config.toml`). The block below uses that mechanism with Stitch's endpoint. It was not retried here with a live key.

Grok Build is the `grok` command. It is a different product from Groq.

Grok expands `${STITCH_API_KEY}` when it loads the file:

```toml
[mcp_servers.stitch]
url = "https://stitch.googleapis.com/mcp"
headers = { "X-Goog-Api-Key" = "${STITCH_API_KEY}" }
```

Or add it from the shell. On PowerShell, single-quote the header so the shell leaves `${STITCH_API_KEY}` for Grok:

```powershell
grok mcp add --transport http stitch https://stitch.googleapis.com/mcp --header 'X-Goog-Api-Key: ${STITCH_API_KEY}'
```

Grok Build also reads `~/.cursor/mcp.json` unless `[compat.cursor] mcps` is turned off. When both files name a server `stitch`, `config.toml` wins. Check with `grok mcp list`. This repository has not confirmed a live Stitch call through the Cursor file.

## Antigravity

The official setup page names Antigravity. The JSON keys below, including `serverUrl`, are from stitch-skills. The file is `~/.gemini/config/mcp_config.json`. Keep the key in that local file.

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

Confirm it under Customizations, Installed, MCP Servers, or with `/mcp` in the CLI. On 2026-12-06 a canvas screen already on the board was downloaded through Antigravity. That check did not cover the other clients on this page. Which handles `download_file` can see is in [SKILL.md](SKILL.md) step 0.

## Gemini CLI

The official setup page installs the Gemini CLI extension:

```bash
gemini extensions install https://github.com/gemini-cli-extensions/stitch
```

In the CLI, `/mcp list` shows the tools. The extension repository also documents `--auto-update`.

## Other clients

OpenCode and VS Code / GitHub Copilot have examples in the [stitch-skills README](https://github.com/google-labs-code/stitch-skills). They use the same endpoint and the same header.

## After it connects

Ask for the tool list, or for the project list. Then follow [SKILL.md](SKILL.md) step 0. Save each screen as a local `code.html`. Leave `downloadUrl` alone: that URL needs credentials and returns a JSON wrapper, which is why step 0 uses `download_file` or `file_get`.
