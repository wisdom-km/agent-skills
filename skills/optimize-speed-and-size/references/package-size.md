# App, binary, and bundle size

**Measure first.** List contents by compressed and uncompressed size: unzip the APK/IPA/JAR/wheel, use a bundle analyzer, `docker history`, or `du` on the install tree. State which size you mean: download, installed, or on disk.

## Where the bytes usually are

| Source | Lever |
| --- | --- |
| Bundled runtime or framework | Is a lighter runtime or the platform's native one viable? Often the single biggest factor |
| Native code for every architecture | Per-architecture packages or app bundles |
| Debug symbols, unminified code | Strip, minify, tree-shake, dead-code elimination (R8, LTO, `--gc-sections`) |
| Heavy dependency used for one function | Replace with a few lines or a smaller library; import only what is used |
| Duplicate versions of one library | Deduplicate |
| Images, audio, video, fonts | Modern codecs, right resolution, subset fonts, drop unused assets |
| Test data, docs, source maps, locales | Exclude from the shipped artifact |
| Features rarely used | Load on demand |
| Container images | Multi-stage build, slim base, no build tools in the final layer |
| Models and large datasets | Quantize, compress, or download when needed |

On-demand download moves bytes rather than removing them and affects offline use. Report both numbers.

After shrinking, run the packaged artifact: stripping and tree shaking break reflection, dynamic imports, and resource loading.
