# Driving different kinds of software

Use what the project already has.

| Software | Drive with | Watch for |
| --- | --- | --- |
| Web | Playwright, the host's browser tool, or DevTools protocol | Wait on conditions, not sleeps. Check the console and failed requests |
| HTTP or RPC service | curl or a script against a locally started instance | Start dependencies (containers); check stored state |
| CLI | Run the built binary in a temp directory; a pseudo-terminal for interactive UIs | Exit codes, stdout versus stderr, pipes |
| Desktop (Electron, Tauri) | Playwright or WebDriver; otherwise OS accessibility tooling | Native dialogs and menus |
| Android | `adb`, UI Automator, Espresso, Maestro | One driver per device; grant permissions up front |
| iOS, macOS | `xcrun simctl`, XCUITest, accessibility scripting | Signing and privacy prompts |
| Library or SDK | A tiny consumer project that installs the built package | Missing files in the package; works only inside the repo |
| Background jobs, data pipelines | Trigger once with sample input in an isolated environment | Rerun to confirm idempotency; compare outputs |
| Games, canvas, media | Scripted input plus frame capture and state dumps | Deterministic seeds and fixed time steps |
| Embedded, hardware | Simulator first, then the board with serial logs | Never claim hardware behavior from simulation |

If the UI is hard to drive, adding stable selectors or a debug-only test entry is a legitimate improvement. Keep such entry points out of release builds.
