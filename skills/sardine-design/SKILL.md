---
name: sardine-design
description: "Solid high-contrast UI and A4 print/PDF baseline: pure #FFFFFF/#0A0A0A ground, generous whitespace, zero badges/pills, zero status dots, visual-first widgets, WCAG 2.2 AA."
license: MIT
metadata:
  version: "5.2.0"
---

# Sardine Design

Build crisp, high-contrast, accessible web/desktop UIs, native mobile screens, and A4 PDFs with **zero muddy off-white or gray section washes**.

## 1. Solid High-Contrast Ground (`airy-editorial` v5.2)

- **Solid ground:** Pure `#FFFFFF` (light) or `#0A0A0A` (dark) across the canvas, top nav, panels, utility strips, sidebars, table headers, and footers. Separate regions with `1px` hairlines (`#E4E4E7`/`#D4D4D8` light, `#27272A`/`#3F3F46` dark), never alternating gray/off-white bands.
- **High-contrast ink:** `#09090B` primary (~20:1), `#3F3F46` secondary (~10.4:1), `#52525B` muted (~7.5:1) on `#FFFFFF`; `#FAFAFA` / `#A1A1AA` on `#0A0A0A`. Accent `#0B7A6E` (hover `#09645A`, text `#085C53`).
- **Selective surface shifts only:** Change fill color **solely** on primary CTA buttons (`#0B7A6E` or `#09090B` with `#FFFFFF` text), subtle hover/pressed/selected states (`#F4F4F5` light / `#18181B` dark), semantic chart/data-viz highlights, and elevated modals or A4 paper previews.
- **Breathing space & visual-first hierarchy:** Enforce generous outer margins (`>= 28-40px`), open gutters (`>= 20-28px`), and one clear focal point readable in 2 seconds. Replace text-heavy tables and prose walls with purposeful, real-data visuals and widget-like modules (radial quota rings, routing/flow diagrams, Pareto scatter/step charts, proportional comparison bars, sparklines, timelines, and Pebblicons icons).
- **Typography & icons:** Bundle `Plus Jakarta Sans` (`700-800`, `-0.03em` to `-0.04em`, strictly monochrome headers) and `JetBrains Mono` (`tabular-nums` for telemetry, prices, hashes, CLI, URLs). Default to **Pebblicons** (`npx pebblicons add <names> --variant <line|solid|two-tone|colour|hybrid|bulk|all> --format <svg|tsx|vue|css>`) whenever UI or brand icons are needed, matching the style variant to the surface (`line` or `hybrid` for crisp navigation and controls, `solid` for `16px` states, `two-tone`/`bulk`/`colour` for expressive cards and onboarding). Zero blinking or static circular status/bullet dots anywhere.

## 2. Surface Modes & Intake

- **`Persuade` (Marketing/launches):** Solid top nav -> single-spine editorial hero grounded above the fold (`1280x800`) with real UI/spec -> hairline-divided vector charts/sections sized to content.
- **`Operate` (Apps/checkout):** Solid top tab bar (no left sidebar unless requested) -> calm breathing room with widget-like visual overview modules (rings, flow/step charts, proportional meters) before detail views; no hero/greeting banners or cramped text-wall spreadsheets.
- **`Experience` (Canvas-first 3D/media):** Full `100vw x 100vh` live artifact; lightweight floating controls.
- **`Native Mobile`:** Bottom tabs (3-5), sheets/pushed views over centered modals, safe areas, native back gestures, zero in-app breadcrumbs or marketing chrome.
- **New-project intake:** Confirm preset (`airy-editorial` default), Light/Dark/Dual + accent, and offline fonts/icons.

## 3. The 12 Hard Invariants

1. **Solid ground & no accent edge-stripes:** Pure `#FFFFFF`/`#0A0A0A` ground; no gray section bands; **never** add colored `border-left`, `border-right`, `border-top`, or `border-bottom` accent stripes on cards, panels, rows, or callouts (classic AI-design tell). Use uniform `1px` neutral hairlines or whitespace hierarchy instead (exempt focus rings and thin timeline rails).
2. **Never nest modals:** Use inline chip/combobox inputs, progressive disclosure, sheets/drawers, dedicated routes, or undo toasts.
3. **Zero badges or pill clutter:** Never wrap statuses, tags, categories, provenance labels, or counts in bordered pills or badge chips (e.g. `Active`, `Beta`, `Warning`, `8/10`). Express state through plain typography, inline color-paired text, spatial hierarchy, Pebblicons icons, or data visuals (rings, bars, segmented meters). Reserve bordered callout containers strictly for actionable system alerts or errors.
4. **Full-row clickable nav lists:** Make master-detail rows semantic `<a href>`/`<button>` (`min-height: 44px`) with a subtle trailing `>`. Exempt copyable/editable data grids.
5. **One unified skeleton:** Match exact loaded row geometry; never flash empty before fetch resolves, never render piecemeal bars or generic spinners for known shapes.
6. **Zero CLS:** Reserve `width`/`height` or `aspect-ratio` on all media/slots; never animate layout geometry.
7. **Zero em dashes (`U+2014`):** In UI copy, docs, and code. Use colons, parentheses, commas, periods, or `-`.
8. **Cap eyebrows:** `0` in apps, max `1-2` on marketing pages; drop when the heading names the section.
9. **Plain copy & verb+object CTAs:** Delete narrating text and reassurance clutter; use literal nouns and specific buttons (`Save API key`, `Export CSV`).
10. **Zero fake proof or disguised errors:** No invented stats, logos, testimonials, or AI cast names; failed fetch != empty state; honest timestamps and pagination totals.
11. **Web a11y floor:** `<button>`/`<a href>` only, `:focus-visible`/`:focus-within`, `>= 4.5:1`/`3:1` contrast, `>= 44px` targets, clickable `<label>`, `>= 16px` mobile inputs, zoom enabled, `Intl.*`, `color-scheme: dark`, visible at rest without JS.
12. **Motion budget:** Skip blocking/entrance motion on 100+/day or keyboard flows; `< 300ms`, exit faster than entrance, custom `ease-out` (never `ease-in`), compositor-only (`transform`, `opacity`, `clip-path`), gate hovers in `@media (hover: hover) and (pointer: fine)`, honor `prefers-reduced-motion: reduce`.

## 4. 5-Phase Execution Loop

1. **Ground in real apps:** Match proven mental models (e.g., checkout total directly above `Place order`).
2. **Real primitives:** Native HTML (`<dialog>`, `popover`, `<details>`, `<button>`, `<a href>`, `<select>`).
3. **Two-pass distillation:** Delete structural chrome, then row/copy noise; run the Logo-Cover Test.
4. **5-state stress test:** Cycle `Demo` | `Worst-case` | `Empty` | `One` | `1,000 rows` on data-driven views.
5. **Browser & keyboard QA:** Check `320`-`1920px`, Light/Dark, 200% zoom, reduced motion, address-bar Tab walk, and hand off to `sardine-verify`.

## 5. Print PDF, Platform Assets & References

- **A4 PDF:** Pure `#ffffff` `.page` (`794x1123`, `@page { size: A4; margin: 0; }`, right 2-col metadata, pinned footer). **GitHub dark:** `#0d1117` canvas, `#30363d` hairline, `#f0f6fc` ink. **Desktop WebView:** `user-select: none` on chrome, `text` on inputs/code/`[data-selectable="true"]`. Route motion/video/decks to `sardine-motion`.
- **References (load on demand):** [tactile-paper-tokens.css](references/tactile-paper-tokens.css) · [aesthetic-presets.md](references/aesthetic-presets.md) · [document-template.html](references/document-template.html) · [anti-slop-craft.md](references/anti-slop-craft.md) · [interaction-a11y-qa.md](references/interaction-a11y-qa.md)
