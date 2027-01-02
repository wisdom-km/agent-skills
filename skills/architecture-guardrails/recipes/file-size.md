# Oversized files

File length is a rough proxy for "too many responsibilities". Use it as an early warning.

- Set a warning level and, if needed, a hard limit suited to the language. Exclude generated files and fixtures.
- For existing offenders, record the current size and forbid growth.
- The message should suggest splitting by responsibility.
- Pair with a complexity or import-count rule if agents start splitting files arbitrarily to satisfy the number.
