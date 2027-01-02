# Interfaces and data design

**Goal:** a contract that is hard to misuse and can evolve.

1. Start from callers. Write two or three real usage examples before defining anything.
2. Check for an existing contract or convention in the project and extend it.

## APIs

- Name things in the domain's language, consistently with neighboring APIs.
- Specify inputs, outputs, errors, and authorization for each operation. Validate at the boundary.
- Make retried writes safe with idempotency keys or natural uniqueness.
- Paginate every unbounded list with a stable order and a maximum page size.
- Evolve additively. Deprecate before removing; version only when a break is unavoidable.
- Return only fields callers need.

## Data

- Model entities and invariants first; put invariants in constraints where the store supports them.
- Use stable, opaque IDs for anything referenced persistently. Never persist array positions or derived indexes.
- One source of truth per fact. Derived data must be rebuildable.
- Money as integer minor units or decimals. Time as UTC instants plus the zone when local meaning matters.
- Index for the queries you actually have. Estimate row counts a year out.
- Decide deletion and retention behavior up front.

## Files and wire formats

- Include a format version and a recognizable header.
- Readers reject unknown major versions clearly and tolerate unknown fields.
- Document encoding, units, and limits.

**Done when** the contract is written down where callers will find it (types, schema, or docs), examples run, and invalid input is rejected with a useful error.
