---
name: sardine-design
description: "Reversible Tactile Paper interface and formal document design system: customizable domain presets, crisp neutral surfaces, charcoal contrast blocks, accessible typography, composite-only motion, and anti-slop visual craft for web UIs and printable PDFs."
license: MIT
metadata:
  version: "2.3.0"
---

# Sardine Design

Craft calm, tactile, accessible interfaces and printable formal documents built on a reversible token architecture, crisp surfaces, `1px` hairlines, and zero decorative AI slop.

## 1. Scope, Reversible Base & Mandatory Customization Intake

- **Reversible base, not a rigid skin:** **Tactile Paper** is a customizable structural foundation. Never ship identical-looking apps across unrelated domains.
- **Customization Intake Rule:** When starting a new app, site, or formal document (unless the user already specified a full visual direction or is editing an existing locked design system), prompt the user concisely on 3 choices before scaffolding tokens (offering defaults if they prefer speed):
  1. **Aesthetic Direction / Domain Tone:** *Tactile Paper* (default utilitarian), *Editorial Ink* (serif-led reading), *Technical Blueprint* (dense console/data), *Swiss Monochrome* (formal/executive), *Obsidian Studio* (dark-first precision tools), or custom brand.
  2. **Surface & Accent Palette:** Light, Dark, or Both + primary accent hue.
  3. **Typography & Density:** System sans/mono vs serif/expressive display; calm single-column vs dense workspace vs A4 print document.
- **Reference files (load on demand):**
  - Base tokens & invariants: [references/tactile-paper-tokens.css](references/tactile-paper-tokens.css)
  - Domain presets & token overrides: [references/aesthetic-presets.md](references/aesthetic-presets.md)
  - Formal A4 print/PDF starter: [references/document-template.html](references/document-template.html)
- **Existing repos with locked brands:** Preserve the project's established palette, tokens, and styling stack. Accessibility, keyboard operation, contrast, `prefers-reduced-motion`, zero overflow, and `CLS = 0` (Sections 5-6) remain strictly non-negotiable.

## 2. Tactile Paper Base DNA (Overridable via `:root` / `[data-preset]`)

- **Crisp neutral surfaces (default light/dark; override per domain):**
  - Light default: `--canvas: #fafaf8`, `--panel: #ffffff`, `--panel-sunken: #f3f2ee`, `--ink: #111110`, `--ink-muted: #55544e`, `--hairline: #e4e1d8`, `--hairline-strong: #c9c5b8`.
  - Dark mode: `--canvas: #111110`, `--panel: #1b1b19`, `--panel-sunken: #161614`, `--ink: #ededea`, `--ink-muted: #a3a29c`, `--hairline: #2c2c29`, `--hairline-strong: #44443f`.
  - Optional OLED/standby mode: `#000000` canvas/panel with `#ffffff` ink and `#1a1a1a` hairlines.
  - Platform-native cool dark (for GitHub-embedded banners and assets): `#0d1117` canvas, `#30363d` hairline, `#f0f6fc` ink, `#8b949e` muted ink so assets blend naturally with GitHub dark mode.
- **Charcoal contrast blocks & restrained single accent:**
  - Use flat dark charcoal (`--stage: #111110`, `--stage-ink: #ededea`, `--stage-hairline: #2c2c29`) for terminal/code panels or deliberate high-contrast focal blocks without background glows or gradients.
  - Default accent is Sage/Lime (`--accent: #c8f560`, `--accent-ink: #3a6300`, `--accent-on: #0d1a05`, `--accent-soft`, `--accent-border`). Pair light vibrant fills on light paper with `1px solid var(--accent-border)` or a dark `--stage` backdrop so non-text UI contrast stays `>= 3:1` (WCAG 2.2 AA). High-contrast monochrome `--ink` CTAs remain a valid primary option.
  - Reserve semantic danger (`#b91c1c` / `#f87171`) and success (`#15803d` / `#4ade80`) strictly for their meaning.
- **Geometry & typography:**
  - Hairline `1px` borders over drop-shadow mud; concentric radii (`--radius-inner: 10px`, `--radius-control: 12px`, `--radius-panel`, `--radius-sheet`).
  - Calm focused layout (`max-width: 720px` single-column for focused tools; capped centered container for wider apps); progressive disclosure via focus modes and sheets (`max-height: 90dvh`, `overscroll-behavior: contain`, `contain: layout paint`).
  - Native system font stack (`system-ui`, `ui-monospace`) unless a preset or project locks a typeface; `font-variant-numeric: tabular-nums` on numbers/dates; `text-wrap: balance` on headings; concise sentence-case microcopy.

## 3. Formal & Print Documents (HTML -> PDF)

Start from [references/document-template.html](references/document-template.html) for specifications, handover packs, executive summaries, or technical reports:

- **Pure-white high-contrast page:** `.page` uses `#ffffff` (`@page { size: A4; margin: 0; }`, `794px x 1123px`, `-webkit-print-color-adjust: exact`) for crisp print contrast, with responsive screen stacking below `840px`.
- **Header & footer contract:** Left brand/project name + right 2-column tabular metadata grid (`Document`, `Version`, `Date`); footer pinned with `margin-top: auto`, `1px` top hairline, attribution, reference/URL, and `page / total`.
- **Minimalist structural blocks:** Plain-text context line (no leading dot), bold `h1` + concise lede (`<= 60ch`), 4-column tabular metrics strip, `[1]` numbered section badges (`20x20px` `--accent-soft` / `--accent-ink`), 2-column hairline directory/KV rows, 3-step setup strips, and flat charcoal terminal blocks (zero fake macOS dots).
- **Pagination discipline:** Edit copy for density rather than shrinking type; verify rendered PDF/print output at A4 dimensions.

## 4. Anti-Slop Visual Floor (New UI & Documents)

- **Zero decorative gradients, glow orbs, or background halos** (`linear-gradient`, `radial-gradient`, `conic-gradient`) on app UI or print document surfaces. (Film lighting, color grading curves, and studio camera lighting in rendered videos belong to `sardine-motion`.)
- **Zero blinking or static status dots/circles** before subheaders, eyebrows, or section labels.
- **Zero decorative AI badges, status pill walls, or fake window chrome** (including three-dot macOS headers on code blocks).
- **Zero ALL-CAPS headings or micro-labels** (`text-transform: uppercase`), zero eyebrow fluff, zero middle-dot metadata soup, zero emoji-as-icons, zero card-inside-card clutter, and zero invented metrics, testimonials, or logo walls.
- **Token-only styling:** Declare every color and font in `:root` / theme blocks. No hardcoded color or `font-family` literals past the token block, and no inline `style=` overrides in templates.
- **Platform before packages:** Prefer native HTML/CSS (`<dialog>`, `<details>`, CSS Grid/Flex). Use maintained accessible libraries only when complex ARIA primitives (toast, drawer, combobox) are genuinely required. Query Baseline guidance on demand via `pnpm dlx modern-web-guidance@latest search "<topic>"` for non-trivial web APIs.

## 5. Accessibility, Forms, State & Performance Craft

- **WCAG 2.2 AA touch, contrast & focus:** `--touch-target: 44px` minimum; `>= 4.5:1` body contrast (`>= 3:1` large text and UI controls); instant `2px solid var(--focus-ring)` `:focus-visible` outline (`outline-offset: 2px`); `scroll-padding-block-start` for sticky headers. Never convey state by color or motion alone.
- **Full keyboard operation:** Every pointer flow works via `Tab`, `Enter`/`Space`, and `Escape`; closing any sheet/dialog restores focus to its trigger.
- **Viewport & logical layout:** `overflow-x: clip`, `100dvh`, `env(safe-area-inset-*)`, logical CSS properties (`margin-inline`, `padding-block`, `inset-inline-end`), and zero horizontal overflow at `360px`, `1280px`, and `200%` zoom.
- **Forms, theme & perf:** Native `autocomplete`, actionable inline validation errors, async submit lock, URL-synced filters, no-flash theme init before first paint, explicit media dimensions (`CLS = 0`), list virtualization (`> 100` rows), and batched DOM reads/writes.

## 6. Tactile Composite-Only Motion

- Animate ONLY `transform` and `opacity` (never `transition: all`, `width`, `height`, `top`, `left`).
- Curves: `--ease-out`, `--ease-drawer`, `--ease-spring`; `160ms` press feedback (`scale(0.97)`), `180-280ms` fades/sheets.
- Gate hover rules in `@media (hover: hover) and (pointer: fine)` and zero durations/transforms under `@media (prefers-reduced-motion: reduce)`.
- **Scope boundary:** Keep standard app UI micro-interactions composite-only here. For product demos, rendered videos, animated SVG/characters, or HTML slide decks, route to `sardine-motion`.

## 7. Verification Handoff

Hand off every UI and document build to the `sardine-verify` skill to confirm desktop (`1280x800`) + mobile (`360px`) zero overflow (or exact A4 fit for print), DOM anti-slop compliance, keyboard/WCAG 2.2 AA checks, and real screenshot/PDF inspection.
