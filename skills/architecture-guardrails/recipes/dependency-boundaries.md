# Dependency boundaries

Write the allowed edges down first, then encode exactly those.

- Core or domain code imports no UI, framework, or driver.
- Features import each other only through public entry points.
- Nothing outside a module imports its internals.
- No cycles between modules.

| Ecosystem | Options |
| --- | --- |
| TypeScript | Separate packages with `exports`, dependency-cruiser, eslint-plugin-boundaries, `no-restricted-imports` |
| Python | import-linter, or a test that walks imports with `ast` |
| Kotlin, Java | Gradle modules with `internal`, Konsist, ArchUnit |
| Go | `internal/` directories, depguard |
| Rust, Swift, C# | Separate crates, targets, or projects |
| Any, at scale | Bazel or similar visibility rules |

Build-level separation is the most reliable. Express rules by directory or package, not per file.

Failure message: "`ui/cart.ts` imports `core/internal/price.ts`. Use `core/api.ts`. See ARCHITECTURE.md#modules."
