# Time, numbers, text, identifiers

- **Floating point for money.** Use integer minor units or decimals; define rounding and who gets the remainder.
- **Ambiguous time zones.** Store instants in UTC; store the zone too for future local events. Use a monotonic clock for durations.
- **Calendar edges.** Month ends, leap days, daylight saving, year boundaries, and "today" changing while the app is open. Inject the clock and test them.
- **Date without a year.** Infer from context and test around New Year.
- **Units implied.** Put units in names or types; convert at the boundary.
- **IDs through floating point.** 64-bit IDs lose precision in JSON consumers. Send strings.
- **Text by bytes or code units.** Truncation and length limits split characters. Specify the encoding everywhere; normalize before comparing.
- **Locale-sensitive formatting in machine data.** Use an invariant locale for serialization and parsing.
- **Empty versus missing versus zero.** Keep them distinct.
- **Sorting.** Order by a unique tiebreaker so pagination is stable.
