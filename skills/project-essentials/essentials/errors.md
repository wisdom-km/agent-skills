# E7 错误处理与用户看到的错误信息

强制：M-05 · 原型 MUST，曳光弹 MUST，长期 MUST（级别以 `project-essentials` 的 MANDATORY.md 为准）。时机：开工；每个任务。

类比：餐厅后厨出了事，服务员对客人说「这道菜今天做不了，换一道吧，单号 37」，不会把后厨的事故记录拿给客人看。但后厨自己要有完整记录。

为什么：OWASP 建议出现意外错误时给用户一个通用回复，详细信息记在服务端日志里供排查，不返回给用户（[OWASP Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)）。OWASP Top 10:2025 新增了 A10「Mishandling of Exceptional Conditions」，专门讲错误处理不当、逻辑错误和失败时放行（failing open）（[A10:2025](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/)）。

## 最低版

1. **不吞错**：不写空 catch。捕获了就要么处理掉并记 WARN，要么带上下文往上抛。
2. **用户看到三样东西**：发生了什么（人话）、能做什么（重试、换个输入、联系谁）、**错误编号**（就是日志里的 request_id）。例如：「保存失败，请稍后重试（错误编号 r-7f3a9c）」。
3. **堆栈只进日志**，不显示给用户，不放进接口返回。日志写法见 `debug-with-logs` 的 LOGS.md。
4. **出错时默认拒绝**：权限检查、支付校验这类判断出了异常，按「不允许」处理，不要按「允许」放行。

## 日志留多久

字段、级别和请求 ID 仍以 `architecture-from-idea` 的 LOGGING.md 为准，这里不重复。从第一版就要挡住体积，避免真实用了几周把磁盘或手机写满。

- 写下**保留天数**。
- 设**单日体积上限**。超了就从文件头截掉，截在换行处，留下的每一行都是完整的。
- 不把轮转留到「以后再加」。

体积会随真实使用涨上来，见 [按 100 条规模与真机物理现实设计](https://github.com/wisdom-km/vibe-coding-knowledge-base/blob/main/lessons/11-按100条规模与真机物理现实设计.md)。

## 全局兜底

保证没有错误「无声消失」。按平台选一种：

| 平台 | 兜底方式 | 出处 |
| --- | --- | --- |
| 网页前端 | 监听 `error` 和 `unhandledrejection` 事件，记录并显示通用错误提示 | [MDN error 事件](https://developer.mozilla.org/en-US/docs/Web/API/Window/error_event)、[MDN unhandledrejection](https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event) |
| React 界面 | 用 Error Boundary 显示备用界面；它不捕获事件处理函数里的错误，那些要自己 try/catch | [React: Catching rendering errors with an Error Boundary](https://react.dev/reference/react/Component) |
| Node 服务 | 框架的全局错误处理中间件；`uncaughtException` 只用来记录和清理，之后退出进程，由外部重启（官方说明：发生后继续正常运行是不安全的） | [Node.js process](https://nodejs.org/api/process.html) |
| Python | 框架的全局异常处理；脚本可设置 `sys.excepthook` 把未捕获的异常记进日志 | [Python sys](https://docs.python.org/3/library/sys.html) |

## 检查

- 机器：空 catch lint（`architecture-guardrails` 的 `recipes/logging.md`）；测试断言错误响应里没有堆栈字段；测试断言出错时界面显示错误编号。
- 人：每个用户能看到的错误都有人话和编号；权限相关的异常分支是「拒绝」。
