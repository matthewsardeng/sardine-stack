---
name: sardine-design
description: "Airy Editorial daylight UI and A4 print/PDF baseline: unboxed hairlines, monochrome headers, vector charts, zero status dots, WCAG 2.2 AA."
license: MIT
metadata:
  version: "4.0.0"
---

# Sardine Design

Craft calm, architectural, accessible daylight web/desktop UIs and formal A4 printable PDF documents using **Airy Editorial Precision (`airy-editorial`)**: porcelain canvas, darker-white hairline-divided utility bands, bold monochrome display headers, detailed daylight vector graphs, proportional pipeline diagrams, and **zero blinking or static circular status/bullet dots**.

## 1. Companion Pairing & Intake

- **Optional companion skills (when installed):** `better-interface` (cross-discipline UI audit) or `impeccable` (deep visual redesign/critique).
- **Customization Intake (new projects):** Unless a brand system or reference is given, align concisely on: (1) Preset (`airy-editorial` default, or opt-in preset), (2) Theme scope (Light, Dark, Dual) + brand accent, (3) Offline bundled fonts & uniform icon style.
- **References (load on demand):**
  - Token starter: [references/tactile-paper-tokens.css](references/tactile-paper-tokens.css)
  - Presets & contrast rules: [references/aesthetic-presets.md](references/aesthetic-presets.md)
  - Formal A4 print/PDF starter: [references/document-template.html](references/document-template.html)

## 2. Surface-Mode Routing & `airy-editorial` Rules

Pick the layout architecture that fits the product's primary task:
- **`Persuade` (websites & launches):** `#FFFFFF` top nav -> **centered single-spine editorial hero** (avoid awkward asymmetric splits) -> full-width unboxed precision vector chart between `1px` rules -> unboxed proportional pipeline & ledger bands.
- **`Operate` (desktop apps & utilities):** **`#FFFFFF` top tab navigation bar (no left sidebar unless requested)** -> unboxed `#F7F8FA` hairline-divided KPI strip -> full-width `#FCFBF9` precision chart -> unboxed `#F7F8FA` 16-tick status footer.
- **`Experience` (canvas-first creative/3D/media):** Let the live artifact fill `100vw x 100vh`; keep controls tucked into lightweight floating popovers.

### Core Visual Rules (D5 `airy-editorial`)
- **Porcelain daylight palette:** Primary canvas `#FCFBF9`, header and physical A4 sheets `#FFFFFF`, subtle darker-white utility bands `#F7F8FA`, staging backdrop behind elevated A4 paper `#F2F3F5`, ink `#0F172A`, secondary `#475569`, hairlines `#E2E8F0`/`#CBD5E1`, brand accent `#0B7A6E`. Semantic emerald (`#16A34A`), amber (`#D97706`), and crimson (`#DC2626`) belong **strictly inside data, charts, and fault states**.
- **Unboxed hairline architecture:** Replace nested rounded card boxes with crisp `1px` horizontal and vertical structural rules directly on `#FCFBF9`/`#F7F8FA`. Reserve a single soft offset shadow **exclusively for elevated physical document/A4 sheets** (`0 22px 48px -18px rgba(15,23,42,0.16), 0 2px 6px rgba(15,23,42,0.05)`).
- **Bold monochrome display headers:** Bundle `Plus Jakarta Sans` (`700-800`, `-0.03em` to `-0.04em` tracking) offline via `@fontsource-variable/plus-jakarta-sans`. Keep headers **strictly monochrome** (no colored highlight words, no italic serif swaps, no gradient text). Reserve `JetBrains Mono` (`tabular-nums`) for telemetry values, hashes, CLI commands, and URLs.
- **Detailed daylight graphs & diagrams:** Build full-width vector charts with subtle `4-6%` `HIGH/SLOW/FAST` washes, calibrated Y-axis ticks, dashed rules, shaded incident bands, curve-locked peak callout leaders, proportional latency/watt bars in pipelines, strikethrough-to-masked redaction ledgers, and 16-tick segmented meters.
- **Zero circular status or bullet dots:** Never place blinking or static circular indicator dots next to titles, brand names, nav items, or ledger/hash lists (no `• Live` dots, no colored circle bullets). Communicate state using crisp text labels, tabular alignment, inline `#`/`seq` indexes, uniform geometric icons, or thin hairline rules.

## 3. Elevation, Tokens & Anti-Slop Floor

- **Centralized tokens:** Define all colors, surfaces, borders, radii, shadows, and typography as `:root` CSS custom properties.
- **Zero AI-template clichés:** No dark obsidian defaults on daylight tools, no neon blur orbs, no decorative gradient text or gradient washes, no fake macOS three-dot code headers, no emoji-as-icons, no `3px` one-sided accent stripes on rounded cards, no colored headline words, no italic serif gimmick words, no circular status/bullet dots, no invented metrics, and zero `U+2014` em dashes.
- **Plain-English purposeful UI:** Every band, chart, and label answers a real user question (sentence-case, 1-2 word button labels).
- **Platform-native GitHub dark assets:** Use `#0d1117` canvas, `#30363d` hairline, `#f0f6fc` ink, `#8b949e` muted.

## 4. Formal & Print Documents (HTML -> PDF)

Start from [references/document-template.html](references/document-template.html):
- **Pure-white A4 page:** `#ffffff` `.page` (`@page { size: A4; margin: 0; }`, `794px x 1123px`, `-webkit-print-color-adjust: exact`), stacking below `840px`.
- **Header & footer contract:** Left brand/project + right 2-column tabular metadata (`Document`, `Version`, `Date`); pinned footer (`margin-top: auto`, `1px` top hairline, attribution, URL, `page / total`).
- **Structure:** Context line, bold `h1` + lede (`<= 60ch`), tabular metrics strip, `[1]` section badges, 2-column hairline KV lists, daylight incident chart, flat light code/script blocks.

## 5. Accessibility, Desktop Ergonomics & Performance

- **WCAG 2.2 AA:** `>= 44px` interactive targets; `>= 4.5:1` text contrast (`>= 3:1` large text & UI controls); `2px solid var(--focus-ring)` `:focus-visible` (`outline-offset: 2px`); never convey state by color or motion alone.
- **Keyboard & focus:** Full `Tab`, `Enter`/`Space`, arrow, and `Escape` operation; closing dialogs restores trigger focus.
- **Native Desktop WebView:** `user-select: none` and `-webkit-user-drag: none` on chrome/nav/buttons/SVGs; `user-select: text` on inputs, `<pre>`, `<code>`, and `[data-selectable="true"]`; guard accidental zoom and non-editable context menus.
- **Responsive & fast:** `overflow-x: clip`, `100dvh`, `env(safe-area-inset-*)`, zero overflow at `360px` and `1280px`, `CLS = 0`, explicit media dimensions, inline validation, virtualize `> 100` rows.

## 6. Composite Motion & Verification Handoff

- Animate only `transform` and `opacity` (plus lightweight color/border transitions; never `transition: all`, `width`, `height`, `top`, `left`): `140-160ms` press (`scale(0.98)`), `180-260ms` fades/sheets. Gate hovers inside `@media (hover: hover) and (pointer: fine)` and honor `@media (prefers-reduced-motion: reduce)`.
- Route launch films, animated banners, SVG motion, and slide decks to `sardine-motion`.
- Hand off every UI/PDF build to `sardine-verify` for `1280x800` + `360px` overflow checks, contrast verification, keyboard/focus restoration, and visual screenshot/PDF inspection.
