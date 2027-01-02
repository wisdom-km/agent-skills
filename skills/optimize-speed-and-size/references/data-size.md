# Data, export, and backup size

**Measure first:** bytes per component (tables, attachments, metadata) before and after compression, on realistic data.

## Lossless, try these first

1. Exclude what can be rebuilt: caches, thumbnails, indexes, logs, derived data.
2. Exclude orphans and temporary files; pack only what is referenced.
3. Deduplicate identical blobs by content hash.
4. Choose a denser encoding: binary or columnar instead of verbose text, dictionary-encoded strings, delta-encoded timestamps.
5. Drop defaults and redundant fields; store shared values once.
6. Compress. Compare zstd, brotli, or deflate at a few levels; group similar content together. Solid archives beat per-file compression for many small files.
7. Compact databases before export (`VACUUM`).
8. Incremental or differential exports after the first full one.

## Lossy, ask first

Re-encoding or downscaling images, audio, and video; dropping history. Offer it as a named option, keep originals untouched, and never apply it to content where exactness matters (documents, medical, legal, financial records).

## Prove it

- Round-trip: export, import, and compare content, not just counts.
- Old exports still import. Version the new format.
- Report sizes for more than one realistic data set.
