# Web

- Check the framework version in the lockfile; conventions shift between majors.
- Anything in client bundles or public env prefixes is public.
- Render meaningful content for loading, empty, and error. Keep URLs meaningful: deep links, refresh, and back button work.
- Semantic HTML first. Keyboard access and focus management in dialogs and route changes.
- Guard against layout shift; size images and lazy-load below the fold.
- Avoid hydration mismatches from dates, randomness, and browser-only APIs.
- CORS is not authorization. Protect cookie-authenticated mutations against CSRF.
- Watch bundle size per route and request waterfalls.
- Test in the production build and at mobile width. Consider supported browsers beyond the default one.
- Service workers can pin users to old versions; plan updates.
