# Chat interaction

- Stream when responses are long. Show progress immediately and offer a stop control that really cancels.
- A slow response must not block the rest of the app.
- Render a safe Markdown subset. Sanitize HTML; be careful with remote images and links.
- Make text selectable and copyable with the platform's normal interaction. On native mobile this often needs explicit enablement. Avoid a permanent copy button on every bubble.
- Preserve unsent drafts across navigation. Allow multi-line input.
- On touch devices dismiss the keyboard on send, and do not dismiss it because content auto-scrolled. On desktop keep focus in the input.
- Follow new output only while the user is at the bottom.
- Show errors inline with a retry that keeps the user's input. Mark interrupted answers as incomplete.
- Render structured results (records, actions) as real components, not as Markdown tables of everything.
- Keep long result sets short by default with a way to see more.
