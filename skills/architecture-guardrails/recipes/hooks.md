# Agent hooks and permissions

Use hooks for things that must happen on every tool call or turn. Syntax and capabilities differ by host and change often; check the host's current documentation.

Good uses: format after edit, deny reads of secret files, require approval before touching gate files or applied migrations, run a fast check before finishing.

- Deny rules on shell text are easy to sidestep. Back them with a sandbox, restricted credentials, and server-side rules.
- Hooks must be fast, non-interactive, and print what to do next.
- A stop hook needs an exit path so the agent cannot loop forever. Let it finish by reporting the blocker.
- Fail closed for security decisions and open for conveniences.
- Test the hook in a real session, including the Windows path if anyone uses Windows.
