# User interface

- **Designed with three items.** Try zero, one, hundreds, very long names, and missing images.
- **State lost on navigation.** Keep drafts, filters, and scroll position outside the component that unmounts.
- **Double submit.** Disable while pending and make the action idempotent.
- **Destructive control beside a routine one.** Separate them; prefer undo.
- **Silent no-op.** Every action gives feedback, including "nothing to do".
- **Stale derived display.** Two views of one value disagree after an edit. Share one source.
- **Color alone carries meaning.** Add text or an icon.
- **Fixed heights clip text** when fonts scale or translations grow. Let content size itself.
- **Optimistic update never rolled back** after failure.
- **Hidden entry points.** Removed features linger in shortcuts, deep links, and search.
- **Technical errors shown raw,** or raw markup shown to users.
