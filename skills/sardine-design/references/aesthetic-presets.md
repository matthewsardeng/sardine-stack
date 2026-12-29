# Aesthetic Presets & Contrast Contract (`sardine-design` v5.2.0)

Override `:root` tokens to fit the product domain while keeping WCAG 2.2 AA contrast and anti-slop discipline. Default is **`airy-editorial`** (v5.2 Solid High-Contrast: pure `#FFFFFF` light / `#0A0A0A` dark ground, generous whitespace, zero badges/pills, visual-first widgets, zero circular status/bullet dots).

## Domain-Grounding Guide

| Product Domain | Preset | Fonts | Surface Pattern |
| :--- | :--- | :--- | :--- |
| Daylight apps, telemetry, launches (Default) | **Airy Editorial** | `Plus Jakarta Sans` + `JetBrains Mono` | Solid `#FFFFFF` ground, `#09090B`/`#3F3F46` ink, `#F4F4F5` hover-only shift |
| Card-framed daylight tools (opt-in) | Airy Studio | `Plus Jakarta Sans` + `JetBrains Mono` | `#FFFFFF`/`#F9FAFC` framed light cards |
| Alternating dark/paper launches (opt-in) | Obsidian Paper | `Plus Jakarta Sans` + `JetBrains Mono` | Alternating `#0D0E0D` obsidian & `#F5F4F0` paper (`sardine-motion` look) |
| Hardware-calm utilities (opt-in) | Tactile Instrument | `Bricolage Grotesque` + `Figtree` + `IBM Plex Mono` | Slim charcoal rail + hairline panels |
| Publishing, docs, knowledge bases | Editorial Ink | Serif display + clean sans | Warm paper (`65ch` measure) |
| Executive briefs, legal, reports | Swiss Monochrome | `Plus Jakarta Sans` + `JetBrains Mono` | Crisp monochrome grid + `1px` rules |

## WCAG-Verified Token Overrides

```css
/* Default: airy-editorial v5.1.0 (Solid High-Contrast) */
:root,
:root[data-preset='airy-editorial'] {
  --canvas: #ffffff;
  --panel: #ffffff;
  --panel-sunken: #ffffff;
  --surface-hover: #f4f4f5;
  --paper-stage: #f4f4f5;
  --ink: #09090b;
  --ink-muted: #3f3f46;
  --ink-subtle: #52525b;
  --hairline: #e4e4e7;
  --hairline-strong: #d4d4d8;
  --accent: #0b7a6e;
  --accent-hover: #09645a;
  --accent-soft: #ecf8f6;
  --accent-ink: #085c53;
  --accent-on: #ffffff;
  --data-ok: #15803d;
  --data-ok-soft: #f0fdf4;
  --data-warn: #b45309;
  --data-warn-soft: #fffbeb;
  --data-danger: #b91c1c;
  --data-danger-soft: #fef2f2;
  --shadow-paper: 0 22px 48px -18px rgba(9, 9, 11, 0.16), 0 2px 6px rgba(9, 9, 11, 0.05);
  --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, Consolas, monospace;
}

:root[data-preset='airy-studio'] {
  --canvas: #f9fafc;
  --panel: #ffffff;
  --panel-sunken: #f1f5f9;
  --ink: #0f172a;
  --ink-muted: #475569;
  --hairline: #e2e8f0;
  --accent: #0b7a6e;
  --accent-ink: #09645a;
  --accent-on: #ffffff;
}

:root[data-preset='obsidian-paper'] {
  --canvas: #f5f4f0;
  --panel: #ffffff;
  --panel-sunken: #eeede8;
  --ink: #0a0a0a;
  --ink-muted: #52524e;
  --hairline: #d9d8d2;
  --obsidian: #0d0e0d;
  --stage: #111211;
  --stage-ink: #fafafa;
  --accent: #16a34a;
  --accent-bright: #4ade80;
  --accent-on: #052e16;
}

:root[data-preset='tactile-instrument'] {
  --canvas: #fafaf8;
  --panel: #ffffff;
  --panel-sunken: #f3f2ee;
  --stage: #111110;
  --stage-ink: #f2f2ee;
  --ink: #111110;
  --ink-muted: #5c5b55;
  --hairline: #e4e1d8;
  --accent: #d9480f;
  --accent-on: #ffffff;
}

:root[data-preset='editorial-ink'] {
  --canvas: #fcfbf7;
  --panel: #ffffff;
  --panel-sunken: #f4f0e8;
  --ink: #1c1917;
  --ink-muted: #57534e;
  --accent: #b45309;
  --accent-on: #ffffff;
  --font-display: Georgia, 'Iowan Old Style', serif;
}

:root[data-preset='swiss-monochrome'] {
  --canvas: #ffffff;
  --panel: #ffffff;
  --panel-sunken: #f5f5f4;
  --ink: #0a0a0a;
  --ink-muted: #525252;
  --accent: #0a0a0a;
  --accent-on: #ffffff;
}
```

## Zero-Dot, Zero-Pill & Visual-First Contract

- **Zero badges or pill clutter:** Do not wrap statuses, provenance labels, counts, or tags in bordered pills or chips (`Active`, `Beta`, `8/10`, `API Header`). Use plain aligned typography, inline semantic color paired with text, Pebblicons icons, or compact data visuals (rings, step meters, proportional bars).
- **Generous breathing space & widgets:** Maintain `>= 28-40px` outer padding and `>= 20-28px` gutters around 3 to 5 cohesive widget-like visual modules per view so the screen reads in 2 seconds without text walls.
- **Zero circular status/bullet dots:** Do not render blinking or static circular dots next to titles (`Live`), inside status labels, or as list/ledger bullets (`SHA-256` rows). Use plain text/mono labels, `#seq` right-aligned tags, hairline rules, or clean geometric icons.
- **Monochrome headers:** Solid `--ink` (`#0F172A`), weight `700-800`, `-0.03em` to `-0.04em` tracking. Reserve semantic colors (`--data-ok`, `--data-warn`, `--data-danger`) strictly for charts, proportional bars, ticks, and metric deltas.
- **Daylight chart washes:** Keep threshold zone bands subtle (`4-6%` opacity on `#FCFBF9`/`#FFFFFF`) with crisp `#CBD5E1` dashed rules, `#0F172A` axis baseline, `>= 4.5:1` axis labels, and explicit text labels on states.
- **Physical paper exception:** Reserve `--shadow-paper` solely for printable A4 sheets and native modal dialogs; keep workspace sections flat and hairline-divided.
- **Anti-slop layout & Logo-Cover Test:** Load [anti-slop-craft.md](anti-slop-craft.md) to eliminate muddy gray bands, calm-AI defaults, left accent stripes, icon tiles, decorative numbering, eyebrow spam, and nested modals.
