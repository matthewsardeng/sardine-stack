# README Banner Craft Guide

Reusable craft principles for designing clean, authentic README header banners (static or animated SVG, single-theme or light/dark `<picture>` pairs) that match the real product or person's visual system. Adapt colors, marks, and motifs to each project rather than hardcoding a single brand.

## 1. Core Standard

A README banner must immediately communicate what the project or profile is through its real visual language:
- **Ground in real product UI or identity:** Use the exact app icon/logo mark, real surface tokens, and faithful simplified UI components or domain motifs.
- **Zero AI-slop visuals:** Ban generic purple/blue gradient blobs, glowing orbs, decorative sparkles, fake terminal window dots, decorative status-dot pills (`READY` / `LIVE`), ALL-CAPS micro-tag rows, or invented sci-fi dashboards.
- **Clear two-zone architecture:** Place identity and plain-English copy on the left, separated by a crisp architectural hairline or deliberate negative space from a live product proof or geometric motif on the right.

## 2. Two Proven Banner Patterns

### Pattern A: Product Showcase Banner (Static or Animated SVG, e.g., `1600x400`)
Best for end-user apps, web tools, and flagship repositories:
- **Canvas:** Single flat rounded brand surface (`rx="20-24"`) with a crisp `1px` architectural border (`stroke-width="1"`).
- **Left Zone (Identity + Value):** Exact app icon/mark inside a clean crisp tile (`fill="#ffffff"` or brand surface + `1px` border), bold wordmark, and a straightforward 1-2 line plain-English subtitle stating what the app does.
- **Divider:** Subtle vertical `1px` hairline separating identity from live product proof.
- **Right Zone (Faithful Product Micro-Loop):** A clean, accurate simplified rendering of the product's signature behavior (such as a live waveform + real alert/status card cycling smoothly via pure CSS `@keyframes`, zero JavaScript).
  - Use smooth decisive curves (`cubic-bezier(0.23, 1, 0.32, 1)`) on one shared loop clock.
  - Keep subtle organic life (such as a mascot blink) gentle and natural while keeping typography steady.
  - Always include `@media (prefers-reduced-motion: reduce)` settling cleanly onto one readable static state.

### Pattern B: Light/Dark `<picture>` Editorial Banner (e.g., `1200x300`)
Best for GitHub Profile READMEs (`<username>/<username>`) and dual-theme repositories:
- **Paired theme variants:** Render via `<picture>` with `<source media="(prefers-color-scheme: dark)" srcset="...">` and `<source media="(prefers-color-scheme: light)" srcset="...">`:
  - `banner-light.svg`: Clean warm or neutral paper surface (`#fafaf8` / `#ffffff`) with `#e4e1d8` hairline and crisp dark ink (`#111110`).
  - `banner-dark.svg`: **Cool GitHub-native dark surface (`#0d1117` canvas, `#30363d` hairline, `#f0f6fc` primary ink, `#8b949e` muted ink)** so the banner integrates cleanly with GitHub's dark theme rather than clashing with warm brown-black tones.
- **Left Zone (Typographic Hierarchy):** Compact monospace context line with crisp `1px` vertical separators, bold display name, concise tagline, subtle horizontal `1px` hairline, and 3-4 concise domain pillars.
- **Right Zone (Bespoke Domain Motif):** A restrained geometric or schematic panel (e.g., clean grid nodes, signal bars, or structured blocks) using 1 disciplined accent color paired with crisp hairlines.

## 3. GitHub SVG Technical Invariants & Verification

- **Pure SVG + CSS only:** GitHub strips `<script>` tags inside `<img>`-embedded SVGs. Drive all banner motion exclusively with CSS `@keyframes`.
- **Safe offline typography:** GitHub CSP blocks external `@import` web fonts inside `<img>` SVGs. Use clean system font stacks (`system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif`, `ui-monospace`, `Georgia, serif`) or outlined SVG paths so text never falls back unpredictably.
- **Crisp geometry, padding & accessibility:** Match explicit `width`/`height` to `viewBox` (e.g., `1600x400` or `1200x300`), keep `>= 48px` clean inner padding so text never crowds borders, set `role="img"`, accurate `aria-label` or `<title>`/`<desc>`, and `shape-rendering="crispEdges"` on orthogonal `1px` hairlines.
- **Mandatory visual verification:** Run the bundled zero-dependency verifier (from this skill's installed directory `<sardine-readme-dir>/scripts/`) and inspect the generated PNGs via `read_file` before shipping:
  ```bash
  node <sardine-readme-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify
  ```
  It audits `<script>` / external font CSP compliance, warns on missing `prefers-reduced-motion` or `role="img"`, and renders the banner on GitHub's exact light (`#ffffff`) and cool dark (`#0d1117`) backgrounds (plus reduced-motion static settle when animated).
