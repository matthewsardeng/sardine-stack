---
name: sardine-design
description: "Reversible Tactile Paper UI and formal A4 print/PDF design system: domain presets, WCAG 2.2 AA accessibility, composite-only micro-interactions, and anti-slop visual craft."
license: MIT
metadata:
  version: "2.4.0"
---

# Sardine Design

Craft calm, tactile, accessible web UIs and printable A4 PDF documents built on reversible `:root` tokens, crisp `1px` hairlines, and zero decorative AI slop.

## 1. Reversible Base & Customization Intake

- **Reversible foundation, not a rigid skin:** Never ship identical-looking apps across unrelated domains.
- **Customization Intake (new apps/sites/documents):** Unless a visual direction or existing brand system is already locked, ask concisely on 3 choices (offering defaults for speed):
  1. **Aesthetic Direction / Preset:** *Tactile Paper* (default utilitarian), *Editorial Ink* (serif-led reading), *Technical Blueprint* (dense console/data), *Swiss Monochrome* (formal/executive), *Obsidian Studio* (dark-first precision tools), or custom brand.
  2. **Surface & Accent:** Light, Dark, or Both + primary accent hue.
  3. **Typography & Density:** System sans/mono vs serif display; focused single-column vs dense workspace vs A4 print document.
- **Existing repos with locked brands:** Preserve the project's established palette, tokens, and styling stack. Accessibility, keyboard operation, contrast, `prefers-reduced-motion`, zero overflow, and `CLS = 0` (Sections 5-6) remain non-negotiable.
- **Reference files (load on demand):**
  - Base tokens & invariants: [references/tactile-paper-tokens.css](references/tactile-paper-tokens.css)
  - Domain presets & WCAG overrides: [references/aesthetic-presets.md](references/aesthetic-presets.md)
  - Formal A4 print/PDF starter: [references/document-template.html](references/document-template.html)

## 2. Token Architecture & Surface Roles

Define all colors, radii, and typefaces in `:root` / `[data-preset]` tokens (exact values in `references/tactile-paper-tokens.css` and `references/aesthetic-presets.md`):
- **Neutral surface ladder:** `--canvas`, `--panel`, `--panel-sunken`, `--ink`, `--ink-muted`, `--hairline`, `--hairline-strong` across light, dark, and optional pure-black OLED standby modes.
- **Platform-native cool dark (GitHub banners/assets):** Use `#0d1117` canvas, `#30363d` hairline, `#f0f6fc` ink, and `#8b949e` muted ink so embedded assets blend naturally with GitHub dark mode.
- **Charcoal contrast blocks & single accent:** Use flat `--stage` charcoal blocks for terminal/code panels without glows. Pair bright accent fills on light paper with `1px solid var(--accent-border)` or a dark `--stage` backdrop so non-text UI contrast stays `>= 3:1` (WCAG 2.2 AA). Reserve semantic danger and success hues strictly for meaning.
- **Geometry & typography:** Crisp `1px` hairlines over muddy drop shadows; concentric radii (`--radius-inner` -> `--radius-sheet`); calm focused measure (`max-width: 720px` for focused tools); progressive disclosure via sheets (`max-height: 90dvh`, `overscroll-behavior: contain`, `contain: layout paint`); system sans/mono default, `tabular-nums` on numbers/dates, `text-wrap: balance` on headings, sentence-case microcopy.

## 3. Formal & Print Documents (HTML -> PDF)

Start from [references/document-template.html](references/document-template.html) for specs, handover packs, or reports:
- **Pure-white A4 page:** `#ffffff` `.page` (`@page { size: A4; margin: 0; }`, `794px x 1123px`, `-webkit-print-color-adjust: exact`), stacking responsively below `840px`.
- **Header & footer contract:** Left brand/project name + right 2-column tabular metadata grid (`Document`, `Version`, `Date`); pinned footer (`margin-top: auto`, `1px` top hairline, attribution, reference/URL, `page / total`).
- **Structural blocks & pagination:** Plain-text context line, bold `h1` + concise lede (`<= 60ch`), tabular metrics strip, `[1]` numbered section badges, 2-column hairline KV lists, 3-step setup strips, and flat charcoal terminal blocks (zero fake macOS dots). Edit copy for density rather than shrinking type; verify rendered A4 PDF output.

## 4. Anti-Slop Visual Floor (App UI & Print Documents)

- **Zero decorative gradients, glow orbs, or background halos** (`linear-gradient`, `radial-gradient`, `conic-gradient`) on app UI or print documents. (Film lighting, color grading curves, and studio camera lighting in rendered videos belong to `sardine-motion`.)
- **Zero status-dot clutter, fake window chrome, or badge walls:** No blinking/static dots before section headers, no three-dot macOS code headers, no ALL-CAPS micro-labels (`text-transform: uppercase`), no eyebrow fluff, no emoji-as-icons, no card-inside-card nesting, and no invented metrics or logo walls.
- **Token-only styling & native platform first:** No hardcoded color/`font-family` literals past `:root` and no inline `style=` overrides in templates. Prefer `<dialog>`, `<details>`, and CSS Grid/Flex over wrapper libraries; query Baseline guidance via `pnpm dlx modern-web-guidance@latest search "<topic>"` when needed.

## 5. Accessibility, Forms, State & Performance

- **WCAG 2.2 AA:** `--touch-target: 44px` minimum; `>= 4.5:1` body contrast (`>= 3:1` large text/controls); instant `2px solid var(--focus-ring)` `:focus-visible` (`outline-offset: 2px`); `scroll-padding-block-start` for sticky headers; never convey state by color or motion alone.
- **Full keyboard operation:** Every pointer flow works via `Tab`, `Enter`/`Space`, and `Escape`; closing any sheet/dialog restores focus to its trigger.
- **Layout & perf:** `overflow-x: clip`, `100dvh`, `env(safe-area-inset-*)`, logical CSS properties, zero horizontal overflow at `360px`, `1280px`, and `200%` zoom, native `autocomplete`, inline validation, async submit lock, no-flash theme init, explicit media dimensions (`CLS = 0`), and virtualization above `100` rows.

## 6. Tactile Composite-Only Motion

- Animate ONLY `transform` and `opacity` (never `transition: all`, `width`, `height`, `top`, `left`); `160ms` press feedback (`scale(0.97)`), `180-280ms` fades/sheets.
- Gate hover rules in `@media (hover: hover) and (pointer: fine)` and zero durations/transforms under `@media (prefers-reduced-motion: reduce)`.
- Route product demos, launch videos, animated banners, SVG/character motion, and HTML slide decks to `sardine-motion`.

## 7. Verification Handoff

Hand off every UI and document build to `sardine-verify` to confirm `1280x800` + `360px` zero overflow (or exact A4 fit), anti-slop compliance, WCAG 2.2 AA keyboard checks, and real screenshot/PDF inspection.
