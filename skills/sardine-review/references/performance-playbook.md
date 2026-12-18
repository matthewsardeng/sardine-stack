# Impact-Tiered Performance Playbook

Load this reference when authoring, reviewing, or optimizing performance-sensitive frontend, API, database, or systems code. Always capture a **same-machine baseline** before optimizing and verify the treatment beats it.

## Tier 1 — Request, Async & Database Waterfalls (Critical)

- **Parallelize independent I/O:** Replace sequential `await` chains with `Promise.all` / `Promise.allSettled` (JS/TS), `asyncio.gather` (Python), or `tokio::join!` (Rust).
- **Hoist fetches early:** Start independent data fetches before conditional branches or component render waterfalls.
- **Per-request deduplication:** Deduplicate repeated reads within a single request using `React.cache()`, DataLoader, or request-scoped memoization.
- **Eliminate N+1 queries:** Replace loops issuing per-row queries with `JOIN`s, `WHERE id = ANY($1)` / `IN (...)` batching, or covering indexes.
- **Bound every query & response:** Enforce `LIMIT` + cursor pagination and explicit column projection (`SELECT id, name` instead of `SELECT *`).

## Tier 2 — Bundle, Serialization & Asset Budget (Critical)

- **Avoid barrel-file bloat:** Import directly from concrete modules when barrel re-exports pull unused code into client bundles.
- **Code-split heavy islands:** Lazy-load charts, rich editors, PDF viewers, and below-the-fold routes (`dynamic()`, `React.lazy`, dynamic `import()`).
- **Keep server work on the server:** Never ship heavy parsers, schemas, or secrets into client bundles; minimize serialized props crossing SSR/RSC boundaries.
- **Media & font discipline:** Serve sized modern images (`AVIF`/`WebP`) with explicit `width`/`height` (`CLS = 0`), preload only the true LCP asset, and prefer system fonts or subsetted variable fonts with `font-display: swap`.

## Tier 3 — Rendering, Hydration & Main-Thread Budget (High)

- **Derive during render:** Compute derived values inline (or memoize only proven-expensive work) instead of cascading `useEffect` state-sync chains.
- **Lazy state initialization:** Pass initializer functions (`useState(() => parseInitial())`) so expensive setup runs once, not on every render.
- **Narrow subscriptions:** Subscribe components to the smallest slice of context/store state they actually render.
- **Virtualize & batch DOM:** Virtualize lists `> 100` rows; batch DOM reads before DOM writes to prevent forced synchronous layout thrashing.
- **Offload & composite:** Move heavy parsing/WASM/crypto to Web Workers; animate only `transform` and `opacity`.

## Tier 4 — Runtime Hot Paths & Measurement Discipline (Medium)

- **Algorithmic hygiene:** Replace repeated `.find()` / `.includes()` scans inside loops with `O(1)` `Map` or `Set` lookups.
- **Streaming & backpressure:** Stream large HTTP/file payloads rather than buffering entire bodies in memory; enforce explicit timeouts and connection pooling.
- **Measurement Iron Rule:** Never keep a speculative micro-optimization that adds complexity without a measured same-machine improvement. State what the measured metric reflects (cold vs warm, p50 vs p95, payload bytes).
