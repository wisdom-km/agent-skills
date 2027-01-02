# Mobile and desktop

- The OS may kill the app at any time. Persist work in progress and restore it.
- Keep slow work off the main thread. Tie work to the right lifecycle scope.
- Request permissions in context and handle denial.
- Respect safe areas, display cutouts, on-screen keyboards, window resizing, and system font scaling. Apply insets once.
- Use real back navigation. On Android, predictive back and deep stacks need an explicit stack.
- Text people may want (IDs, errors, messages) should be selectable.
- Touch targets follow platform guidance (about 44-48 units) even when the icon is smaller.
- Background work and notifications are limited by the OS and by vendor battery policies. Test on target devices.
- Refresh date-dependent UI when returning to the foreground.
- Store secrets in the keystore or keychain. Store data in app-specific directories.
- Desktop: handle multiple instances, file associations, paths with spaces and non-ASCII characters, high DPI, and offline starts.
- Release builds differ: shrinking, signing, entitlements, and store review rules.
