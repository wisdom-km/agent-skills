# UI quality

**Goal:** an interface that works for real users in every state, consistent with the product.

If the user supplies a Google Stitch design or asks for Stitch, use `stitch-ui`. Otherwise follow the project's design system, or the platform's native components.

## Before building

Know the one primary task of the screen. Reuse existing components and tokens. Prefer platform conventions over invented controls.

## Cover every state

Loading, empty (with a next step), error (with recovery), partial, success, offline where relevant, and too much content: long text, many items, missing images.

## Essentials

- One clear primary action. Keep destructive actions apart from frequent ones and make them reversible or confirmed.
- Prevent double submission; show progress for anything slower than about a second.
- Preserve user input across errors and navigation.
- Keyboard access, visible focus, labels for controls, sufficient contrast, adequate touch targets.
- Layout holds at the smallest and largest supported sizes and with enlarged text.
- Do not hardcode user-facing strings if the project is localized. Check that chosen font weights exist for every script in use.
- Lists with many items are virtualized or paginated.

## Verify by looking

Render it. Take a screenshot or inspect the real UI at representative sizes and states. Code that compiles says little about how a screen looks. Exercise the main interaction, including the error path.

For a user without design vocabulary, show two concrete directions instead of asking for adjectives.

**Done when** the primary task works in the rendered UI and the states above were checked or consciously skipped.
