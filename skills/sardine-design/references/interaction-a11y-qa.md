# Interaction, Motion, Accessibility, Mobile & Stress QA

## 1. Loading States & Zero CLS

- **One unified, shape-matched skeleton:** Mirror exact final row geometry (avatar + lines + timestamp) on the solid `#FFFFFF`/`#0A0A0A` ground; keep heights aligned to prevent scroll jump. Track explicit `loading`, `error`, `empty`, and `ready` states. Never flash empty before fetch resolves, never render piecemeal bars, and reserve spinners for in-flight buttons or unknown shapes.
- **Zero layout shift (`CLS = 0`):** Set explicit `width`/`height` or `aspect-ratio` on every image, video, chart, and async slot. Never animate `width`, `height`, `top`, `left`, `margin`, or `padding`. Preload critical fonts with `font-display: swap`.

## 2. Motion Physics

1. **Frequency check:** Skip blocking, entrance, or layout animations on 100+/day or keyboard-initiated flows (instant `:active` `scale(0.97)` press at `~100-160ms` is fine).
2. **Speed check:** Transitions `< 300ms` (`150-220ms` in, `120-180ms` out).
3. **Easing:** Custom `ease-out` for reveals/exits (never `ease-in`); springs for drag/swipe/sheets.
- **Banned:** `entrance-everywhere` fade/slide mounts, `transition: all`, card `hover-scale`, `decorative-pulse`, `count-up` from zero, scroll-jacking, 3D card tilt.
- **Craft:** Popovers open from `scale(0.95)` + `opacity: 0` (never `scale(0)`) anchored to trigger `transform-origin`; tooltip groups delay first (`300-500ms`) then instant; SVG transforms on `<g>` with `transform-box: fill-box`; wrap hovers in `@media (hover: hover) and (pointer: fine)`; honor `prefers-reduced-motion: reduce`; expose pause/stop on autoplay `> 5s`.

## 3. Web Floor, Accessibility, Forms & Performance

- **Semantics & contrast:** `<button>` for actions, `<a href>` for nav (never clickable `<div>`). `aria-label` on icon buttons, `aria-hidden="true"` on decorative icons, `alt=""` on decorative images, `aria-live="polite"` on async feedback. Skip-to-main link, hierarchical headings, `scroll-margin-top`. Contrast `>= 4.5:1` body, `>= 3:1` large text/UI boundaries in both light (`#FFFFFF`) and dark (`#0A0A0A`).
- **Focus:** Clear `:focus-visible` ring (never naked `outline: none`), `:focus-within` on compound inputs, hover/focus parity, sticky bars never obscure focus.
- **Forms:** Clickable `<label htmlFor>` (never placeholder-only), `…` only in search/loading (`Search…`, `Saving…`), accurate `type`/`inputmode`/`autocomplete`, never block paste, `spellCheck={false}` on codes/URLs/emails, `>= 16px` mobile inputs, inline errors beside field keeping user input and moving focus to first invalid field, dirty-form exit guard.
- **Locale, dark & perf:** `tabular-nums`, `text-wrap: balance`, `Intl.DateTimeFormat`/`NumberFormat`/`PluralRules`, `translate="no"` on brands/tokens, logical CSS (`margin-inline-start`) for RTL, `color-scheme: dark` + explicit dark `<select>` colors, URL-synced filters/tabs/sort/page, undo or confirm on destructive actions, zoom enabled (never `user-scalable=no`), `touch-action: manipulation`, `overscroll-behavior: contain` on overlays (`none` on `html` only for `pointer: fine`), `env(safe-area-inset-*)`, visible at rest without JS (`.js .reveal` or `@starting-style`), `content-visibility: auto` before virtualization (`> 200` heavy rows).

## 4. Native Mobile (`iOS / Android / RN / Flutter`)

- Bottom tabs (3-5 destinations) over hamburger drawers; no in-app breadcrumbs; no marketing chrome; no hover-only affordances; preserve native swipe/predictive back gestures.
- Bottom sheets and pushed views over centered modals; `44x44pt` / `48x48dp` targets; notches/Dynamic Island safe areas; Dynamic Type without clipped fixed heights; pull-to-refresh; virtualized lists.

## 5. Adversarial 5-State Stress Harness & Browser QA Matrix

Dev-only toggle (excluded from production) on data-driven views:

| State | Checks |
| --- | --- |
| **Demo** | Realistic domain data, zero AI cast names. |
| **Worst-case** | 90-char names, unbreakable emails/URLs, missing optional fields, max counts. |
| **Empty** | Helpful empty message + primary CTA (never a disguised failed fetch). |
| **One** | Singular pluralization (`1 member` via `Intl.PluralRules`), border alignment. |
| **1,000 rows** | `content-visibility: auto` or virtualization, sticky headers, smooth scroll. |

- **Hardening:** `min-width: 0` on flex/grid text wrappers, `overflow-wrap: anywhere` on unbreakable tokens, `flex-shrink: 0` on avatars/icons, end truncation for prose / middle for paths/hashes, clean missing-field fallbacks (`-`), aligned `tabular-nums`.
- **Browser QA Matrix:** `320px`, `375px`, `768px`, `1280x800` fold, `1920px` centered cap; Light (`#FFFFFF`) & Dark (`#0A0A0A`); normal + `prefers-reduced-motion: reduce`; `200%` zoom; full address-bar `Tab` walk (`Enter`/`Space`, `Escape` focus restore); loading/empty/error/retry network states; zero console errors or clipping.
