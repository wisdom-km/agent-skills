# Logging decisions

Goal: given the error id a user saw, find the failing layer and the cause. Field names, levels, and examples are in `debug-with-logs` `LOGS.md`. Decide here:

| Decision | Default |
| --- | --- |
| Who reads logs, and where | Developer or agent, in the terminal or one file |
| Destination | stdout for services; a capped, rotating file for client apps |
| Correlation id | Created at each entry point (request, click, job) or taken from upstream, and carried through every layer and outbound call |
| Format | Structured, fixed field names |
| What is logged | Entry and exit of operations, each external call with outcome and duration, errors with context, startup and config changes |
| What is never logged | Secrets, tokens, personal data, full request or response bodies |
| Retention and cap | A fixed size or age limit. Logging failure must never break the app |
| Access in core | A narrow logger interface supplied at startup |

For command-line tools, logs go to stderr and results to stdout. For libraries, emit nothing by default and accept the caller's logger.

Add metrics and tracing when logs stop being enough to answer "is it healthy right now?".
