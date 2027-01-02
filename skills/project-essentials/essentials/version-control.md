# Version control (M-01)

- Initialize git before writing code. Add a `.gitignore` for the stack first.
- Commit each small step that works, with a message saying why.
- From tracer up, work on a branch and merge through a PR, even solo: it gives CI and review a place to run.
- On long, protect main: PR required, CI required, no force push, no admin bypass.
- Never commit build output, local databases, or machine-specific paths.
- Do not rewrite shared history or force push without explicit approval.
