# After launch (M-14)

Most users never report a failure.

- **Services [P-net]:** a health endpoint that checks required dependencies and exposes no internals. Watch latency, traffic, errors, saturation.
- **Clients [P]:** capture crashes and unhandled errors with version, platform, and the same error id the user saw. Offline-first apps may offer a user-initiated diagnostic export instead of automatic upload.
- Scrub secrets and personal data. Check what any third-party reporter collects.
- Start with one alert that says where to look next.
- Verify by triggering one error and finding it on the receiving side.
