# 运行日志：定架构时逐项定下来

定架构第 4 步第 8 条时打开本文件。定完回到 [SKILL.md](SKILL.md)，把这条决定写成一条 ADR。原型的底线仍以 [DEMO.md](DEMO.md) 为准。一条好日志长什么样、各平台日志在哪看，见 `debug-with-logs` 的 LOGS.md。

目标：拿着一个请求 ID，就能找到出错的那一层和原因。

- **日志也在端口后面**：core 只依赖一个很薄的 logger 接口，由装配根注入。core 不 import 具体日志库，也不用裸 `print` / `console.log`。具体日志库只在适配器和装配根里配置。
- **结构化**：一条日志是一个事件。用 JSON 或 key=value，字段名全项目统一。至少有：时间、级别、事件名、请求 ID、模块、结果或错误、耗时。只是 JSON 还不算结构化，字段名和类型要固定（[OpenTelemetry Logs](https://opentelemetry.io/docs/concepts/signals/logs/)）。
- **级别有定义**：ERROR 是操作失败；WARN 是没失败但不正常（重试、降级）；INFO 是发生了一件该记的事；DEBUG 是诊断细节，默认关（[OpenTelemetry Logs Data Model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) 的 SeverityNumber 表）。
- **关联 ID**：入口生成请求 ID（或接收上游传来的 trace ID）。它跨 seam、端口、进程一路传下去，每条日志都带上（[OpenTelemetry Context propagation](https://opentelemetry.io/docs/concepts/context-propagation/)；OWASP 称为 interaction identifier）。
- **在边界记**：请求进入和返回；每次适配器调用外部（数据库、网络、模型服务、文件）的结果和耗时；每个错误带上下文（哪个操作、相关 ID、原因）；启动、停止、配置变化。错误不吞掉。
- **绝不记**：密码、token、API key、session 值、连接串、加密密钥、银行卡、个人敏感数据、整段请求体。这条和「密钥不进仓库、不进日志」是同一条规则（RULES N-01，红线 R-1）。外部输入写进日志前去掉换行符，防日志注入（OWASP）。
- **去哪、留多久**：进程把日志写到 stdout，由运行环境收集和存放；本地开发直接在终端看（[The Twelve-Factor App XI. Logs](https://12factor.net/logs)）。写下谁能看。保留天数和单日体积上限的最低版在 `project-essentials` 的 [essentials/errors.md](../project-essentials/essentials/errors.md)，这条 ADR 记下那两个数。
- 规模大了再加指标（metrics）和链路追踪（traces）。先用日志加请求 ID 打底。
