# Logs that locate problems

Use the project's existing format and library if it has one.

## Fields

`time` (with zone), `level`, `event` (stable snake_case name), `request_id`, `module`, `outcome`, `duration_ms`, and on failure `error.type`, `error.message`, `error.cause`, stack. Add `version` and `env` per process. Describe inputs by ID, size, or count rather than content.

```
time=2026-03-02T21:05:41Z level=ERROR event=order_save_failed request_id=r-7f3a module=storage duration_ms=5003 error.type=Timeout outcome=error
```

## Levels

- **ERROR**: an operation failed and someone may need to act.
- **WARN**: degraded or unexpected, but handled (retry, fallback).
- **INFO**: meaningful lifecycle and business events.
- **DEBUG**: diagnostic detail, off by default.

## Rules

- One event per line with fixed field names and types.
- Log an error once, where it is handled, with its stack and cause.
- Carry the correlation id across threads, queues, and outbound calls. Accept it from upstream when present.
- Show the same id in the user-facing error.
- Never log secrets, tokens, session values, personal data, or whole payloads. Prefer an allowlist of fields. Neutralize newlines in untrusted values.
- Bound size: rotation, rate limits for repeated errors, sampling for hot paths.
- A logging failure (full disk, unreachable collector) must not crash or block the product.

## Slow or partial operations

For multi-stage work such as streaming or model calls, log the time to each stage (start, first byte, first useful output, done) and the last completed stage. "Succeeded but empty" deserves its own outcome.

## Where to look

| Platform | Where |
| --- | --- |
| Browser | DevTools console and network panels |
| Node, Python, Go services | stdout/stderr, `journalctl`, `docker logs`, `kubectl logs`, or the host's log viewer |
| Android | `adb logcat` |
| iOS, macOS | Xcode console, Console.app, `log stream` |
| Desktop apps | The app's log directory |
| CI | The failed step's full log, including earlier steps |

For client apps, a bounded in-memory buffer with a user-triggered "export diagnostics" action makes field reports useful.
