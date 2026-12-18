# Aesthetic Presets & Domain Grounding

Override the 7 core theme tokens (`--canvas`, `--panel`, `--panel-sunken`, `--ink`, `--ink-muted`, `--accent`, `--accent-ink`, `--accent-on`) plus typography (`--font-sans`, `--font-display`, `--font-mono`) and radius/spacing density to match the product's domain without sacrificing WCAG 2.2 AA contrast or anti-slop discipline.

## Domain-Grounding Guide

| Product Domain | Recommended Preset | Typography | Density |
| :--- | :--- | :--- | :--- |
| Utilitarian tools, personal utilities, formal specs | Tactile Paper (Default) | System sans + mono | Calm focused (`max-width: 720px`) |
| Publishing, docs, knowledge bases, essays | Editorial Ink | Serif display + system sans | Generous measure (`65ch`) |
| Developer consoles, analytics, data tables | Technical Blueprint | System sans + tabular mono | High-density (`6px`/`8px` radii) |
| Executive briefs, legal/finance, formal reports | Swiss Monochrome | System sans + mono | Structured grid + crisp `1px` rules |

## WCAG-Verified Preset Overrides

Apply via `:root[data-preset="..."]` or by overriding `:root` directly in your project's token file.

```css
:root[data-preset='tactile-paper'] {
  --canvas: #fafaf8;
  --panel: #ffffff;
  --panel-sunken: #f3f2ee;
  --ink: #111110;
  --ink-muted: #55544e;
  --accent: #c8f560;
  --accent-ink: #3a6300;
  --accent-on: #0d1a05;
  --accent-border: color-mix(in srgb, var(--accent-ink) 35%, var(--hairline));
}

:root[data-preset='editorial-ink'] {
  --canvas: #fcfbf7;
  --panel: #ffffff;
  --panel-sunken: #f4f0e8;
  --ink: #1c1917;
  --ink-muted: #57534e;
  --accent: #b45309;
  --accent-ink: #92400e;
  --accent-on: #ffffff;
  --accent-border: color-mix(in srgb, var(--accent-ink) 35%, var(--hairline));
  --font-display: Georgia, 'Iowan Old Style', 'Times New Roman', serif;
}

:root[data-preset='technical-blueprint'] {
  --canvas: #ffffff;
  --panel: #f8fafc;
  --panel-sunken: #f1f5f9;
  --ink: #0f172a;
  --ink-muted: #475569;
  --accent: #1d4ed8;
  --accent-ink: #1e40af;
  --accent-on: #ffffff;
  --accent-border: color-mix(in srgb, var(--accent-ink) 35%, var(--hairline));
  --radius-inner: 6px;
  --radius-control: 8px;
}

:root[data-preset='swiss-monochrome'] {
  --canvas: #ffffff;
  --panel: #ffffff;
  --panel-sunken: #f5f5f4;
  --ink: #0a0a0a;
  --ink-muted: #525252;
  --accent: #0a0a0a;
  --accent-ink: #0a0a0a;
  --accent-on: #ffffff;
  --accent-border: #0a0a0a;
}
```

## Contrast Guardrail for Bright Accents

Light vibrant fills (such as `#c8f560` on `#ffffff`) have low surface-to-surface contrast on light paper. Always pair them with `--accent-on` text and either a `1px solid var(--accent-border)` outline or a dark `--stage` backdrop so non-text UI contrast stays `>= 3:1` (WCAG 2.2 AA).
