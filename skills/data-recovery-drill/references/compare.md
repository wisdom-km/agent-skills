# Comparing restored data

- Define equivalence per data type. Ignore fields that legitimately differ (restore timestamps) and list them.
- Compare by primary key across all fields that matter, plus relationships and aggregates.
- Attachments: compare content hashes and confirm every reference resolves.
- Check database integrity constraints and a few business invariants.
- Confirm derived data (indexes, caches, search) is present or rebuilt.
- Confirm permissions and ownership survived.
- After a migration, check that the application and supported older clients can read the result.
- Keep real personal data out of the report.
