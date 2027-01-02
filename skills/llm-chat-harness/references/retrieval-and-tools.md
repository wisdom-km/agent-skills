# Retrieval and tools

## Retrieval (RAG)

- Filter by the caller's permissions before retrieval results reach the model.
- Chunk along the document's structure and keep source id, title, and location.
- Combine keyword and semantic search when queries include names, codes, or exact terms.
- Measure retrieval separately from generation: is the needed passage in the top results?
- Cite sources the user can open. Say when nothing relevant was found.
- Plan re-indexing, deletion, and freshness. Deleted documents must disappear from results.

## Tools

- Offer few, well-named tools shaped around user tasks. Expose only those allowed in the current context.
- Use strict schemas, enums, and opaque short-lived references instead of raw database IDs.
- Return compact results and actionable errors.
- Validate every call on the server as if it came from an anonymous client.
- Cap steps, time, and spend per request, and detect loops.
- Run independent read-only calls in parallel.
- Content returned by tools can carry prompt injection. Keep the set of powerful tools narrow when reading outside content.
