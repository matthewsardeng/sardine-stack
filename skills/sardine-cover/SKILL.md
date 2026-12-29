---
name: sardine-cover
description: "Design GitHub README hero banners (1600x533), website OG/social embed preview cards (1200x630), and dual-theme profile SVGs with Luminous Mist Diagonal defaults and deterministic verification."
license: MIT
metadata:
  version: "1.0.0"
---

# Sardine Cover (v1.0.0)

Build high-contrast, cohesive repository hero banners (`1600x533`) and website OpenGraph / social embed preview cards (`1200x630`). Keep prose grounded in real repo facts and zero `U+2014` em dashes. Load [references/cover-craft.md](references/cover-craft.md) for exact gradient stops, typography metrics, alternatives, and metadata snippets.

## 1. Unified Default: Luminous Mist Diagonal

Default visual system for **both** project README banners (`1600x533`, `3:1` PNG) and website OG/embed previews (`1200x630`, `1.91:1` PNG):

- **Full-luminance diagonal canvas (`~160deg` to `164deg`):** Sweep from an airy luminous top-left brand mist (~85-92% lightness so the dark/glossy app icon pops) + vibrant upper-right brand glow, through a rich mid-to-dark brand tone behind the headline (`>= 7:1` contrast with white text), into deep obsidian black (`#050507`/`#060608`) grounding the bottom edge. Add subtle film grain (`~0.045`, `overlay`) to eliminate banding. Never ship a muddy, low-contrast flat wash.
- **Strict 3-element left zone (`~41%` banner / `~44%` OG):**
  1. Standalone glossy squircle app icon top-left (`62px` banner / `72px` OG, no wordmark beside it).
  2. Punchy 2-line bold white **ALL-CAPS** `Figtree` (`900`) display headline middle-left (zero cluttered body paragraph underneath).
  3. Tracked uppercase descriptor (`APPNAME: ...`) bottom-left.
- **Right zone (`~57%` banner / `~53%` OG):** Crisp floating light-mode product UI mockups, devices, specimen window, or real 3D rig grounded with soft depth shadows and exact project icon SVGs.

## 2. Saved Alternatives & Special Surfaces

- **Dark Tactile Studio (`1600x533` PNG):** Brand-tinted charcoal backdrop with a sculpted domain prop behind a floating light-mode window, glossy icon + white wordmark on top, and sentence-case headline below.
- **GitHub Profile READMEs (`<username>/<username>`):** Dual-theme `<picture>` SVG pairs (`1200x300`, `#fafaf8` light + `#0d1117` cool GitHub dark).
- **Animated pure-CSS SVG banners:** Explicit request only (zero `<script>`, zero external `@import` fonts, `@media (prefers-reduced-motion: reduce)`).

## 3. Web Embed Metadata Wiring

For web apps, save `og-preview.png` (`1200x630`) under `public/` (and optionally `assets/`) and wire `og:title`, `og:description`, `og:type`, `og:image`, `og:image:width` (`1200`), `og:image:height` (`630`), `twitter:card` (`summary_large_image`), and `twitter:image`.

## 4. Deterministic Render & Verification Gate

- **PNG banners & OG cards:** Render via headless Chromium/Brave (`2x` Retina supersampling -> `ffmpeg` Lanczos downscale to exact `1600x533` / `1200x630`) using bundled local fonts (such as `@fontsource/figtree` and `@fontsource-variable/jetbrains-mono`). Verify exact pixel dimensions, sample top-left / mid-left / bottom contrast hex values, and inspect every output via `read_file`.
- **SVG banners:** Run:
  ```bash
  node <sardine-cover-dir>/scripts/render-banner.mjs <banner.svg> [banner-dark.svg] --out /tmp/banner-verify
  ```
  Inspect light, `#0d1117` dark, and reduced-motion PNGs via `read_file`.

**Iron Gate:** Never ship muddy low-contrast washes, cluttered body paragraphs under the banner headline, invented UI/telemetry claims, missing OG dimensions, uninspected renders, or remote font imports in SVGs.
